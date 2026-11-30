"""표준 라이브러리만 사용해 NLP_QA 안의 검수용 원본에서 배포 파일을 다시 만든다."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import random

ROOT = Path(__file__).resolve().parent
EXPECTED = {'bat':'2402.01591v4','dspast':'2509.13927v2','owl':'2509.26140v1',
            'aura':'2611.13687v1','motion':'2602.16334v1','bert':'1810.04805v2',
            'resnet':'1512.03385v1','linear':'2205.13504v3','rainbow':'1710.02298v1','flash':'2205.14135v2'}
LABELS = {'supported','contradicted','insufficient'}
AXES = {'table','figure','logic','quality'}

def require(condition, message):
    if not condition: raise ValueError(message)

def local(name, key):
    p=Path(name)
    require(not p.is_absolute() and '..' not in p.parts and (ROOT/p).resolve().is_relative_to((ROOT/'corpus'/key).resolve()),f'{key}: 경로 오류 {name}')
    require((ROOT/p).is_file() and (ROOT/p).stat().st_size>0,f'{key}: 근거 파일 없음 {name}')
    return ROOT/p

def require_fields(row, fields, key):
    for fld in fields:
        require(fld in row and isinstance(row[fld],str) and row[fld].strip(), f'{key}: {fld} 누락')

def jsonl(path, rows):
    path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows), encoding='utf-8')

def build():
    papers=[]; evidence={}; items=[]; seen=set()
    for key,ver in EXPECTED.items():
        folder=ROOT/'corpus'/key
        def read(name):return json.loads((folder/name).read_text(encoding='utf-8'))
        p=read('paper.json'); require_fields(p,['key','id','title','domain','source_url','pdf','sha256','finding'],key)
        require(p['key']==key and p['id']==ver and ver in p['source_url'],f'{key}: 버전 오류')
        pdf=local(p['pdf'],key).read_bytes()
        require(pdf.startswith(b'%PDF-') and hashlib.sha256(pdf).hexdigest()==p['sha256'],f'{key}: PDF 해시 오류')
        papers.append(p)
        for e in read('evidence.json'):
            require_fields(e,['eid','kind','locator','source_url','file'],key)
            eid=e['eid']; require(eid.startswith(key+':') and eid not in evidence,f'{key}: 근거 ID 오류 {eid}')
            ef=local(e['file'],key); require(e['kind'] in {'table','figure','text'},eid)
            if e['kind']=='table':
                require(ef.suffix.lower() in {'.tsv','.csv'},f'{eid}: 표 파일 형식')
                with ef.open(encoding='utf-8-sig',newline='') as f:
                    rows=list(csv.reader(f,delimiter='\t' if ef.suffix=='.tsv' else ','))
                require(len(rows)>=2 and len(rows[0])>=2 and all(len(r)==len(rows[0]) for r in rows),f'{eid}: 표 열 수')
            if e['kind']=='figure': require(ef.suffix.lower() in {'.png','.svg','.jpg','.jpeg','.pdf','.webp','.eps'},f'{eid}: 그림 파일 형식')
            evidence[eid]=dict(e,sha256=hashlib.sha256(ef.read_bytes()).hexdigest())
        chunk=read('items.json'); require(len(chunk)>=5,f'{key}: 문항 부족')
        for row in chunk:
            require_fields(row,['qid','paper','axis','origin','claim','question','label','answer'],key)
            q=row['qid']; require(q not in seen and row['paper']==key,q); seen.add(q)
            require(row['label'] in LABELS and row['axis'] in AXES and row['origin'] in {'author_paraphrase','constructed'},q)
            refs=row.get('evidence'); require(isinstance(refs,list) and refs and len(refs)==len(set(refs)),q)
            require(all(e in evidence and e.startswith(key+':') for e in refs),f'{q}: 근거 참조 오류')
            if row['axis'] in {'table','figure'}: require(any(evidence[e]['kind']==row['axis'] for e in refs),f'{q}: 판독 근거 유형 오류')
            items.append(row)
        require({r['label'] for r in chunk}==LABELS and {'logic','quality'}<={r['axis'] for r in chunk},f'{key}: 커버리지 오류')

    out=ROOT/'dataset';out.mkdir(exist_ok=True)
    # 입력에 작성 출처나 검수 근거를 넣으면 판정의 단서가 된다. 문항 순서도 섞는다.
    ordered=items.copy(); random.Random(41).shuffle(ordered)
    pid={p['key']:p for p in papers}
    questions=[{k:r[k] for k in ('qid','paper','claim','question')}|{'pdf':pid[r['paper']]['pdf']} for r in ordered]
    jsonl(out/'questions.jsonl',questions)
    jsonl(out/'gold.jsonl',[{k:r[k] for k in ('qid','paper','axis','origin','label','answer','evidence')} for r in ordered]);jsonl(out/'evidence.jsonl',evidence.values())
    jsonl(out/'papers.jsonl',papers)
    report=['# 논문별 정합성 검토 카드','','판정은 인용한 근거와 개별 명제 사이의 관계다. `constructed` 반례 수는 논문의 오류 개수가 아니다. 아래 수치·해석은 독립 재현 결과가 아니라 원문 기반 주석이다.','']
    for p in papers:
        key=p['key'];report += [f"## {key} — {p['title']}",'',f"{p['domain']} · [원문 {p['id']}]({p['source_url']}) · [로컬 PDF]({p['pdf']})",'',str(p['finding']),'']
        for r in [r for r in items if r['paper']==key]:
            report += [f"### {r['qid']} · {r['axis']}",'',f"**검증 명제** ({'저자 주장 의역' if r['origin']=='author_paraphrase' else '평가용 구성'}): {r['claim']}",'',r['question'],'',f"**{r['label']}** — {r['answer']}",'', '근거: '+' · '.join(f"[{evidence[e]['locator']}]({evidence[e]['file']})" for e in r['evidence']),'']
    (ROOT/'REVIEW.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
    counts={'papers':len(papers),'questions':len(items),'label':dict(Counter(r['label'] for r in items)),'axis':dict(Counter(r['axis'] for r in items)),'origin':dict(Counter(r['origin'] for r in items)),'evidence_objects':dict(Counter(e['kind'] for e in evidence.values())),'by_paper':{p['key']:{'questions':sum(r['paper']==p['key'] for r in items),'axes':dict(Counter(r['axis'] for r in items if r['paper']==p['key']))} for p in papers}}
    (out/'stats.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print(json.dumps(counts,ensure_ascii=False))

if __name__=='__main__':build()
