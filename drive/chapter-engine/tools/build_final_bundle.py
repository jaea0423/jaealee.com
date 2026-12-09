# 알고리즘 기말 개념노트 합본 — 표지 1쪽 + D 행렬곱 · E 그리디 · F 백트래킹 · G 그래프 개념노트 PDF
# 표지 목차는 각 개념노트 1쪽 목차에서 장 제목 · 쪽을 읽어 만든다 (개념노트가 바뀌면 다시 실행)
import os, re, subprocess, html as H
from pypdf import PdfReader, PdfWriter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CH = os.path.join(ROOT, 'algorithm/lecture/chapter')
UNITS = [('D', '행렬 곱셈 순서', 'Matrix chain (DP)', 'matrix', '8주차 1차시 · 11/16 영상'),
         ('E', '그리디', 'Greedy Method', 'greedy', '9주차 2차시 ~ 10주차 2차시'),
         ('F', '백트래킹', 'Backtracking', 'backtracking', '11주차 1차시 ~ 13주차 1차시'),
         ('G', '그래프', 'Graph', 'graph', '13주차 1차시 ~ 14주차 2차시')]

def toc(pdf):
    """개념노트 1쪽 목차의 '장 제목 … N page' 줄 (용어 표기 제외)"""
    t = subprocess.run(['pdftotext', '-f', '1', '-l', '1', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    out = []
    for line in t.splitlines():
        m = re.match(r'\s*(\d+\.\s.+?)\s{2,}(\d+) page\s*$', line)
        if m: out.append((m.group(1), int(m.group(2))))
    return out

rows, start = [], 2                                    # 표지가 1쪽 → 첫 단원은 PDF 2쪽부터
for key, ko, en, f, w in UNITS:
    n = len(PdfReader(os.path.join(CH, f + '.pdf')).pages); chs = toc(os.path.join(CH, f + '.pdf')); assert chs, f
    rows.append(f'<tr class="u"><td>{key}. {ko} <span>{en}</span><small>{w}</small></td><td>{n}쪽</td><td>{start} ~ {start + n - 1}</td></tr>')
    rows += [f'<tr><td>{H.escape(t)}</td><td>{p}</td><td>{start + p - 1}</td></tr>' for t, p in chs]
    start += n
TOTAL = start - 1

COVER = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>알고리즘 기말 개념노트 합본</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable.min.css">
<style>
@page {{ size: A4; margin: 0 }}
* {{ box-sizing: border-box }}
body {{ margin: 0; font-family: 'Pretendard Variable', Pretendard, sans-serif; color: #111 }}
.sheet {{ width: 210mm; height: 297mm; padding: 16mm 15mm 12mm; display: flex; flex-direction: column }}
.top {{ border-top: 1.6mm solid #111; padding-top: 7mm }}
.kick {{ font-size: 9pt; color: #555 }}
h1 {{ font-size: 30pt; font-weight: 800; letter-spacing: -.02em; margin: 3mm 0 0 }}
.sub {{ font-size: 15pt; color: #666; margin-top: 1mm }}
.scope {{ font-size: 9.5pt; color: #333; margin: 5mm 0 0; line-height: 1.6 }}
table {{ width: 100%; border-collapse: collapse; margin-top: 7mm; font-size: 8.5pt }}
th {{ text-align: left; font-size: 8pt; color: #555; font-weight: 600; border-bottom: .5mm solid #111; padding: 1.4mm 0 }}
th:nth-child(n+2), td:nth-child(n+2) {{ text-align: right; width: 18mm }}
td {{ padding: .9mm 0 .9mm 5mm; color: #444 }}
tr.u td {{ padding: 2.6mm 0 1.2mm; font-size: 10.5pt; font-weight: 700; color: #111; border-top: .25mm solid #111 }}
tr.u td span {{ font-weight: 500; color: #666; font-size: 9pt; margin-left: 1.5mm }}
tr.u td small {{ font-weight: 400; color: #888; font-size: 8pt; margin-left: 2.5mm }}
.note {{ margin-top: auto; font-size: 8pt; color: #666; line-height: 1.6 }}
.foot {{ display: flex; justify-content: space-between; font-size: 7.5pt; color: #555; border-top: .25mm solid #bbb; padding-top: 2.5mm; margin-top: 4mm }}
</style></head><body><div class="sheet">
<div class="top"><div class="kick">알고리즘 · 윤지현 교수님 · 2026학년도 2학기 기말고사 (12/17)</div>
<h1>Algorithm Final</h1><div class="sub">알고리즘 기말 개념노트 합본</div>
<p class="scope">기말 범위 개념노트 4개를 한 권으로 묶은 출력용 PDF — 총 {TOTAL}쪽</p></div>
<table><thead><tr><th>단원 · 장</th><th>단원 쪽</th><th>PDF 쪽</th></tr></thead><tbody>{"".join(rows)}</tbody></table>
<p class="note">단원 쪽 = 각 쪽 아래에 찍힌 번호 (단원마다 1부터), PDF 쪽 = 이 합본에서의 위치. 단원마다 표지 · 목차 · 용어 표기가 앞에 있습니다.</p>
<div class="foot"><span>Kangwon National University, Dept. of CSE</span><span>이재아 202313564</span></div>
</div></body></html>'''
cover_html = os.path.join(CH, 'final-all-cover.html'); open(cover_html, 'w').write(COVER)
cover_pdf = cover_html.replace('.html', '.pdf')
subprocess.run(['node', '-e', f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{cover_html}',{{waitUntil:'networkidle'}});await p.pdf({{path:'{cover_pdf}',preferCSSPageSize:true,printBackground:true}});await b.close()}})()'''], check=True)
assert len(PdfReader(cover_pdf).pages) == 1, '표지가 1쪽을 넘침'

w = PdfWriter(); w.append(PdfReader(cover_pdf)); w.add_outline_item('표지 · 목차', 0); s = 1
for key, ko, en, f, _ in UNITS:
    r = PdfReader(os.path.join(CH, f + '.pdf')); w.append(r); w.add_outline_item(f'{key}. {ko} ({len(r.pages)}쪽)', s); s += len(r.pages)
w.add_metadata({'/Title': '알고리즘 기말 개념노트 합본'})
w.write(os.path.join(CH, 'final-all.pdf'))
os.remove(cover_pdf); os.remove(cover_html)            # 합본만 남김
print('ok final-all.pdf', s, '쪽')
