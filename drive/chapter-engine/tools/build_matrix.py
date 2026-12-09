# 행렬 곱셈 순서 (DP) 개념노트 — A4 인쇄판 (build_graph.py 와 같은 표현법 · 구조: 영문 용어 + 용어 표기 쪽, problem / input / output / example)
# 범위: 11/16 대체 영상 (DP 를 이용한 행렬곱셈문제 — 기말 1문제) 기준 표기 DP[a][b], i. 8주차 1차시 (대면 수업) 의 값 · 내용은 출처를 밝혀 보탬
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapgen import *
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'algorithm/lecture/chapter/matrix.html')

# ═════════ 검증 ═════════
def mc(P):
    """영상의 점화식 그대로 — DP[a][b] = min_{i=a..b-1} (DP[a][i] + DP[i+1][b] + P[a]·P[i+1]·P[b+1])"""
    n = len(P) - 2
    DP = {(a, a): 0 for a in range(1, n + 1)}; SPL, CAND = {}, {}
    for d in range(1, n):                       # d = b − a : 짧은 구간 (diagonal) 부터
        for a in range(1, n - d + 1):
            b = a + d
            c = [(DP[(a, i)] + DP[(i + 1, b)] + P[a] * P[i + 1] * P[b + 1], i) for i in range(a, b)]
            CAND[(a, b)] = c; DP[(a, b)], SPL[(a, b)] = min(c)
    return DP, SPL, CAND
def paren(S, a, b):
    if a == b: return f'M<sub>{a}</sub>'
    i = S[(a, b)]; return f'({paren(S, a, i)} × {paren(S, i + 1, b)})'

P3 = [None, 2, 3, 2, 5]                         # 영상 예제 (matrix 3개)
D3, S3, C3 = mc(P3)
assert D3[(1, 2)] == 12 and D3[(2, 3)] == 30 and [c for c, _ in C3[(1, 3)]] == [60, 32] and D3[(1, 3)] == 32
assert 2 * 3 * 2 + 2 * 2 * 5 == 32 and 3 * 2 * 5 + 2 * 3 * 5 == 60     # 두 order 의 cost
P4 = [None, 2, 5, 3, 5, 10]                     # 8주차 1차시 예제의 앞 4개
D4, S4, C4 = mc(P4)
assert {k: v for k, v in D4.items() if k[0] < k[1]} == {(1, 2): 30, (2, 3): 75, (3, 4): 150, (1, 3): 60, (2, 4): 300, (1, 4): 160}
assert [c for c, _ in C4[(1, 3)]] == [125, 60] and [c for c, _ in C4[(2, 4)]] == [300, 325] and [c for c, _ in C4[(1, 4)]] == [400, 240, 160]
assert paren(S4, 1, 4) == '(((M<sub>1</sub> × M<sub>2</sub>) × M<sub>3</sub>) × M<sub>4</sub>)'
P6 = [None, 2, 5, 3, 5, 10, 2, 4]               # 8주차 1차시 예제 전체 (같은 칸은 같은 값)
D6, _, _ = mc(P6)
assert D6[(1, 6)] == 188 and all(D6[k] == D4[k] for k in D4)
def catalan(m):                                 # matrix m 개를 괄호로 묶는 경우의 수
    if m == 1: return 1
    return sum(catalan(k) * catalan(m - k) for k in range(1, m))
assert [catalan(m) for m in range(3, 8)] == [2, 5, 14, 42, 132]

# ═════════ 그림 (검정 · 노랑 = 지금 구하는 칸 · 빨강 테두리 = 목표 칸) ═════════
BLU, GRN, ORG, PUR, GRY = '#BFDBFE', '#BBF7D0', '#FED7AA', '#E9D5FF', '#EEEEEE'
def sub(t, s, fs):
    """SVG 안의 아래첨자 — M + i → M<sub>i</sub>"""
    return f'{t}<tspan font-size="{fs * .68:.1f}" dy="{fs * .28:.1f}">{s}</tspan><tspan dy="{-fs * .28:.1f}"> </tspan>'

def matrix(x, y, rows, cw, ch, hlc=(), fs=17):
    """괄호 [ ] 로 묶은 matrix — rows: [[글자, ...], ...] · hlc: 노랑 칸 (r, c)"""
    o = []; R, C = len(rows), len(rows[0]); W, Hh = C * cw, R * ch
    for r in range(R):
        for c in range(C):
            if (r, c) in hlc: o.append(f'<rect x="{x + c * cw + 2}" y="{y + r * ch + 2}" width="{cw - 4}" height="{ch - 4}" fill="{YEL}"/>')
            o.append(f'<text x="{x + c * cw + cw / 2}" y="{y + r * ch + ch / 2 + fs * .36:.1f}" font-size="{fs}" font-weight="700" text-anchor="middle">{rows[r][c]}</text>')
    for sx, d in ((x - 4, 9), (x + W + 4, -9)):
        o.append(f'<path d="M{sx + d} {y - 4} H{sx} V{y + Hh + 4} H{sx + d}" fill="none" stroke="#000" stroke-width="1.8"/>')
    return ''.join(o)

