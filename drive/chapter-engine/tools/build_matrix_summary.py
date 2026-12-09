# 정리노트 — 행렬 곱셈 순서 (개념노트 matrix.html 의 압축본)
# 시험 범위: 점화식 세우기 + 행렬 4개 표 채우기 (기말 1문제, 교수님) → 그 두 가지 중심으로 줄임
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapgen import *
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'algorithm/summary/matrix.html')

# ── 검증 (개념노트와 같은 계산) ──
def mc(P):
    """DP[a][b] = min_{i=a..b-1} (DP[a][i] + DP[i+1][b] + P[a]·P[i+1]·P[b+1]) — 짧은 구간 (diagonal) 부터"""
    n = len(P) - 2; DP = {(a, a): 0 for a in range(1, n + 1)}; CAND = {}
    for d in range(1, n):
        for a in range(1, n - d + 1):
            b = a + d
            CAND[(a, b)] = [DP[(a, i)] + DP[(i + 1, b)] + P[a] * P[i + 1] * P[b + 1] for i in range(a, b)]
            DP[(a, b)] = min(CAND[(a, b)])
    return DP, CAND
P3 = [None, 2, 3, 2, 5]; D3, C3 = mc(P3)
assert D3[(1, 2)] == 12 and D3[(2, 3)] == 30 and C3[(1, 3)] == [60, 32] and D3[(1, 3)] == 32
P4 = [None, 2, 5, 3, 5, 10]; D4, C4 = mc(P4)
assert C4[(1, 3)] == [125, 60] and C4[(2, 4)] == [300, 325] and C4[(1, 4)] == [400, 240, 160]
assert {k: v for k, v in D4.items() if k[0] < k[1]} == {(1, 2): 30, (2, 3): 75, (3, 4): 150, (1, 3): 60, (2, 4): 300, (1, 4): 160}

DP = lambda a, b: f'DP[{a}][{b}]'
def MIN(lo):
    """min 아래에 범위 (개념노트 · 판서와 같은 모양)"""
    return f'<span style="display:inline-flex;flex-direction:column;align-items:center;line-height:1.05;margin:0 .1em"><span>min</span><span style="font-size:.68em">{lo}</span></span>'
REC = f'{DP("a", "b")} = {MIN("i = a, …, b−1")} ( {DP("a", "i")} + {DP("i+1", "b")} + P[a]P[i+1]P[b+1] )'
M = lambda k: f'M<sub>{k}</sub>'

def cand_rows(P, C, D, cells):
    """(a, b) 칸마다 i 별 후보 한 줄 — 최솟값 줄은 노랑"""
    rows = []
    for a, b in cells:
        for j, i in enumerate(range(a, b)):
            s = f'{D[(a, i)]} + {D[(i + 1, b)]} + {P[a]}·{P[i + 1]}·{P[b + 1]}'
            r = [DP(a, b) if j == 0 else '', str(i), s, f'<b>{C[(a, b)][j]}</b>' if C[(a, b)][j] == D[(a, b)] else str(C[(a, b)][j])]
            rows.append(('sel', r) if C[(a, b)][j] == D[(a, b)] and b - a > 1 else r)
    return rows
def dp_grid(D, n):
    """완성된 DP table — row = a, column = b, a > b 칸은 ×"""
    rows = []
    for a in range(1, n + 1):
        r = [f'<b>{a}</b>']
        for b in range(1, n + 1):
            r.append('×' if a > b else (f'<b>{D[(a, b)]}</b>' if (a, b) == (1, n) else str(D[(a, b)])))
        rows.append(r)
    return table(['^a \\ b'] + [f'^{b}' for b in range(1, n + 1)], rows, ['16%'] + ['21%'] * n)

