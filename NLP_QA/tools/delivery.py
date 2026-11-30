"""배포 무결성 검사 및 원본 로컬 자료에서 제외 파일 복원. 표준 라이브러리 전용."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def safe(root, name):
    p = root / name
    if Path(name).is_absolute() or '..' in Path(name).parts or not p.resolve().is_relative_to(root.resolve()):
        raise ValueError('허용되지 않는 경로: ' + name)
    return p

def require(ok, message):
    if not ok:
        raise ValueError(message)

def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))

def rows(name):
    return [json.loads(line) for line in (ROOT / name).read_text(encoding='utf-8').splitlines() if line.strip()]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--restore-from', type=Path, help='원본 NLP_QA 디렉터리; 네트워크 다운로드 아님')
    parser.add_argument('--require-local-sources', action='store_true')
    args = parser.parse_args()
    manifest = read('delivery_manifest.json')
    for entry in manifest['included']:
        p = safe(ROOT, entry['path'])
        require(p.is_file() and sha(p) == entry['sha256'], '배포 파일 해시 불일치: ' + entry['path'])
    pending = []
    for entry in manifest['excluded_sources']:
        target = safe(ROOT, entry['path'])
        if target.exists():
            require(target.is_file() and sha(target) == entry['sha256'], '기존 원문 파일 불일치; 변경하지 않음: ' + entry['path'])
        elif args.restore_from:
            source = safe(args.restore_from.resolve(), entry['path'])
            require(source.is_file() and sha(source) == entry['sha256'], '복원 원본 누락/해시 불일치: ' + str(source))
            pending.append((source, target))
    # 모든 원본 확인 뒤에만 쓰기 시작한다. 기존 파일은 덮어쓰지 않는다.
    for source, target in pending:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as out, source.open('rb') as inp:
            shutil.copyfileobj(inp, out)
    missing = [e['path'] for e in manifest['excluded_sources'] if not safe(ROOT, e['path']).is_file()]
    q, gold = rows('dataset/questions.jsonl'), rows('dataset/gold.jsonl')
    require(len(q) == len(gold) == 60, '진단 문항 수 오류')
    require({r['qid'] for r in q} == {r['qid'] for r in gold}, '문항–정답 ID 오류')
    require(all(not ({'answer', 'label', 'origin', 'evidence', 'axis'} & set(r)) for r in q), '생성 질문에 정답 필드 있음')
    require(all(set(r) == {'pdf'} for r in rows('dataset/pdf_only.jsonl')), 'PDF-only 입력 오류')
    checks, criterion_ids = 0, set()
    for folder in sorted((ROOT / 'data').iterdir()):
        if not folder.is_dir():
            continue
        inv = json.loads((folder / 'inventory_reference.json').read_text())
        card = json.loads((folder / 'scorecard.json').read_text())
        meta = json.loads((folder / 'metadata.json').read_text())
        source = folder / 'evaluation_revised.jsonl'
        require(card['checks_sha256'] == sha(source), str(folder) + ': check 해시')
        require(card['inventory_sha256'] == sha(folder / 'inventory_reference.json'), str(folder) + ': inventory 해시')
        require(meta['pdf_sha256'] == inv['pdf_sha256'] == card['pdf_sha256'], str(folder) + ': PDF 해시 결합')
        require(folder.name == 'audio' or inv['coverage_complete'] is False, str(folder) + ': 불완전 목록 상태')
        target_ids = {e['id'] for e in inv['experiments']}
        expected = {}
        for row in [json.loads(line) for line in source.read_text().splitlines() if line.strip()]:
            checks += 1
            require(row['input_role'] == 'grader_only' and set(row['experiment_ids']) <= target_ids, 'check 대응 오류')
            for c in row['criteria']:
                require(c['id'] not in criterion_ids, '기준 ID 중복')
                criterion_ids.add(c['id'])
                for eid in c.get('experiment_ids', row['experiment_ids']):
                    expected[eid, c['id']] = (c['required'], c.get('evidence', row['evidence']), row['kind'])
        actual = {(e['id'], c['id']): (c['pass_if'], c['reference_locations'], c['kind']) for e in card['experiments'] for c in e['criteria']}
        require(expected == actual, str(folder) + ': scorecard 정답 대응')
    require(checks == 63 and len(criterion_ids) == 66, 'check/기준 수 오류')
    print(json.dumps({'distribution_integrity': 'PASS', 'included_files': len(manifest['included']), 'diagnostic_items': len(q), 'checks': checks, 'criteria': len(criterion_ids), 'missing_local_sources': len(missing), 'restored_files': len(pending), 'paper_semantic_review': 'NOT_RUN', 'upstream_validator': 'NOT_RUN', 'judge': 'NOT_RUN'}, ensure_ascii=False))
    require(not args.require_local_sources or not missing, '원문 복원 미완료: ' + ', '.join(missing))

if __name__ == '__main__':
    main()