def fig_matmul():
    """영상 판서: M₁ (2 × 3) × M₂ (3 × 2) = M′ (2 × 2), (1, 0) 칸 = M₁ 의 row 1 · M₂ 의 column 0"""
    o = ['<svg viewBox="0 0 640 182" role="img" style="max-width:150mm;display:block;margin:0 auto"><title>matrix multiplication</title>']
    o.append(matrix(40, 46, [['a', 'b', 'c'], ['d', 'e', 'f']], 38, 36, hlc={(1, 0), (1, 1), (1, 2)}))
    o.append(matrix(204, 28, [['A', 'D'], ['B', 'E'], ['C', 'F']], 38, 36, hlc={(0, 0), (1, 0), (2, 0)}))
    o.append(matrix(352, 46, [['aA+bB+cC', 'aD+bE+cF'], ['dA+eB+fC', 'dD+eE+fF']], 118, 36, hlc={(1, 0)}, fs=16))
    o.append('<text x="177" y="104" font-size="22" font-weight="700" text-anchor="middle">×</text><text x="314" y="104" font-size="22" font-weight="700" text-anchor="middle">=</text>')
    for x, y, t in ((26, 70, '0'), (26, 106, '1'), (338, 70, '0'), (338, 106, '1')):   # row 번호
        o.append(f'<text x="{x}" y="{y}" font-size="13" font-weight="600" fill="#555" text-anchor="middle">{t}</text>')
    for x, y, t in ((190, 51, '0'), (190, 87, '1'), (190, 123, '2')):                     # M₂ 의 row 번호
        o.append(f'<text x="{x}" y="{y}" font-size="13" font-weight="600" fill="#555" text-anchor="middle">{t}</text>')
    for x, y, t in ((59, 34, '0'), (97, 34, '1'), (135, 34, '2'), (223, 16, '0'), (261, 16, '1'), (411, 34, '0'), (529, 34, '1')):   # column 번호
        o.append(f'<text x="{x}" y="{y}" font-size="13" font-weight="600" fill="#555" text-anchor="middle">{t}</text>')
    o.append(f'<text x="97" y="168" font-size="16" font-weight="800" text-anchor="middle">{sub("M", "1", 16)} (2 × 3)</text>')
    o.append(f'<text x="242" y="168" font-size="16" font-weight="800" text-anchor="middle">{sub("M", "2", 16)} (3 × 2)</text>')
    o.append('<text x="470" y="168" font-size="16" font-weight="800" text-anchor="middle">M′ (2 × 2)</text>')
    o.append('</svg>'); return ''.join(o)

def fig_split():
    """마지막 multiplication 에서 split — M′ = M₁ ~ Mᵢ, M″ = Mᵢ₊₁ ~ Mₙ"""
    fs = 17; o = ['<svg viewBox="0 0 640 156" role="img" style="max-width:150mm;display:block;margin:0 auto"><title>split</title>']
    xs = [(40, sub('M', '1', fs), 'p₁ × p₂'), (110, sub('M', '2', fs), 'p₂ × p₃'), (180, '⋯', ''), (250, sub('M', 'i', fs), 'pᵢ × pᵢ₊₁'),
          (390, sub('M', 'i+1', fs), 'pᵢ₊₁ × pᵢ₊₂'), (470, '⋯', ''), (540, sub('M', 'n', fs), 'pₙ × pₙ₊₁')]
    for x, t, s in xs:
        if t != '⋯': o.append(f'<rect x="{x - 28}" y="20" width="56" height="34" fill="#fff" stroke="#000" stroke-width="1.5"/>')
        o.append(f'<text x="{x}" y="{43}" font-size="{fs}" font-weight="800" text-anchor="middle">{t}</text>')
        if s: o.append(f'<text x="{x}" y="72" font-size="12" font-weight="600" fill="#555" text-anchor="middle">{s}</text>')
    o.append(f'<line x1="320" y1="8" x2="320" y2="86" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/><text x="320" y="100" font-size="13" font-weight="700" fill="{RED}" text-anchor="middle">마지막 multiplication</text>')
    for x1, x2, lab, sz in ((12, 278, 'M′', 'p₁ × pᵢ₊₁'), (362, 568, 'M″', 'pᵢ₊₁ × pₙ₊₁')):
        o.append(f'<path d="M{x1} 110 V118 H{x2} V110" fill="none" stroke="#000" stroke-width="1.6"/><line x1="{(x1 + x2) / 2}" y1="118" x2="{(x1 + x2) / 2}" y2="126" stroke="#000" stroke-width="1.6"/>')
        o.append(f'<text x="{(x1 + x2) / 2}" y="148" font-size="17" font-weight="800" text-anchor="middle">{lab} <tspan font-size="14" font-weight="700">({sz})</tspan></text>')
    o.append('</svg>'); return ''.join(o)

