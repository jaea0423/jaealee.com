# 행렬 곱셈 순서 (DP) 문제지 3개 — mat-1a (기본 1회) / mat-1b (기본 2회) / mat-2 (응용)
# 교수님 안내 (11/16 영상): 기말 1문제 — 스스로 점화식 설계 + 행렬 4개일 때 실제 표 채우기. 이 두 가지만 중점, 다른 단원보다 적게
# 계산 값은 mc() 로 구하고 assert 로 확인
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bt_common import Bk, pre, ctab, page, OX
W = '2026년 12월 9일 작성'
SRC = {
 'mul': ['08-1', 's1', '행렬 곱셈'], 'three': ['08-1', 's2', '행렬 3개 — 순서와 비용'], 'all': ['08-1', 's3', '모든 순서 O(4ⁿ)'],
 'rec': ['08-1', 's4', '점화식 (11/16 영상)'], 'tab': ['08-1', 's5', 'DP 테이블 채우기 (11/16 영상)'], 'time': ['08-1', 's7', '수행시간 O(n³)'],
}
def src(*k): return [SRC[x] for x in k]
def P_(slug, title, scope, exam): page(slug, title, '기본' if '기본' in title else '응용', scope, exam, written=W)
def M(i, x='M'): return f'{x}<sub>{i}</sub>'

# ═════════ 계산 ═════════
def mc(P):
    """영상 점화식 그대로 — DP[a][b] = min_{i=a..b-1} (DP[a][i] + DP[i+1][b] + P[a]P[i+1]P[b+1]). 후보 (값, i) 도 돌려줌"""
    n = len(P) - 2
    D = {(a, a): 0 for a in range(1, n + 1)}; C = {}
    for d in range(1, n):                       # 짧은 구간 (diagonal) 부터
        for a in range(1, n - d + 1):
            b = a + d
            C[(a, b)] = [(D[(a, i)] + D[(i + 1, b)] + P[a] * P[i + 1] * P[b + 1], i) for i in range(a, b)]
            D[(a, b)] = min(C[(a, b)])[0]
    return D, C
def cells(n): return [(a, a + d) for d in range(1, n) for a in range(1, n - d + 1)]   # 채우는 순서

P3 = [None, 2, 3, 2, 5]; D3, C3 = mc(P3)                      # 11/16 영상
assert (D3[(1, 2)], D3[(2, 3)], [x for x, _ in C3[(1, 3)]], D3[(1, 3)]) == (12, 30, [60, 32], 32)
P4 = [None, 2, 5, 3, 5, 10]; D4, C4 = mc(P4)                  # 8주차 1차시 예제의 앞 4개 (개념노트 6장)
assert D4[(1, 4)] == 160 and [x for x, _ in C4[(1, 4)]] == [400, 240, 160]
PB = [None, 4, 3, 1, 5, 2]; DB, CB = mc(PB)                   # 기본 2회 새 값 — 답이 가운데 split (i = 2)
assert DB[(1, 4)] == 30 and min(CB[(1, 4)])[1] == 2 and [x for x, _ in CB[(1, 4)]] == [40, 30, 72]
DD = [5, 1, 4, 2, 3]; PD = [None] + DD; DA, CA = mc(PD)      # 응용 — 교과서식 d[0..n], A_i = d[i−1] × d[i]  (P[x] = d[x − 1])
assert DA[(1, 4)] == 29 and min(CA[(1, 4)])[1] == 1
for D, C in ((D4, C4), (DB, CB), (DA, CA)):                  # 모든 칸에서 minimum 이 하나뿐 (답이 헷갈리지 않게)
    for c in C.values(): v = sorted(x for x, _ in c); assert len(v) == 1 or v[0] < v[1]

def cand_rows(D, C, P, n, Dn='DP', i='i'):
    """칸마다 후보 행 (i 별 합) + 후보가 여럿이면 그 칸의 최솟값 행"""
    rows = []
    for a, b in cells(n):
        for x, k in C[(a, b)]:
            rows.append([f'{Dn}[{a}][{b}]', f'{i} = {k}', Bk(str(x))])
        if len(C[(a, b)]) > 1: rows.append([f'<b>{Dn}[{a}][{b}]</b>', '<b>min</b>', Bk(str(D[(a, b)]))])
    return rows