CH = []
# 1 ────────────────
CH.append(('1', '동적 계획법', '11/16 영상', 3, [
 sunit('동적 계획법 (DP) 의 4 step', f'''<ol class="num"><li>부분 문제 (subproblem) 로 분할 (split) — 분할 정복 (DC) 과 같은 생각</li>
 <li>점화식 (recurrence) 세우기 — 여기까지 DC 와 같음</li>
 <li>DP table 을 정해진 순서로 채우기 — 같은 재귀 호출 (recursive call) 을 반복하지 않음</li>
 <li>정확성 증명 (correctness proof)</li></ol>''', 3),
]))
# 2 ────────────────
CH.append(('2', '행렬 곱셈과 문제', '11/16 영상', 4, [
 sunit('행렬 곱셈 (matrix multiplication)', f'''<dl class="def"><dt>조건</dt><dd>{M(1)} 의 열 (column) 수 = {M(2)} 의 행 (row) 수</dd>
 <dt>크기</dt><dd>(p × q) × (q × r) → {hl('p × r')}</dd>
 <dt>비용</dt><dd>{hl('O(pqr)')} → 비용 (cost) 은 p · q · r 로 셈</dd>
 <dt>법칙</dt><dd>교환법칙 성립하지 않음, 결합법칙 성립 → 곱셈 순서 (order) 만 고를 수 있음</dd></dl>''', 4),
 sunit('행렬 곱셈 순서 문제 (matrix chain)', f'''<dl class="def"><dt>문제</dt><dd>{M(1)} × {M(2)} × ⋯ × {M('n')} 의 곱셈 순서 중 {hl('cost 가 최소')}인 것</dd>
 <dt>입력</dt><dd>list P = [None, P[1], …, P[n+1]] — {M('i')} 의 크기 = {hl('P[i] × P[i+1]')}</dd>
 <dt>예시</dt><dd>P = [None, 2, 3, 2, 5]<br>→ {M(1)} 2 × 3, {M(2)} 3 × 2, {M(3)} 2 × 5</dd></dl>
 {table(['순서', '1st', '2nd', '^cost'], [('sel', ['(M₁ × M₂) × M₃', '2·3·2 = 12', '2·2·5 = 20', '<b>32</b>']), ['M₁ × (M₂ × M₃)', '3·2·5 = 30', '2·3·5 = 30', '60']], ['34%', '24%', '24%', '18%'])}
 <ul class="dot"><li>결과 (result) 는 같지만 순서에 따라 cost 가 다름</li>
 <li>수행시간 (running time): 모든 순서 계산 O(4<sup>n</sup>) → {hl('DP 로 O(n³)')}</li></ul>''', 5),
]))
# 3 ────────────────
CH.append(('3', '점화식', '11/16 영상', 6, [
 sunit('step (1) — 마지막 곱셈으로 분할', f'''<dl class="def"><dt>분할</dt><dd>마지막 곱셈 = M′ × M″ &nbsp;(M′ = {M(1)} ~ {M('i')}, M″ = {M('i+1')} ~ {M('n')})</dd>
 <dt>cost</dt><dd>M′ cost + M″ cost + {hl('p₁ · pᵢ₊₁ · pₙ₊₁')}</dd>
 <dt>최소</dt><dd>전체가 최소 → M′, M″ 도 각각 최소 cost</dd></dl>''', 6),
 sunit('step (2) — 점화식', f'''<dl class="def"><dt>DP[a][b]</dt><dd>{M('a')} × ⋯ × {M('b')} 의 최소 cost (단, a ≤ b)</dd></dl>
 <div class="eq" style="white-space:nowrap;letter-spacing:-.01em;font-size:.86em"><mark>{REC}</mark></div>
 <p class="sm">= M′ cost + M″ cost + 마지막 곱셈 cost (P[a] × P[i+1] 과 P[i+1] × P[b+1] 의 곱)</p>
 <dl class="def"><dt>바닥 조건</dt><dd>base case: DP[i][i] = 0 (행렬 1개 → 곱셈 없음)<br>a &gt; b 칸 = None</dd>
 <dt>답</dt><dd>{hl('DP[1][n]')} (오른쪽 위 칸)</dd></dl>
 {trap(['세 번째 인수는 <b>P[b+1]</b> (M″ 의 열 수) — P[b] 아님', '첫 인수는 <b>P[a]</b> (M′ 의 행 수) — P[i] 아님 (8주차 "확인 필요" → 영상으로 확정)', 'i 범위 a ~ <b>b − 1</b> (i = b 면 M″ 이 비어 버림)'])}''', 6),
]))
# 4 ────────────────
CH.append(('4', 'DP table 채우기', '11/16 영상 · 8주차', 7, [
 sunit('step (3) — 채우는 순서', f'''<dl class="def"><dt>ㄱ 모양</dt><dd>{DP('a', 'b')} = 같은 행의 왼쪽 칸 + 같은 열의 아래 칸 → 그 값을 모두 알아야 함</dd>
 <dt>순서</dt><dd>대각선 (diagonal) 단위로: b − a = 1 → 2 → 3 (짧은 구간부터)</dd></dl>
 <p>행렬 3개 (P = [None, 2, 3, 2, 5]): {DP(1, 2)} = 12, {DP(2, 3)} = 30 → {DP(1, 3)} = min(60, 32) = <b>32</b></p>''', 7),
 sunit('행렬 4개 — P = [None, 2, 5, 3, 5, 10]', f'''{table(['^칸', '^i', '식 (DP + DP + PPP)', '^sum'], cand_rows(P4, C4, D4, [(1, 2), (2, 3), (3, 4), (1, 3), (2, 4), (1, 4)]), ['22%', '8%', '50%', '20%'])}
 {dp_grid(D4, 4)}''', 9),
 sunit('', exam(['<b>기말 1문제</b>: 점화식을 스스로 세우고, 행렬 4개 표를 채우기 (교수님)',
                 '답안은 판서처럼 칸마다 min 으로 묶어 씀: DP[1][3] = min(i = 1 : 0 + 75 + 2·5·5 = 125, i = 2 : 30 + 0 + 2·3·5 = 60) = 60',
                 '기호가 바뀌어도 (C[s][e], k, 크기 d[i−1] × d[i]) 역할로 대응 — 문제지 응용 참고']) +
        trap(['같은 칸의 후보 중 <b>min 만</b> 표에 들어감 (125, 60 중 60)', '곱셈 순서 (괄호) 복원은 시험 범위 밖 — 표의 값이 중요'])),
]))

build_summary(OUT, title='행렬 곱셈 순서 정리노트', unit='행렬 곱셈 순서 Matrix chain', kick='', h1='행렬 곱셈 순서', h1_en='Matrix chain (DP)', lead='', chapters=CH, pdf='matrix.pdf')
print('ok', OUT)