def fig_tab(n, val=None, *, fill=None, txt=None, target=None, cw=58, fs=17, maxw=None, title='DP table'):
    """DP table — row a, column b. a > b 칸 = × (존재 X), 대각선 = 0 (base case)
    val: (a, b) → 값 · fill: (a, b) → 색 · txt: (a, b) → 칸 글자 (val 보다 우선) · target: 빨강 테두리 칸"""
    val, fill, txt = val or {}, fill or {}, txt or {}
    X0, Y0, ch = 44, 30, cw * .62; W, Hh = X0 + n * cw + 6, Y0 + n * ch + 6
    st = f' style="max-width:{maxw}mm;display:block;margin:0 auto"' if maxw else ''
    o = [f'<svg viewBox="0 0 {W} {Hh}" role="img"{st}><title>{title}</title>']
    o.append(f'<text x="{X0 - 22}" y="{Y0 - 10}" font-size="{fs * .8:.1f}" font-weight="700" text-anchor="middle" fill="#555">a \\ b</text>')
    for k in range(1, n + 1):
        o.append(f'<text x="{X0 + (k - .5) * cw}" y="{Y0 - 9}" font-size="{fs * .85:.1f}" font-weight="800" text-anchor="middle">{k}</text>')
        o.append(f'<text x="{X0 - 14}" y="{Y0 + (k - .5) * ch + fs * .32:.1f}" font-size="{fs * .85:.1f}" font-weight="800" text-anchor="middle">{k}</text>')
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            x, y = X0 + (b - 1) * cw, Y0 + (a - 1) * ch
            f = fill.get((a, b), GRY if a > b else '#fff')
            o.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch:.1f}" fill="{f}" stroke="#000" stroke-width="1.1"/>')
            t = txt.get((a, b), '×' if a > b else ('0' if a == b else val.get((a, b), '')))
            col = '#888' if a > b else '#000'
            o.append(f'<text x="{x + cw / 2}" y="{y + ch / 2 + fs * .36:.1f}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="{col}">{t}</text>')
    if target:
        a, b = target; o.append(f'<rect x="{X0 + (b - 1) * cw + 1.5}" y="{Y0 + (a - 1) * ch + 1.5:.1f}" width="{cw - 3}" height="{ch - 3:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>')
    o.append('</svg>'); return ''.join(o)

# ㄱ 모양 — DP[1][5] 를 구할 때 필요한 칸 (같은 색 = 같은 i 에서 더하는 두 칸)
def fig_lshape():
    """영상 판서 그대로의 일반형 — (a, b) 에 필요한 칸 = row a 의 왼쪽 + column b 의 아래 (ㄱ 모양). 같은 색 = 같은 i"""
    cols, rows = ['a', 'a+1', '⋯', 'b−1', 'b'], ['a', 'a+1', 'a+2', '⋮', 'b']
    cw, ch, X0, Y0, fs = 96, 44, 58, 34, 17
    cell = {(0, 0): ('(a, a)', BLU), (0, 1): ('(a, a+1)', GRN), (0, 2): ('⋯', None), (0, 3): ('(a, b−1)', PUR), (0, 4): ('(a, b)', YEL),
            (1, 4): ('(a+1, b)', BLU), (2, 4): ('(a+2, b)', GRN), (3, 4): ('⋮', None), (4, 4): ('(b, b)', PUR)}
    W, Hh = X0 + 5 * cw + 8, Y0 + 5 * ch + 8
    o = [f'<svg viewBox="0 0 {W} {Hh}" role="img" style="max-width:128mm;display:block;margin:0 auto"><title>ㄱ 모양</title>']
    o.append(f'<text x="{X0 - 26}" y="{Y0 - 12}" font-size="14" font-weight="700" text-anchor="middle" fill="#555">a \\ b</text>')
    for k in range(5):
        o.append(f'<text x="{X0 + (k + .5) * cw}" y="{Y0 - 11}" font-size="16" font-weight="800" text-anchor="middle">{cols[k]}</text>')
        o.append(f'<text x="{X0 - 20}" y="{Y0 + (k + .5) * ch + 6}" font-size="16" font-weight="800" text-anchor="middle">{rows[k]}</text>')
    for r in range(5):
        for c in range(5):
            t, f = cell.get((r, c), ('', None))
            o.append(f'<rect x="{X0 + c * cw}" y="{Y0 + r * ch}" width="{cw}" height="{ch}" fill="{f or "#fff"}" stroke="#bbb" stroke-width="1"/>')
            if t: o.append(f'<text x="{X0 + (c + .5) * cw}" y="{Y0 + (r + .5) * ch + 6}" font-size="{fs}" font-weight="800" text-anchor="middle">{t}</text>')
    x1, x2, y1, y2 = X0, X0 + 5 * cw, Y0, Y0 + 5 * ch              # ㄱ 모양 테두리 (판서의 파란 선)
    o.append(f'<path d="M{x1} {y1} H{x2} V{y2} H{x2 - cw} V{y1 + ch} H{x1} Z" fill="none" stroke="#0EA5E9" stroke-width="3.5"/>')
    o.append(f'<rect x="{x2 - cw + 2}" y="{y1 + 2}" width="{cw - 4}" height="{ch - 4}" fill="none" stroke="{RED}" stroke-width="3"/>')
    o.append('</svg>'); return ''.join(o)