def cand_exp(D, C, P, n, Dn='DP', i='i', Pn='P', fmt=None):
    out = []
    for a, b in cells(n):
        parts = []
        for x, k in C[(a, b)]:
            parts.append(f'{i} = {k}: {Dn}[{a}][{k}] + {Dn}[{k + 1}][{b}] + {fmt(a, k, b)} = {D[(a, k)]} + {D[(k + 1, b)]} + {P[a]}×{P[k + 1]}×{P[b + 1]} = {x}')
        out.append(f'<b>{Dn}[{a}][{b}]</b> — ' + ' / '.join(parts) + (f' → <b>{D[(a, b)]}</b>' if len(parts) > 1 else ''))
    return '<br>'.join(out)
fmtP = lambda a, k, b: f'P[{a}]P[{k + 1}]P[{b + 1}]'
def sizes(P, x='M', idx=None):
    n = len(P) - 2
    return ctab(['행렬'] + [M(j, x) for j in range(1, n + 1)], [['크기'] + [f'{P[j]} × {P[j + 1]}' for j in range(1, n + 1)]])
def final_tab(D, n, Dn='DP'):
    """완성된 DP 테이블 (해설용 표) — a > b 칸은 ×"""
    return ctab([f'a \\ b'] + [str(b) for b in range(1, n + 1)], [[str(a)] + [('×' if a > b else str(D[(a, b)])) for b in range(1, n + 1)] for a in range(1, n + 1)])

def _groups(body):
    """괄호 안 항마다 한 덩어리 — '(' 는 첫 항에, ')' 는 마지막 항에 붙여 괄호만 한 줄에 남지 않게"""
    t = body.split(' + ')
    t = ['( ' + t[0]] + t[1:]; t[-1] += ' )'
    return ' + '.join(f'<span style="white-space:nowrap">{x}</span>' for x in t)
def rec(lhs, lo, body, base=''):
    """점화식 상자 — min 아래에 범위 (판서처럼). <pre> 는 좁은 칸에서 줄이 꺾여 min 과 범위가 어긋나므로 HTML 로"""
    mn = f'<span style="display:inline-flex;flex-direction:column;align-items:center;line-height:1.15;margin:0 .3em"><span>min</span><span style="font-size:.78em">{lo}</span></span>'
    return (f'<div style="border:1px solid #999;padding:8px 10px;margin:6px 0;font-family:\'Nanum Gothic Coding\',monospace;font-size:.92em;line-height:1.7">'
            f'<span style="white-space:nowrap">{lhs} =</span>{mn}' + _groups(body) + (f'<br>{base}' if base else '') + '</div>')   # 항 단위로만 줄이 꺾임
REC_Q = rec('DP[a][b]', 'i = (가) … (나)', 'DP[a][(다)] + DP[(라)][b] + P[(마)] P[(바)] P[(사)]', 'DP[i][i] = (아)')

