"""PDF parsing and request utilities shared by the agent and its evaluation tools."""
import hashlib
import json
import multiprocessing
from pathlib import Path
import re
import queue

import pymupdf
import requests

API = 'https://openrouter.ai/api/v1'


def _http_worker(headers, body, output, deadline=180):
    try:
        response = requests.post(API + '/chat/completions', headers=headers, json=body,
                                 timeout=(15, deadline))
        output.put((response.status_code, response.json()))
    except (requests.RequestException, ValueError):
        output.put((0, {}))


def post_completion(headers, body, deadline=180):
    """Wall-clock deadline, including providers that keep a connection alive indefinitely."""
    context = multiprocessing.get_context('spawn')
    output = context.Queue()
    process = context.Process(target=_http_worker, args=(headers, body, output, deadline))
    process.start()
    try:
        status, payload = output.get(timeout=deadline)
        if not status:
            raise TimeoutError('transport_or_response_decode_error')
        return status, payload
    except queue.Empty:
        raise TimeoutError('wallclock_deadline_exceeded') from None
    finally:
        if process.is_alive():
            process.terminate()
        process.join(timeout=5)
        output.close()


def dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
    temporary.replace(path)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def key_from_file(path):
    raw = Path(path).read_text().strip()
    # Accept a bare key, quoted key, or OPENROUTER_API_KEY=key without exposing it.
    found = re.search(r'sk-or-[A-Za-z0-9_-]+', raw)
    if found:
        return found.group(0)
    value = raw.split('=', 1)[-1].strip().strip('\"\'')
    if not value or '\n' in value or any(c.isspace() for c in value):
        raise ValueError('API key file does not contain a single usable key')
    return value


def extract(pdf_path, out):
    data = pdf_path.read_bytes()
    doc_dir = out / 'document'
    pages = []
    with pymupdf.open(pdf_path) as doc:
        for index, page in enumerate(doc):
            number = index + 1
            blocks = []
            for bi, block in enumerate(page.get_text('blocks', sort=True)):
                if block[6] == 0:
                    blocks.append({'source_id': f'p{number:03d}_b{bi:03d}',
                                   'page': number, 'bbox': list(block[:4]),
                                   'text': block[4].strip()})
            image_path = doc_dir / f'page_{number:03d}.png'
            image_path.parent.mkdir(parents=True, exist_ok=True)
            page.get_pixmap(dpi=144, alpha=False).save(image_path)
            entry = {'page': number, 'width': page.rect.width, 'height': page.rect.height,
                     'image_path': str(image_path.relative_to(out)),
                     'image_sha256': sha(image_path.read_bytes()), 'blocks': blocks}
            pages.append(entry)
        result = {'paper_id': pdf_path.stem, 'pdf_path': str(pdf_path.resolve()),
                  'pdf_sha256': sha(data), 'page_count': len(doc),
                  'parser': f'PyMuPDF {pymupdf.VersionBind}',
                  'reading_order': 'coordinate-sorted blocks; columns may interleave; image is authoritative',
                  'pages': pages}
    dump(doc_dir / 'manifest.json', result)
    (doc_dir / 'text.txt').write_text('\n\n'.join(
        f'=== PDF page {p["page"]} ===\n' + '\n'.join(
            f'[{b["source_id"]}] {b["text"]}' for b in p['blocks']) for p in pages))
    return result