FIG_L = fig_lshape()
DCOL = {1: BLU, 2: GRN, 3: YEL}                 # diagonal (b − a) 별 색
def fig_order():
    """채우는 order — fig_lshape 와 같은 양식. 칸 글자 (d) = b − a, 같은 색 = 같은 diagonal"""
    n, cw, ch, X0, Y0 = 4, 96, 44, 58, 34
    W, Hh = X0 + n * cw + 8, Y0 + n * ch + 8
    o = [f'<svg viewBox="0 0 {W} {Hh}" role="img" style="max-width:{128 * W / 546:.1f}mm;display:block;margin:0 auto"><title>채우는 order</title>']
    o.append(f'<text x="{X0 - 26}" y="{Y0 - 12}" font-size="14" font-weight="700" text-anchor="middle" fill="#555">a \\ b</text>')
    for k in range(1, n + 1):
        o.append(f'<text x="{X0 + (k - .5) * cw}" y="{Y0 - 11}" font-size="16" font-weight="800" text-anchor="middle">{k}</text>')
        o.append(f'<text x="{X0 - 20}" y="{Y0 + (k - .5) * ch + 6}" font-size="16" font-weight="800" text-anchor="middle">{k}</text>')
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            x, y = X0 + (b - 1) * cw, Y0 + (a - 1) * ch
            f = DCOL[b - a] if b > a else '#fff'
            t = f'({b - a})' if b > a else ('0' if a == b else '×')
            o.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{f}" stroke="#bbb" stroke-width="1"/>')
            o.append(f'<text x="{x + cw / 2}" y="{y + ch / 2 + 6}" font-size="17" font-weight="800" text-anchor="middle" fill="{"#bbb" if a > b else "#000"}">{t}</text>')
    o.append('</svg>'); return ''.join(o)
FIG_ORDER = fig_order()
# 영상 예제 — 칸이 채워지는 모습
def t3(k):
    cells = [(1, 2), (2, 3), (1, 3)][:k]
    return fig_tab(3, {c: str(D3[c]) for c in cells}, fill={cells[-1]: YEL} if cells else {}, target=(1, 3), cw=64, fs=18, title=f'matrix 3개 ({k})')
FIG_T3 = [t3(k) for k in range(4)]
# matrix 4개 — 최종 table
FIG_T4 = fig_tab(4, {k: str(v) for k, v in D4.items() if k[0] < k[1]}, fill={(a, b): DCOL[b - a] for a in range(1, 5) for b in range(a + 1, 5)}, target=(1, 4), maxw=78, title='matrix 4개')

def figs2(items):
    return '<div class="figrow">' + ''.join(f'<figure>{f}<figcaption>{c}</figcaption></figure>' for f, c in items) + '</div>'
def figs3(items):
    return '<div class="figrow" style="grid-template-columns:1fr 1fr 1fr;gap:4mm">' + ''.join(f'<figure>{f}<figcaption>{c}</figcaption></figure>' for f, c in items) + '</div>'

# ═════════ 본문 ═════════
M = lambda s: f'M<sub>{s}</sub>'
p = lambda s: f'P[{s}]'                          # list P 의 칸 (판서: 대문자 P)
ps = lambda s: f'p<sub>{s}</sub>'               # matrix 크기 (판서: M 아래 p₁ × p₂ …)
DP = lambda a, b: f'DP[{a}][{b}]'
def SIG(lo, hi):
    """Σ 아래 = 시작, 위 = 끝 (수식처럼 범위를 Σ 위아래에)"""
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1;margin:0 .15em">'
            f'<span style="font-size:.8em">{hi}</span><span style="font-size:2em;line-height:.95">Σ</span><span style="font-size:.8em">{lo}</span></span>')