# ════════════════ mat-1a 기본 1회 — 수업 값 · 수업 기호 ════════════════
A1 = [
dict(type='table', lv='하', unit='행렬 곱셈', pts=10,
 q=f'<p>행렬 곱셈의 결과 크기와 비용 (곱셈 횟수 p × q × r) 을 쓰시오.</p>', head=['곱', '결과 크기', '비용'],
 rows=[[f'(2 × 3) × (3 × 2)', Bk('2 × 2', '2x2', '2*2'), Bk('12')], [f'(3 × 2) × (2 × 5)', Bk('3 × 5', '3x5', '3*5'), Bk('30')]],
 exp='p × q 와 q × r 의 곱 → 크기 p × r, 비용 p × q × r. 2 × 3 × 2 = 12, 3 × 2 × 5 = 30. (앞 행렬의 열 수 = 뒤 행렬의 행 수 일 때만 곱할 수 있다.)', src=src('mul')),
dict(type='table', lv='하', unit='곱하는 순서', pts=10,
 q=f'<p>{M(1)} (2 × 3), {M(2)} (3 × 2), {M(3)} (2 × 5) 를 곱한다. 순서별 비용을 쓰시오.</p>', head=['순서', '첫 곱셈', '두 번째 곱셈', '합'],
 rows=[[f'({M(1)} × {M(2)}) × {M(3)}', Bk('12'), Bk('20'), Bk('32')], [f'{M(1)} × ({M(2)} × {M(3)})', Bk('30'), Bk('30'), Bk('60')]],
 exp=f'({M(1)}{M(2)}) = 2 × 3 × 2 = 12 → 2 × 2, 그 뒤 × {M(3)} = 2 × 2 × 5 = 20 → 32. {M(2)}{M(3)} = 3 × 2 × 5 = 30 → 3 × 5, 그 뒤 {M(1)} × = 2 × 3 × 5 = 30 → 60. 결과는 같아도 순서에 따라 비용이 다르다.', src=src('three')),
dict(type='table', lv='중', unit='점화식', pts=20,
 q=f'<p>{M("a")} × ⋯ × {M("b")} 를 계산하는 최소 비용을 DP[a][b], {M("i")} 의 크기를 P[i] × P[i + 1] 이라 할 때 점화식의 빈칸을 채우시오.</p>' + REC_Q,
 head=['빈칸', '답'], rows=[['(가)', Bk('a')], ['(나)', Bk('b − 1', 'b-1', 'b - 1')], ['(다)', Bk('i')], ['(라)', Bk('i + 1', 'i+1')],
                          ['(마)', Bk('a')], ['(바)', Bk('i + 1', 'i+1')], ['(사)', Bk('b + 1', 'b+1')], ['(아)', Bk('0')]],
 exp=f'마지막 곱셈에서 분할(split): M′ = {M("a")} ~ {M("i")} (크기 P[a] × P[i + 1]), M″ = {M("i+1")} ~ {M("b")} (크기 P[i + 1] × P[b + 1]). 두 부분의 최소 비용 + 마지막 곱셈 P[a] P[i + 1] P[b + 1]. M′, M″ 모두 행렬이 1개 이상이어야 하므로 i = a … b − 1. 행렬 1개는 곱셈이 없으므로 DP[i][i] = 0. <b>마지막 인수는 P[b] 가 아니라 P[b + 1]</b> ({M("b")} 의 열 수).',
 src=src('rec')),
dict(type='table', lv='중', unit='행렬 3개 표', pts=20,
 q=f'<p>P = [None, 2, 3, 2, 5] (행렬 3개). 점화식으로 DP 테이블을 채우시오.</p>', head=['칸', 'i', '값'], rows=cand_rows(D3, C3, P3, 3),
 exp=cand_exp(D3, C3, P3, 3, fmt=fmtP) + '<br>답 DP[1][3] = 32 (i = 2 → (M₁ × M₂) × M₃, 2번 문제의 순서와 같다).' + final_tab(D3, 3), src=src('tab')),
dict(type='table', lv='중', unit='행렬 4개 표', pts=30,
 q=f'<p>P = [None, 2, 5, 3, 5, 10] 이다.</p>' + sizes(P4) + '<p>DP 테이블을 대각선 순서 (짧은 구간부터) 로 채운다. 각 칸의 후보 값 (i 별 합) 과 최솟값을 쓰시오.</p>',
 head=['칸', 'i', '값'], rows=cand_rows(D4, C4, P4, 4), exp=cand_exp(D4, C4, P4, 4, fmt=fmtP) + final_tab(D4, 4), src=src('tab')),
]
o = OX('DP 테이블', 10, '행렬 곱셈 순서 DP (DP[a][b] = Mₐ × ⋯ × M_b 를 계산하는 최소 비용, Mᵢ 의 크기 = P[i] × P[i + 1]) 에 대한 설명이다.', [
 ('DP[i][i] = 0 이다.', True, '행렬 1개 → 곱셈 없음 (바닥 조건).'),
 ('a > b 인 칸 DP[a][b] 도 점화식으로 채워야 한다.', False, '존재하지 않는 구간. 점화식은 a ≤ i, i + 1 ≤ b 인 칸만 쓴다.'),
 ('DP[a][b] 를 구하려면 같은 행의 왼쪽 칸과 같은 열의 아래 칸 (ㄱ 모양) 의 값이 필요하다.', True, 'DP[a][a] ~ DP[a][b − 1] 과 DP[a + 1][b] ~ DP[b][b].'),
 ('DP 테이블은 1행을 왼쪽부터 끝까지 채운 뒤 2행으로 내려간다.', False, 'DP[1][3] 에 DP[2][3] (2행) 이 필요하다. 대각선 (짧은 구간) 순서로 채운다.'),
 ('곱하는 순서를 바꾸면 결과 행렬도 달라진다.', False, '결합법칙이 성립 — 결과는 같고 비용만 다르다. (교환법칙은 성립하지 않으므로 행렬의 위치는 바꿀 수 없다.)'),
 ('DP 로 풀면 수행시간은 O(n³) 이다.', True, '칸 약 n² 개 × 칸마다 i 후보 최대 n 개.'),
], src('tab', 'time')); o['lv'] = '하'; A1.append(o)
P_('mat-1a', 'D-2. 행렬 곱셈 순서 — 기본 1회', '<b>행렬 곱셈 순서 (DP) · 기본 1회</b> (8주차 1차시 · 11/16 대체 영상)<br>수업 값 · 수업 기호 그대로 — 점화식 빈칸 · 행렬 3개 표 · 행렬 4개 표', A1)

