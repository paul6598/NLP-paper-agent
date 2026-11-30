"""로컬 원문+작성한 PSV → 저장소 호환 gold와 별도 정합성 진단 세트. 네트워크/API 불필요."""
import csv, hashlib, json, shutil
from pathlib import Path
from collections import Counter
from build import ROOT, EXPECTED, jsonl, build
from tools.pdf_index import pages

REV='ed5d1644460571373d4bea15517b0d42ccfa8778'
def dump(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def loc(n,l):return {'pdf_page':int(n),'locator':l}
def rows(p):return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]

def prepare():
    groups={}
    for p in ['annotations.psv','annotations-more.psv']:
        for line in (ROOT/p).read_text().splitlines():
            if not line or line.startswith('#'):continue
            typ,*v=line.split('|')
            if typ=='P':key,title,domain,finding=v; groups[key]=grp=dict(title=title,domain=domain,finding=finding,E=[],V=[],Q=[])
            else:grp[typ].append(v)
    assert set(groups)==set(EXPECTED)
    for key,g in groups.items():
        ver=EXPECTED[key]; paper_id='audio' if key=='motion' else key
        d=ROOT/'corpus'/key; folder=ROOT/'data'/paper_id; folder.mkdir(exist_ok=True,parents=True); pdf=d/'paper.pdf';h=sha(pdf);pp=list(pages(pdf));url='https://arxiv.org/pdf/'+ver
        dest=folder/'paper.pdf'
        if not dest.exists():
            try:dest.hardlink_to(pdf)
            except OSError:shutil.copyfile(pdf,dest)
        assert sha(dest)==h
        dump(d/'paper.json',{k:g[k] for k in ('title','domain','finding')}|dict(key=key,id=ver,source_url=url,pdf=f'corpus/{key}/paper.pdf',sha256=h))
        ev={}; evpos={}
        for eid,page,locator,f,body in g['V']:
            assert 1<=int(page)<=len(pp); kind='table' if f.endswith('.csv') else 'text' if f in ['-','–'] else 'figure'
            if kind=='table':
                with (d/f).open('w',encoding='utf-8',newline='') as fp:csv.writer(fp).writerows(x.split(',') for x in body.split(';'))
            if kind=='text':f=eid+'.md';(d/f).write_text(f'# {locator}\n\n{body}\n\n[PDF p.{page}]({url}#page={page})\n')
            evpos[eid]=loc(page,locator)
            ev[eid]=dict(eid=key+':'+eid,kind=kind,locator=f'PDF p.{page}, {locator}',pdf_page=int(page),source_url=f'{url}#page={page}',file=f'corpus/{key}/{f}',excerpt_note='원문 일부 행·열 수기 전사; CSV의 단위·조건 참조' if kind=='table' else body)
        dump(d/'evidence.json',list(ev.values()))
        items=[]; checks=[];cards={};inv=[]
        for n,question,var,units,protocol in g['E']:
            id=f'{paper_id.upper()}-E{int(n):02}'; cards[n]=[]
            refs=list(dict.fromkeys(e for q in g['Q'] if q[0]==n for e in q[5].split(',')))
            inv.append(dict(id=id,question=question,varied_conditions=var.split(';'),evaluation_units=[units],protocol=protocol,boundary_rule=protocol,evidence=[evpos[e] for e in refs]))
        for i,(n,kind,axis,label,origin,refstr,claim,question,answer) in enumerate(g['Q'],1):
            ids=refstr.split(',');locs=[evpos[e] for e in ids]; gid=f'{paper_id.upper()}-E{int(n):02}';rid=f'{paper_id.upper()}-QA{i:02}';cid=rid+'-C01'
            items.append(dict(qid=f'{key}-{i:02}',paper=key,axis=axis,label=label,origin={'A':'author_paraphrase','C':'constructed'}[origin],claim=claim,question=question,answer=answer,evidence=[ev[e]['eid'] for e in ids]))
            zero={'analysis':'비교값·단위·부호·실험 조건을 바꾸거나 비교를 누락하면 0점.','settings':'다른 조건의 설정으로 바꾸거나 적용 단위·절차가 틀리면 0점.','claim_link':'주장과 결과의 연결이 없거나 명시한 범위를 넘어 일반화하면 0점.'}[kind]
            criterion=dict(id=cid,required=answer,score_values=[0,1],requires_evidence=True)
            checks.append(dict(schema_version='paper-check-v2',id=rid,paper_id=paper_id,kind=kind,input_role='grader_only',annotation_status='assistant_draft',coverage='selected_requirements',experiment_ids=[gid],mapping_status='mapped',anchor=locs[0]['locator'],check=question,evidence=locs,criteria=[criterion],grading_note=f'채택 이유: {inv[int(n)-1]["question"]}에 직접 관련된 {kind} 요건. 의미가 같은 서술·단위 환산과 동등 원문 근거 허용. {zero}',rubric_revision='2026-11-30'))
            cards[n].append(dict(id=cid,kind=kind,question=question,pass_if=answer,zero_if=zero,requires_evidence=True,points=1,reference_locations=locs,applies_to=[gid]))
        dump(d/'items.json',items)
        if key=='motion':continue # 동일 SHA로 확인한 upstream audio는 다시 컴파일하거나 덮어쓰지 않는다.
        ref=dict(schema_version='experiment-reference-v2',paper_id=key,pdf_sha256=h,annotation_status='assistant_draft',coverage_complete=False,scope='원문 기반 선정 실험 표본. 논문 내 모든 독립 실험의 전수 인벤토리가 아님.',boundary_policy='data/EVALUATION_PROTOCOL.md',experiments=inv,unresolved_coverage=['수록하지 않은 본문·부록 실험을 포함해 실험 경계를 독립 검토하기 전에는 발견 P/R/F1 산출 금지.'],pending_review=['팀원 독립 원문 검수 전'],source_binding_ready=True)
        dump(folder/'inventory_reference.json',ref)
        meta=dict(schema_version='paper-evaluation-v2',paper_id=key,input_mode='pdf_only_end_to_end',split='candidate_not_frozen',annotation_status='assistant_draft',human_author=None,human_reviewer=None,pdf_sha256=h,local_pdf=f'data/{key}/paper.pdf',pdf_page_count=len(pp),source_binding_ready=True,inventory_coverage_complete=False,result_setting_coverage='selected_checks_not_exhaustive',source_note=url,known_gaps=ref['unresolved_coverage']+ref['pending_review']);dump(folder/'metadata.json',meta)
        jsonl(folder/'evaluation_revised.jsonl',checks);jsonl(folder/'evaluation_draft.jsonl',[{k:v for k,v in row.items() if k!='rubric_revision'} for row in checks]);dump(folder/'scorecard.json',dict(schema_version='paper-scorecard-v1',paper_id=key,rubric_revision='2026-11-30',checks_file='evaluation_revised.jsonl',annotation_status='assistant_draft',inventory_review_status='assistant_draft',pdf_sha256=h,inventory_sha256=sha(folder/'inventory_reference.json'),checks_sha256=sha(folder/'evaluation_revised.jsonl'),distinct_criteria=len(checks),experiments=[e|dict(criteria=cards[str(j)]) for j,e in enumerate(inv,1)]))
    build()
    specs=json.loads((ROOT/'asset_specs.json').read_text())
    assets=[]
    for key in EXPECTED:
        for e in json.loads((ROOT/'corpus'/key/'evidence.json').read_text()):
            if e['kind'] not in {'table','figure'}:continue
            desc=dict(e,sha256=sha(ROOT/e['file']))
            if e['kind']=='figure':
                desc.update(specs[e['eid']])
                if 'inline SVG' not in desc['extraction']:
                    assert desc['original_sha256']==desc['sha256']
            else:
                desc.update(original_url=e['source_url'],extraction='원문 지정 행·열의 수기 전사. 전체 표가 아닌 발췌; 원래 행·열 순서와 PDF를 함께 확인')
            assets.append(desc)
    dump(ROOT/'assets.json',assets)
    summary=[]; seen=set(); manifests=[]
    for key in EXPECTED:
        pid='audio' if key=='motion' else key;f=ROOT/'data'/pid
        def rd(n):return json.loads((f/n).read_text())
        m=rd('metadata.json');r=rd('inventory_reference.json');s=rd('scorecard.json');qs=rows(f/'evaluation_revised.jsonl');assert m['paper_id']==pid==s['paper_id']==r['paper_id'];assert m['pdf_sha256']==r['pdf_sha256']==s['pdf_sha256']==sha(ROOT/m['local_pdf']);assert sha(f/'inventory_reference.json')==s['inventory_sha256'] and sha(f/'evaluation_revised.jsonl')==s['checks_sha256']; assert m['inventory_coverage_complete']==r['coverage_complete']
        expected={};actual={}; targets={e['id'] for e in r['experiments']}
        for row in qs:
            assert row['paper_id']==pid and row['input_role']=='grader_only' and set(row['experiment_ids'])<=targets
            for c in row['criteria']:
                cid=c['id']; assert cid not in seen and c['requires_evidence'] and c['score_values']==[0,1];seen.add(cid)
                for e in c.get('experiment_ids',row['experiment_ids']):expected[e,cid]=c['required'],c.get('evidence',row['evidence']),row['kind']
        for exp in s['experiments']:
            for c in exp['criteria']:
                actual[exp['id'],c['id']]=c['pass_if'],c['reference_locations'],c['kind']; assert c['zero_if'] and all(1<=loc['pdf_page']<=m['pdf_page_count'] for loc in c['reference_locations'])
        assert expected==actual and s['distinct_criteria']==len({k[1] for k in expected});kinds=Counter(row['kind'] for row in qs)
        summary.append(dict(paper=pid,arxiv=EXPECTED[key],checks=len(qs),criteria=s['distinct_criteria'],experiments=len(targets),coverage_complete=r['coverage_complete'],kinds=dict(kinds),upstream_reused=key=='motion'))
        manifests.append({'pdf':m['local_pdf']})
    jsonl(ROOT/'dataset/pdf_only.jsonl',manifests)
    dump(ROOT/'validation.json',dict(status='pass',upstream_commit=REV,scope='local_schema_hash_evidence_checks_not_upstream_runtime_or_human_validation',papers=summary,repo_checks=sum(p['checks'] for p in summary),repo_criteria=len(seen),diagnostic_items=60,judge_execution='NOT_RUN',human_review='PENDING'))

if __name__=='__main__':prepare()