def MIN(lo, mark=False):
    """min 아래에 범위 (판서처럼) — mark: 형광펜 안에 들어갈 때 min 글자에도 형광펜이 이어지게"""
    m = '<mark>min</mark>' if mark else 'min'
    return f'<span style="display:inline-flex;flex-direction:column;align-items:center;line-height:1.05;margin:0 .1em"><span>{m}</span><span style="font-size:.68em">{lo}</span></span>'
REC = f'{DP("a", "b")} = {MIN("i = a, …, b−1", mark=True)} ( {DP("a", "i")} + {DP("i+1", "b")} + {p("a")}·{p("i+1")}·{p("b+1")} )'
def given(P, note=''):
    """input P 를 먼저 쓰고, 그로부터 알 수 있는 matrix 크기를 아래 표로 — M₁ × M₂ × … 아래에 P[i] × P[i+1]"""
    n = len(P) - 2; head, row, w = [], [], []
    for k in range(1, n + 1):
        if k > 1: head.append('^×'); row.append(''); w.append('4%')
        head.append(f'^{M(k)}'); row.append(f'{P[k]} × {P[k + 1]}'); w.append('12%')
    return f'<p>input: P = [None, {", ".join(map(str, P[1:]))}]{note}</p>' + table(head, [row], w)
CH = []

# 1 ──────────────────────────────
CH.append(('1', 'Dynamic programming', '11/16 대체 영상', [
 unit('', f'''<dl class="def"><dt>DP</dt><dd>Dynamic Programming{fn('참고', '기말 범위 (11/16 영상): 중간고사 이후 배운 DP 예시 (LCS, matrix 곱) 중 ' + hl('matrix 곱 DP 에서 1문제는 무조건 출제') + ', 그다음은 greedy 부터 공부. 마지막 판서: "스스로 점화식 설계할 줄 아셔야!!" · "matrix 가 4개일 때 실제 표 채우기" (6장).') + fn('판서 정정', '"longest common sequence" → longest common subsequence (LCS).')}</dd>
 <dt>DC</dt><dd>Divide and Conquer<br>큰 문제를 바로 풀지 않고 작은 문제로 split → 작은 문제를 recursive call 로 풂<br>단점: {hl('같은 input 을 가진 recursive call 을 여러 번')} → 매우 비효율적</dd>
 <dt>DP table</dt><dd>한 번 구한 값을 input 별로 DP table 에 저장 → 같은 input 이 다시 나오면 {hl('table 의 값을 불러와서 사용')}</dd></dl>'''),
 unit('DP 의 step', f'''{table(['^step', '하는 일'], [
   ['(1)', '해를 분석 → subproblem 으로 split'],
   ['(2)', 'subproblem 의 해로 큰 문제의 해를 표현 → <b>recurrence</b>'],
   ['(3)', 'DP table 에 정해진 order 로 값을 채움'],
   ['(4)', 'correctness proof']], ['12%', '88%'])}
 <ul class="dot"><li>(1) (2) 는 DC 와 동일</li>
 <li>(4) : {hl('recurrence 를 잘 세웠다는 것 자체가 correctness 의 증명')} → (1) ~ (3) 만 생각하면 됨</li></ul>'''),
]))

# 2 ──────────────────────────────
CH.append(('2', 'Matrix multiplication', '11/16 대체 영상', [
 unit('', f'''<figure>{fig_matmul()}</figure>
 {table(['', '내용'], [
   ['multiplication 조건', f'{M(1)} 의 column 수 = {M(2)} 의 row 수 ({hl("p × q")} 와 {hl("q × r")})'],
   ['result size', 'p × r'],
   ['element', f'M′[i][j] = {SIG("k = 0", "q − 1")} {M(1)}[i][k] × {M(2)}[k][j]<br>ex) M′[1][0] = {SIG("k = 0", "2")} {M(1)}[1][k] × {M(2)}[k][0] = dA + eB + fC' + fn('참고', '여기서만 row · column 번호를 0 부터 셈 (python 처럼). matrix 이름 M₁, M₂ 와 P[1] 은 1 부터.') + f'{fn("판서 정정", "(1, 0) 칸을 처음에 dD + eE + fF 처럼 말했다가 dA + eB + fC 로 고치심.")}'],
   ['cost', hl('O(pqr)')],
   ['교환법칙', '성립하지 않음'],
   ['결합법칙', '성립']], ['24%', '76%'])}'''),
]))