# ════════════════ mat-1b 기본 2회 — 새 값 + 기호 바꿈 ════════════════
REC_B = rec('C[s][e]', 'k = (가) … (나)', 'C[s][(다)] + C[(라)][e] + d[(마)] d[(바)] d[(사)]', 'C[j][j] = (아)')
fmtD = lambda a, k, b: f'd[{a}]d[{k + 1}]d[{b + 1}]'
B1 = [
dict(type='table', lv='중', unit='점화식 (기호 바꿈)', pts=20,
 q=f'<p>{M("s", "A")} × ⋯ × {M("e", "A")} 를 계산하는 최소 비용을 C[s][e], {M("j", "A")} 의 크기를 d[j] × d[j + 1] 이라 한다. 마지막 곱셈의 위치를 k 라 할 때 점화식의 빈칸을 채우시오.</p>' + REC_B,
 head=['빈칸', '답'], rows=[['(가)', Bk('s')], ['(나)', Bk('e − 1', 'e-1', 'e - 1')], ['(다)', Bk('k')], ['(라)', Bk('k + 1', 'k+1')],
                          ['(마)', Bk('s')], ['(바)', Bk('k + 1', 'k+1')], ['(사)', Bk('e + 1', 'e+1')], ['(아)', Bk('0')]],
 exp='수업의 DP[a][b], i, P 를 C[s][e], k, d 로 바꾼 것뿐이다. 왼쪽 부분 A_s ~ A_k (d[s] × d[k + 1]), 오른쪽 A_(k+1) ~ A_e (d[k + 1] × d[e + 1]) → 마지막 곱셈 d[s] d[k + 1] d[e + 1].', src=src('rec')),
dict(type='table', lv='중', unit='ㄱ 모양', pts=15,
 q='<p>행렬 5개 (A₁ ~ A₅) 에서 C[2][5] 를 구한다. k 마다 더하는 두 칸과 마지막 곱셈을 쓰시오. (위 문제의 기호)</p>', head=['k', '왼쪽 칸', '오른쪽 칸', '마지막 곱셈'],
 rows=[[str(k), Bk(f'C[2][{k}]'), Bk(f'C[{k + 1}][5]'), Bk(f'd[2]d[{k + 1}]d[6]', f'd[2] d[{k + 1}] d[6]', f'd[2]×d[{k + 1}]×d[6]')] for k in (2, 3, 4)],
 exp='k = 2, 3, 4 (s … e − 1). 왼쪽 칸 C[2][2], C[2][3], C[2][4] = 같은 행의 왼쪽, 오른쪽 칸 C[3][5], C[4][5], C[5][5] = 같은 열의 아래 → ㄱ 모양.', src=src('tab')),
dict(type='table', lv='중', unit='채우는 순서', pts=10,
 q='<p>행렬 4개의 테이블 C 를 채운다. 각 단계에서 채우는 칸을 모두 쓰시오.</p>', head=['단계', '칸'],
 rows=[['1', Bk('C[1][2], C[2][3], C[3][4]', 'C[1][2],C[2][3],C[3][4]')], ['2', Bk('C[1][3], C[2][4]', 'C[1][3],C[2][4]')], ['3', Bk('C[1][4]')]],
 exp='대각선 순서 — e − s = 1 → 2 → 3 (짧은 구간부터). 각 칸에 필요한 ㄱ 모양의 칸은 모두 더 짧은 구간이라 이미 채워져 있다.', src=src('tab')),
dict(type='table', lv='중', unit='행렬 4개 표', pts=45,
 q=f'<p>d = [None, 4, 3, 1, 5, 2] 이다.</p>' + sizes(PB, 'A') + '<p>테이블 C 를 채우시오. 각 칸의 후보 값 (k 별 합) 과 최솟값을 쓰시오.</p>',
 head=['칸', 'k', '값'], rows=cand_rows(DB, CB, PB, 4, Dn='C', i='k'),
 exp=cand_exp(DB, CB, PB, 4, Dn='C', i='k', fmt=fmtD) + '<br>답 C[1][4] = 30 (k = 2 → (A₁ × A₂) × (A₃ × A₄)). 수업 예제와 달리 가운데에서 분할(split)된다.' + final_tab(DB, 4, 'C'), src=src('tab')),
]
o = OX('개념', 10, '위 기호 (C, k, d) 로 쓴 행렬 곱셈 순서 DP 에 대한 설명이다.', [
 ('k 는 s 부터 e 까지 바꿔 가며 비교한다.', False, 'k = s … e − 1. k = e 이면 오른쪽 부분 C[e + 1][e] 가 존재하지 않는다.'),
 ('A₁ ~ A₄ 의 답은 C[1][4] 칸에 있다.', True, '테이블의 오른쪽 위 칸.'),
 ('C[2][4] 를 구할 때 C[1][4] 가 필요하다.', False, 'C[1][4] 는 더 긴 구간 — C[2][4] 를 쓰는 쪽이다.'),
 ('행렬이 n 개이면 d 에는 None 을 빼고 n + 1 개의 값이 있다.', True, '이웃한 행렬이 크기 하나를 공유한다.'),
 ('모든 순서를 다 계산하는 방법보다 DP 가 빠르다.', True, '모든 순서 O(4ⁿ), DP O(n³).'),
], src('rec', 'all')); o['lv'] = '하'; B1.append(o)
P_('mat-1b', 'D-2. 행렬 곱셈 순서 — 기본 2회', '<b>행렬 곱셈 순서 (DP) · 기본 2회</b> (8주차 1차시 · 11/16 대체 영상)<br>새 값 + <b>기호를 바꾼</b> 점화식 (C[s][e], k, d) · ㄱ 모양 · 채우는 순서 · 행렬 4개 표', B1)

