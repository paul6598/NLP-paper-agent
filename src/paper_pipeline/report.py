"""Render a saved experiment inspection as a readable Markdown report."""
import argparse
import json
from pathlib import Path
import re


STATUS = {
    'finished': '분석 완료',
    'partial': '부분 완료',
    'no_experiments_found': '찾은 실험 없음',
    'inventory_failed': '실험 목록 추출 실패',
    'invalid_inventory': '실험 목록 검증 실패',
    'inventory_limit_exceeded': '실험 수 한도 초과',
    'pending': '분석 대기',
    'recheck_budget_exhausted': '추가 확인 한도 도달',
    'invalid_tool_request': '추가 자료 요청 실패',
    'no_new_evidence': '추가 자료 없음',
    'recheck_failed': '재분석 실패',
    'invalid_evidence': '인용 검증 실패',
    'invalid_output': '응답 형식 오류',
    'api_error': '모델 API 오류',
    'transport_error': '모델 연결 오류',
}
RECHECK_STATUSES = ('recheck_budget_exhausted', 'no_new_evidence', 'invalid_tool_request', 'recheck_failed')
USABLE_ANALYSIS_STATES = frozenset(('finished', *RECHECK_STATUSES))
FINDINGS = {'reporting_gap': '보고상 확인 사항', 'scope_limitation': '해석 범위', 'unknown': '미확인 사항'}
PUNCTUATION = re.compile(r'([\\`*_{}\[\]<>|!#&~$])')
EVIDENCE_ID = r'(?:p(?P<text_page>\d{3,})\\?_b\d{3,}|image:(?:page_(?P<image_page>\d{3,})|[A-Za-z0-9_-]+))'
INLINE_EVIDENCE = re.compile(rf'(?<![A-Za-z0-9_])`?{EVIDENCE_ID}`?(?![A-Za-z0-9_])(?P<particle>[은는이가을를과와])?')
REFERENCE = r'`?(?:p\d{3,}\\?_b\d{3,}|image:[A-Za-z0-9_-]+)`?'
REFERENCES = rf'{REFERENCE}(?:\s*[,;/·–—~]\s*{REFERENCE})*'
CITATION_GROUP = re.compile(rf'\(\s*{REFERENCES}\s*\)|\[\s*{REFERENCES}\s*\]')
PAGE_PARTICLE = str.maketrans('는가를와', '은이을과')
IMAGE_PARTICLE = str.maketrans('은이을과', '는가를와')


def evidence_label(match):
    page = match['text_page'] or match['image_page']
    particle = match['particle'] or ''
    if page:
        return f'PDF {int(page)}쪽' + particle.translate(PAGE_PARTICLE)
    return '확대 이미지' + particle.translate(IMAGE_PARTICLE)


def plain(value):
    """Render model text without treating it as report markup."""
    text = CITATION_GROUP.sub('', str(value or ''))
    text = INLINE_EVIDENCE.sub(evidence_label, text)
    text = re.sub(r'(\d+)쪽\s+PDF \1쪽', r'\1쪽', text)
    text = re.sub(r'\s+([.,;:!?。])(?=\s|$)', r'\1', text)
    return PUNCTUATION.sub(r'\\\1', ' '.join(text.split()))


def has_analysis(item):
    analysis = item.get('analysis')
    return item.get('status') in USABLE_ANALYSIS_STATES and isinstance(analysis, dict) and bool(analysis)


def analysis_progress(results, found):
    done = sum(has_analysis(row) for row in results)
    status = 'no_experiments_found' if found == 0 else 'finished' if done == found else 'partial'
    return {'status': status, 'analyzed_experiments': done}