# 3 ──────────────────────────────
CH.append(('3', 'Matrix chain problem', '11/16 대체 영상', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>matrix n 개의 multiplication 을 {hl('cost 가 minimum 이 되는 order')} 로 계산
 {table([f'^{M(1)}', '^×', f'^{M(2)}', '^× ⋯ ×', f'^{M("i")}', '^×', f'^{M("i+1")}', '^× ⋯ ×', f'^{M("n")}', '^result'], [[f'{ps(1)} × {ps(2)}', '', f'{ps(2)} × {ps(3)}', '', f'{ps("i")} × {ps("i+1")}', '', f'{ps("i+1")} × {ps("i+2")}', '', f'{ps("n")} × {ps("n+1")}', f'{ps(1)} × {ps("n+1")}']], ['12%', '3%', '12%', '8%', '12%', '3%', '14%', '8%', '13%', '15%'])}</dd>
 <dt>input</dt><dd>list P = [None, {p(1)}, {p(2)}, …, {p("n+1")}]<br>({M("i")} 의 크기 = {p("i")} × {p("i+1")}){fn('보충', 'list 의 index 는 0 부터 → 0 번 칸을 None 으로 비워 P[1] 이 M₁ 의 row 수가 되게 맞춘 것. 이웃한 matrix 는 크기 하나를 공유하므로 matrix n 개 → P 는 n + 1 개.')}</dd>
 <dt>output</dt><dd>minimum cost (= {DP(1, "n")})</dd>
 <dt>example</dt><dd>input: P = [None, 2, 3, 2, 5] (= {M(1)} × {M(2)} × {M(3)})</dd></dl>'''),
 unit('example — matrix 3개', f'''{given(P3)}
 {table(['order', '1st multiplication', '2nd multiplication', '^cost'], [
   ('sel', [f'({M(1)} × {M(2)}) × {M(3)}', '2 × 3 × 2 = 12 → 2 × 2', '2 × 2 × 5 = 20', '32']),
   [f'{M(1)} × ({M(2)} × {M(3)})', '3 × 2 × 5 = 30 → 3 × 5', '2 × 3 × 5 = 30', '60']], ['28%', '30%', '28%', '14%'])}
 <ul class="dot"><li>result 는 같지만 {hl('order 에 따라 cost 가 다름')}</li></ul>'''),
]))

# 4 ──────────────────────────────
CH.append(('4', 'Recurrence', '11/16 대체 영상', [
 unit('step (1) — subproblem 으로 split', f'''<figure>{fig_split()}</figure>
 <ul class="dot"><li>cost = M′ cost + M″ cost + {hl('p₁ × pᵢ₊₁ × pₙ₊₁')}</li>
 <li>전체가 minimum → M′, M″ 도 각각 minimum cost{fn('보충', '8주차 1차시: 작은 문제의 최적 해로 큰 문제의 최적 해를 만듦. M′ 을 더 싸게 계산하는 order 가 있다면 그것으로 바꿔 전체 cost 를 줄일 수 있기 때문.')}</li></ul>
 <p>cost({M(1)} × ⋯ × {M("n")}) = {MIN("i")} ( cost({M(1)} × ⋯ × {M("i")}) + cost({M("i+1")} × ⋯ × {M("n")}) + p₁ pᵢ₊₁ pₙ₊₁ ){fn('보충', 'i 의 범위는 판서에 없음 → i = 1, …, n − 1 (M′, M″ 모두 matrix 가 최소 1개).')}</p>'''),
 unit('step (2) — recurrence', f'''<dl class="def"><dt>{DP("a", "b")}</dt><dd>{M("a")} × ⋯ × {M("b")} minimum cost (단, a ≤ b)</dd>
 <dt>recurrence</dt><dd>{hl(REC)}{fn('주의', 'M″ = M<sub>i+1</sub> ~ M<sub>b</sub> 의 column 수는 M<sub>b</sub> 의 column = P[b+1] (P[b] 가 아님). 첫 인수도 M′ 의 row 수 P[a] (P[i] 가 아님).') + fn('참고', '8주차 1차시는 같은 식을 DP[i][j] = min<sub>k = i … j−1</sub> (DP[i][k] + DP[k+1][j] + P[i]·P[k+1]·P[j+1]) 로 썼다 (a → i, b → j, i → k). 8주차에 확인 필요로 남긴 첫 인수는 영상 판서로 확인 — P[i] (= 영상의 P[a]) 가 맞다.')}</dd>
 <dt>base case</dt><dd>{DP("i", "i")} = 0{fn('보충', 'matrix 1개 → multiplication 없음.')}<br>a &gt; b = None (table 의 × 칸){fn('보충', 'M<sub>a</sub> × ⋯ × M<sub>b</sub> 에서 a &gt; b 인 구간은 존재하지 않음 (판서: 존재 X). recurrence 는 a ≤ i, i + 1 ≤ b 인 칸만 쓰므로 이 칸을 읽을 일이 없음.')}</dd>
 <dt>답</dt><dd>{DP(1, "n")}</dd></dl>'''),
 unit('i 에 따라 필요한 칸', f'''{table(['^i', 'M′ cost', 'M″ cost', '마지막 multiplication cost'], [
   ['a', DP('a', 'a'), DP('a+1', 'b'), f'{p("a")}·{p("a+1")}·{p("b+1")}'],
   ['a + 1', DP('a', 'a+1'), DP('a+2', 'b'), f'{p("a")}·{p("a+2")}·{p("b+1")}'],
   ['a + 2', DP('a', 'a+2'), DP('a+3', 'b'), f'{p("a")}·{p("a+3")}·{p("b+1")}'],
   ['⋮', '⋮', '⋮', '⋮'],
   ['b − 1', DP('a', 'b−1'), DP('b', 'b'), f'{p("a")}·{p("b")}·{p("b+1")}']], ['14%', '26%', '26%', '34%'])}
 <ul class="dot"><li>{hl('sum (cost) 가 minimum 이 되는 i 를 선택')}</li></ul>'''),
]))

# 5 ──────────────────────────────
def mtable(head, groups, widths, merge):
    """같은 step 의 행을 묶는 표 — merge 열은 첫 행에만 쓰고 rowspan 으로 병합. groups: [(sel 행 번호, [행, …]), …]
    step 경계 (그룹 마지막 행 · 병합 칸) 는 같은 선으로 그어 윤곽선이 어긋나지 않게, 마지막 그룹은 표 아래 굵은 선"""
    cg = ''.join(f'<col style="width:{w}">' for w in widths)
    th = ''.join(f'<th class="{"c" if h.startswith("^") else ""}">{h.lstrip("^")}</th>' for h in head)
    tr = ''
    for gi, (sel, rows) in enumerate(groups):
        edge = '1pt solid var(--line)' if gi == len(groups) - 1 else '.5pt solid var(--line)'
        for ri, r in enumerate(rows):
            tr += f'<tr class="{"sel" if ri == sel and len(rows) > 1 else ""}">'
            last = ri == len(rows) - 1
            for ci, cell in enumerate(r):
                c = 'c' if head[ci].startswith('^') else ''
                if ci in merge:
                    if ri == 0: tr += f'<td class="{c}" rowspan="{len(rows)}" style="vertical-align:middle;background:#fff;border-bottom:{edge}">{cell}</td>'
                else: tr += f'<td class="{c}" style="vertical-align:middle;white-space:nowrap' + (f';border-bottom:{edge}' if last else '') + f'">{cell}</td>'
            tr += '</tr>'
    return f'<table class="t"><colgroup>{cg}</colgroup><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'
CY, CG, CB = '#FFD84D', '#86EFAC', '#93C5FD'      # 판서의 색 표시: a (노랑) · i+1 (초록) · b+1 (파랑)
def mk(v, col):
    return f'<span style="background:{col};border-radius:1.2mm;padding:0 .7mm">{v}</span>'
def expr(a, i, b):
    """DP[a][i] + DP[i+1][b] + P[a]P[i+1]P[b+1] — 판서처럼 같은 수끼리 같은 색 (P[b+1] = b 다음 칸)"""
    return f'DP[{mk(a, CY)}][{i}] + DP[{mk(i + 1, CG)}][{mk(b, CB)}] + P[{mk(a, CY)}]P[{mk(i + 1, CG)}]P[{mk(b + 1, CB)}]'
def groups(D, C, P, cells):
    out = []
    for step, (a, b) in enumerate(cells, 1):
        c = C[(a, b)]; m = min(c)
        out.append((c.index(m), [[f'({step})', DP(a, b), f'{a} ≤ i &lt; {b}', str(i), expr(a, i, b),
                    f'{D[(a, i)]} + {D[(i + 1, b)]} + {P[a]}×{P[i + 1]}×{P[b + 1]} = {x}', str(m[0])] for x, i in c]))
    return out
MHEAD, MW, MM = ['^step', 'DP', '범위', '^i', '식', 'sum (cost)', '^DP 값 (min)'], ['6%', '10%', '9%', '4%', '39%', '20%', '12%'], {0, 1, 2, 6}
g3 = groups(D3, C3, P3, [(1, 2), (2, 3), (1, 3)])
CH.append(('5', 'DP table', '11/16 대체 영상', [
 unit('', f'''<figure>{FIG_L}<figcaption>(a, b) = {DP("a", "b")} · 같은 색 = 같은 i</figcaption></figure>
 <ul class="dot"><li>{DP("a", "b")} = {hl('같은 row 의 왼쪽 칸')} + {hl('같은 column 의 아래 칸')}<br>→ {hl('ㄱ 모양')}의 값을 모두 알아야 함</li></ul>'''),
 unit('step (3) — 채우는 order', f'''<figure>{FIG_ORDER}<figcaption>(1) → (2) → (3) order 로 채움 · (d) = b − a, 같은 색 = 같은 diagonal</figcaption></figure>'''),
 unit('example — matrix 3개', f'''{given(P3)}
 {mtable(MHEAD, g3, MW, MM)}
 {figs3([(FIG_T3[1], '(1)'), (FIG_T3[2], '(2)'), (FIG_T3[3], '(3)')])}'''),
]))

# 6 ──────────────────────────────
g4 = groups(D4, C4, P4, [(1, 2), (2, 3), (3, 4), (1, 3), (2, 4), (1, 4)])
CH.append(('6', 'Example — matrix 4개', '8주차 1차시 예제 값', [
 unit('', f'''{given(P4, fn('참고', '11/16 영상 마지막 판서 — "스스로 점화식 설계할 줄 아셔야!!", "행렬이 4개일 때 실제 표 채우기". 영상은 matrix 3개만 풀었으므로 8주차 1차시 예제 (matrix 6개) 의 앞 4개로 채웠다. 값은 8주차 table 과 같다.'))}
 {mtable(MHEAD, g4, MW, MM)}'''),
 unit('완성된 table', f'''<div class="figrow"><figure>{FIG_T4}<figcaption>파랑 (1) → 초록 (2) → 노랑 (3) = 답</figcaption></figure>
 <div><ul class="dot"><li>{DP(1, 4)} = min(400, 240, 160) = {hl('160')}</li>
 <li>order : {paren(S4, 1, 4)}{fn('보충', '칸마다 minimum 이 된 i 를 기록해 두면 order 를 되찾을 수 있다 — DP[1][4] 는 i = 3 → (M₁ ~ M₃) × M₄, DP[1][3] 은 i = 2 → (M₁ × M₂) × M₃. 검산: 30 + 2×3×5 + 2×5×10 = 160. 수업에서 다루지 않음.')}</li></ul></div></div>'''),
]))

# 7 ──────────────────────────────
CH.append(('7', 'Running time', '8주차 1차시 (영상에서는 다루지 않음)', [
 unit('', f'''<p>order = 괄호 묶기 — ex) matrix 4개 → 5가지</p>
 <p style="font-family:inherit">((({M(1)}{M(2)}){M(3)}){M(4)}), (({M(1)}{M(2)})({M(3)}{M(4)})), (({M(1)}({M(2)}{M(3)})){M(4)}), ({M(1)}(({M(2)}{M(3)}){M(4)})), ({M(1)}({M(2)}({M(3)}{M(4)})))</p>
 {table(['matrix 개수 n', '^3', '^4', '^5', '^6', '^7', '^n'], [['괄호 묶기 경우의 수'] + [str(catalan(m)) for m in range(3, 8)] + ['C<sub>n−1</sub> ~ C · 4<sup>n</sup>' + fn('보충', '~ 는 등호가 아니라 "n 이 커질 때 대략 이 꼴로 자란다" 는 뜻 (8주차: 증명 없이 결과만 소개). 이 수열을 Catalan number 라 부른다.')]], ['30%', '9%', '9%', '9%', '9%', '9%', '25%'])}
 {table(['방법', '이유', '^수행시간'], [
   ['모든 order 를 다 계산', '경우의 수 C<sub>n−1</sub> ~ C · 4<sup>n</sup>', 'O(4<sup>n</sup>)'],
   ('tot', ['DP', '칸 약 n<sup>2</sup> 개 × 칸마다 i 후보 최대 n 개', hl('O(n<sup>3</sup>)')])], ['30%', '48%', '22%'])}'''),
]))

build(OUT, title='Matrix chain (DP) 개념노트', run='알고리즘 - 개념노트 - Matrix chain (DP)',
      kick='알고리즘 · 윤지현 교수님 · 8주차 1차시 · 11/16 대체 영상', h1='Matrix chain multiplication', h1_en='행렬 곱셈 순서 (동적 계획법)',
      chapters=CH, pdf='matrix.pdf', pre_page=('용어 표기', glossary([
        ('DP', [('DP (Dynamic Programming)', '동적 계획법'), ('DC (Divide and Conquer)', '분할 정복'), ('subproblem', '부분 문제'), ('recurrence', '점화식'), ('recursive call', '재귀 호출'), ('DP table', 'DP 테이블'), ('base case', '바닥 조건'), ('correctness proof', '정확성 증명')]),
        ('matrix', [('matrix', '행렬'), ('row · column', '행 · 열'), ('element', '원소 · 요소'), ('matrix multiplication', '행렬 곱셈'), ('diagonal', '대각선')]),
        ('문제', [('matrix chain multiplication', '행렬 곱셈 순서 (연쇄 행렬 곱셈)'), ('order', '순서'), ('cost', '비용 (연산 횟수)'), ('split', '분할'), ('minimum', '최소'), ('running time', '수행시간')]),
        ('공통', [('problem · example', '문제 · 예제'), ('input · output', '입력 · 출력'), ('step', '단계'), ('list · index', '리스트 · 인덱스')])],
        note='')))
print('ok', OUT, len(FN), 'notes')