# ════════════════ mat-2 응용 — 점화식 직접 설계 ════════════════
fmtA = lambda a, k, b: f'd[{a - 1}]d[{k}]d[{b}]'
def cand_rows_d(D, C, n):
    rows = []
    for a, b in cells(n):
        for x, k in C[(a, b)]: rows.append([f'M[{a}][{b}]', f'k = {k}', Bk(str(x))])
        if len(C[(a, b)]) > 1: rows.append([f'<b>M[{a}][{b}]</b>', '<b>min</b>', Bk(str(D[(a, b)]))])
    return rows
def cand_exp_d(D, C, P, n):
    out = []
    for a, b in cells(n):
        parts = [f'k = {k}: M[{a}][{k}] + M[{k + 1}][{b}] + {fmtA(a, k, b)} = {D[(a, k)]} + {D[(k + 1, b)]} + {P[a]}×{P[k + 1]}×{P[b + 1]} = {x}' for x, k in C[(a, b)]]
        out.append(f'<b>M[{a}][{b}]</b> — ' + ' / '.join(parts) + (f' → <b>{D[(a, b)]}</b>' if len(parts) > 1 else ''))
    return '<br>'.join(out)
A2 = [
dict(type='essay', lv='상', unit='점화식 설계', pts=25,
 q='<p>행렬 A₁, A₂, …, Aₙ 의 크기가 리스트 d = [d₀, d₁, …, dₙ] 으로 주어지고, Aᵢ 의 크기는 <b>d[i − 1] × d[i]</b> 이다. Aᵢ × ⋯ × Aⱼ 를 계산하는 최소 비용을 M[i][j] 라 할 때 다음을 쓰시오.</p><p>(1) 마지막 곱셈을 Aₖ 와 Aₖ₊₁ 사이에서 한다고 할 때 두 부분과 각 크기<br>(2) M[i][j] 의 점화식 (k 의 범위 포함)<br>(3) 바닥 조건과 답이 들어 있는 칸</p>',
 model='(1) 왼쪽 Aᵢ ~ Aₖ = d[i − 1] × d[k], 오른쪽 Aₖ₊₁ ~ Aⱼ = d[k] × d[j]. 마지막 곱셈 비용 d[i − 1] d[k] d[j].<br>(2) M[i][j] = min<sub>i ≤ k &lt; j</sub> ( M[i][k] + M[k + 1][j] + d[i − 1] d[k] d[j] )<br>(3) M[i][i] = 0, 답 M[1][n].<br>수업 식 DP[a][b] = min (DP[a][i] + DP[i + 1][b] + P[a]P[i + 1]P[b + 1]) 에서 P[x] = d[x − 1] 로 바꾼 것과 같다.',
 rubric=[['두 부분의 크기 (d[i − 1] × d[k], d[k] × d[j])', 6], ['k 의 범위 i ≤ k < j', 4], ['세 항 (M[i][k] + M[k + 1][j] + d[i − 1]d[k]d[j])', 10], ['바닥 조건 M[i][i] = 0 과 답 M[1][n]', 5]], src=src('rec')),
dict(type='table', lv='상', unit='행렬 4개 표', pts=35,
 q='<p>위 표기로 d = [5, 1, 4, 2, 3] 이다 (A₁ 5 × 1, A₂ 1 × 4, A₃ 4 × 2, A₄ 2 × 3). 테이블 M 을 채우시오.</p>', head=['칸', 'k', '값'], rows=cand_rows_d(DA, CA, 4),
 exp=cand_exp_d(DA, CA, PD, 4) + '<br>답 M[1][4] = 29 (k = 1 → A₁ × (A₂ ~ A₄)).' + final_tab(DA, 4, 'M'), src=src('tab')),
dict(type='table', lv='중', unit='틀린 점화식', pts=20,
 q='<p>DP[a][b] = Mₐ × ⋯ × M_b 를 계산하는 최소 비용, Mᵢ 의 크기 = P[i] × P[i + 1] 일 때, 학생이 다음 점화식을 썼다. 틀린 곳 3개를 찾아 고치시오.</p>' + rec('DP[a][b]', 'i = a … b', 'DP[a][i] + DP[i+1][b] + P[a] P[i] P[b]'),
 head=['틀린 곳', '고친 것'], rows=[['i 의 끝', Bk('b − 1', 'b-1', 'i = a … b − 1')], ['가운데 P', Bk('P[i + 1]', 'P[i+1]')], ['마지막 P', Bk('P[b + 1]', 'P[b+1]')]],
 exp='i = b 이면 DP[b + 1][b] (a > b, 존재 X) 를 쓰게 된다. M′ = Mₐ ~ Mᵢ 의 열 수 = Mᵢ 의 열 = P[i + 1], M″ = Mᵢ₊₁ ~ M_b 의 열 수 = M_b 의 열 = P[b + 1].', src=src('rec')),
dict(type='essay', lv='중', unit='채우는 순서', pts=10,
 q='<p>DP 테이블을 1행 왼쪽부터 끝까지 채운 뒤 2행으로 내려가는 순서로 채우면 안 되는 이유를 DP[1][3] 을 예로 들어 쓰시오.</p>',
 model='DP[1][3] = min(DP[1][1] + DP[2][3] + …, DP[1][2] + DP[3][3] + …) 에는 2행의 DP[2][3] 이 필요한데, 1행을 채우는 동안에는 아직 비어 있다. → 짧은 구간 (대각선) 부터 채워야 ㄱ 모양의 칸이 모두 준비된다.',
 rubric=[['DP[1][3] 에 DP[2][3] (아래 행) 이 필요함', 6], ['대각선 (짧은 구간) 순서로 채워야 함', 4]], src=src('tab')),
dict(type='table', lv='중', unit='계산량', pts=10,
 q='<p>행렬 n 개의 DP 테이블에서 채워야 하는 칸 (a &lt; b) 의 수와, 모든 칸의 후보 (i) 계산 횟수를 쓰시오.</p>', head=['n', '칸 수', '후보 계산 횟수'],
 rows=[['4', Bk('6'), Bk('10')], ['5', Bk('10'), Bk('20')]],
 exp='칸 (a, b) 의 후보 수 = b − a. n = 4: 칸 3 + 2 + 1 = 6, 후보 1 × 3 + 2 × 2 + 3 × 1 = 10. n = 5: 칸 10, 후보 1 × 4 + 2 × 3 + 3 × 2 + 4 × 1 = 20. 칸 약 n² / 2 개 × 후보 최대 n 개 → O(n³).', src=src('time')),
]
assert sum((b - a) for a, b in cells(4)) == 10 and len(cells(5)) == 10 and sum((b - a) for a, b in cells(5)) == 20
P_('mat-2', 'D-2. 행렬 곱셈 순서 — 응용', '<b>행렬 곱셈 순서 (DP) · 응용</b> (8주차 1차시 · 11/16 대체 영상)<br>인덱스가 다른 크기 표기로 <b>점화식 직접 설계</b> · 새 값 4개 표 · 틀린 점화식 · 채우는 순서 · 계산량', A2)