def render(inspection):
    inventory = inspection.get('inventory') or {}
    summary = inspection['run_status']
    stored = {row['experiment']['experiment_id']: row for row in inspection['experiments']}
    experiments = inventory.get('experiments') or [row['experiment'] for row in stored.values()]
    found = summary.get('n', len(experiments))
    progress = analysis_progress(stored.values(), found)
    done = progress['analyzed_experiments']
    state = summary['status']
    if state in ('finished', 'partial', 'no_experiments_found'):
        state = progress['status']
    heading = f'찾은 실험 {found}개 · 분석 완료 {done}/{found}개'
    if state != 'finished':
        heading = f'{STATUS.get(state, state)} · {heading}'
    lines = [f'# {plain(inspection["paper_id"])} — 논문 실험 분석', '', f'**{plain(heading)}**']
    if 'r' in summary:
        lines[-1] += f' · 추가 확인 호출 {summary["r"]}회'
    lines.append('')
    recheck_counts = [(state, sum(row['status'] == state and has_analysis(row) for row in stored.values()))
                      for state in RECHECK_STATUSES]
    recheck_notes = ' · '.join(f'{STATUS[state]} {count}건' for state, count in recheck_counts if count)
    if recheck_notes:
        lines.extend([f'**추가 확인 상태** · {recheck_notes}', ''])
    if summary.get('error') or summary.get('record_status'):
        reason = summary.get('error') or STATUS.get(summary['record_status'], summary['record_status'])
        lines.extend([plain(reason), ''])
    if inventory.get('paper_summary'):
        lines.extend(['## 논문 개요', '', plain(inventory['paper_summary']), ''])
    if experiments:
        lines.extend(['## 실험 목록', ''])
        for exp in experiments:
            eid = exp['experiment_id']
            item = stored.get(eid, {})
            state = item.get('status', 'pending')
            label = plain(STATUS.get(state, state))
            if has_analysis(item) and state in RECHECK_STATUSES:
                label = f'분석 완료 · {label}'
            lines.append(f'- [{plain(eid)} — {plain(exp["question"])}](#{eid.lower()}) · {label}')
        lines.append('')
    for exp in experiments:
        eid = exp['experiment_id']
        item = stored.get(eid, {})
        state = item.get('status', 'pending')
        analysis = item['analysis'] if has_analysis(item) else None
        lines.extend([f'## {eid}', '', f'**{plain(exp["question"])}**', ''])
        if exp.get('comparison'):
            lines.extend([f'**비교 설계** · {plain(exp["comparison"])}', ''])
        design = exp.get('design') or {}
        if design.get('protocol'):
            lines.extend([f'**평가 절차** · {plain(design["protocol"])}', ''])
        if not analysis:
            lines.extend([f'**{plain(STATUS.get(state, state))}** · 표시할 검증된 분석 결과가 없습니다.', ''])
            continue
        if state != 'finished':
            lines.extend([f'**{plain(STATUS.get(state, state))}** · 확보한 분석을 표시합니다.', ''])
        if analysis.get('conditions') and analysis['conditions'] != exp.get('comparison'):
            lines.extend([f'**실험 조건** · {plain(analysis["conditions"])}', ''])
        key_results = plain(analysis.get('key_results')) or plain(analysis.get('summary'))
        if key_results:
            lines.extend(['### 핵심 결과', '', key_results, ''])
        if analysis.get('claim_links'):
            lines.extend(['### 이 실험이 뒷받침하는 주장', ''])
            for link in analysis['claim_links']:
                lines.extend([f'- **{plain(link["claim"])}**',
                              f'  - {plain(link["result"])}',
                              f'  - {plain(link["interpretation"])}'])
            lines.append('')
        if analysis.get('findings'):
            lines.extend(['### 결과 해석과 적용 범위', ''])
            for row in analysis['findings']:
                label = FINDINGS.get(row['category'], row['category'])
                lines.extend([f'- **{plain(label)}** · {plain(row["observation"])}',
                              f'  - {plain(row["interpretation"])}'])
            lines.append('')
        if analysis.get('settings') and 'unit' in analysis['settings'][0]:
            lines.extend(['### 논문에 명시된 재현 설정', ''])
            for setting in analysis['settings']:
                quantity = ' '.join(filter(None, (setting['value'], setting['unit'])))
                lines.append(f'- **{plain(setting["name"])}** · {plain(quantity)}'
                             f' ({plain(setting["applies_to"])})')
            lines.append('')
        if analysis.get('unresolved'):
            lines.extend(['### 추가 확인이 필요한 사항', '',
                          *(f'- {plain(note)}' for note in analysis['unresolved']), ''])
    if inventory.get('limitations'):
        lines.extend(['## 논문 분석 범위와 한계', '',
                      *(f'- {plain(note)}' for note in inventory['limitations']), ''])
    lines.extend(['---', '', '분석 완료는 형식과 출처 검사를 통과해 보고서에 표시할 수 있는 분석이 있다는 뜻입니다.',
                  '', '[구조화 결과](inspection.json) · [실행 상태](run_status.json)', ''])
    return '\n'.join(lines)


def write_report(out, inspection):
    target = out / 'inspection.md'
    temporary = target.with_suffix('.md.tmp')
    temporary.write_text(render(inspection), encoding='utf-8')
    temporary.replace(target)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True, help='Agent output folder with inspection.json')
    args = parser.parse_args()
    inspection = json.loads((args.run / 'inspection.json').read_text(encoding='utf-8'))
    print(write_report(args.run, inspection).resolve())


if __name__ == '__main__':
    main()
