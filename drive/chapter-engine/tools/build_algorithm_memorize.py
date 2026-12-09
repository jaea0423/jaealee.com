# 암기노트 — 알고리즘 기말 (범위를 계속 추가, 범위마다 새 쪽)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapgen import *
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'algorithm/memorize/final.html')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# 검증 (개념노트와 같은 값)
S = [1, 3, 0, 5, 3, 5, 6, 8, 8, 2, 12]; F = [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
L = [0]; k = 0
for i in range(1, len(S)):
    if F[k] <= S[i]: L.append(i); k = i
assert L == [0, 3, 7, 10]
FREQ = dict(a=43, b=13, c=12, d=16, e=9, f=7); CODE = dict(a='0', b='101', c='100', d='111', e='1101', f='1100')
assert sum(FREQ[x] * len(CODE[x]) for x in FREQ) == 230
assert 100 * 3 + 50 + 10 + 8 == 368

X, Y, T = v('X'), v('Y'), v('T')
a = lambda i: sb('a', i); b = lambda i: sb('b', i)
def f_(x): return f'{v("f")}({v(x)})'
def d_(t, x): return f'{v("d")}<sub>{t}</sub>({v(x)})'
n = v('n'); nlogn = f'O({n} log {n})'

fx, fy = f_('x'), f_('y')
def K(t): return f'<em class="key">{t}</em>'
def pick(no, q, rows, code=''):
    """rows = [(이름, 답, 작은 보충)] — 답의 핵심만 K() 로 빨갛게"""
    body = ''.join(f'<div class="l">{l}</div><div class="a">{a_}{f"<small>{sm}</small>" if sm else ""}</div>' for l, a_, sm in rows)
    cd = f'<div class="cd">{code}</div>' if code else ''
    return f'<div class="unit pick"><div class="no">{no:02d}</div><div><div class="q">{q}</div>{cd}<div class="rows">{body}</div></div></div>'
PICKS = [
 pick(1, 'Huffman 코딩이 항상 최적 (optimal) 임을 증명', [
   ('보조 1', f'최소 빈도 {v("x")}, {v("y")} 가 {K("가장 깊은 형제")}인 최적 트리 존재', f'{v("x")} ↔ 가장 깊은 {v("a")} 교환: ({f_("x")} − {f_("a")})({d_("T","x")} − {d_("T","a")}) ≥ 0'),
   ('교환 결과', f'{T}′ 도 {K("최적")} (비용이 늘지 않으므로)', ''),
   ('보조 2', K(f'cost({v("B")}) − cost({v("B")}′) = {f_("u")} + {f_("v")}'), f'형제 {v("u")}, {v("v")} → 부모 {v("w")}'),
   ('부모 깊이', K(f'{d_("B′","w")} = {d_("B","u")} − 1'), ''),
   ('귀납', f'{n} = 2 {K("자명")} → {n} &lt; {v("k")} {K("가정")} → {n} = {v("k")} 증명', ''),
   ('n = k', f'cost({T}′) = cost({T}) − {fx} − {fy}', f'{T}′ = {T} 의 {v("x")}, {v("y")} 를 합친 트리'),
   ('모순', K(f'cost({T}″ − {{x, y}}) &lt; cost({T}′)'), f'{T}′ 은 귀납 가정으로 최적인데 더 작은 트리가 있음'),
 ]),
 pick(2, '허프만 트리 · 코드 · 전체 비트 수 (cost)', [
   ('합치기', f'{K("빈도가 가장 작은 두 개")}를 합침, 새 빈도 = {K("합")}', ''),
   ('코드', f'왼쪽 {K("0")}, 오른쪽 {K("1")}, 루트 → 리프 경로', ''),
   ('비트 수', K('Σ 빈도 × 깊이'), '고정 길이 = 문자 수를 표현하는 비트 × 총 빈도'),
   ('예시', f'a43 b13 c12 {K("d16")} e9 f7 → f {K("1100")} · e 1101 · c 100 · b 101 · d 111 · a 0 → {K("230")} (고정 300)', '합치는 순서 16 → 25 → 32 → 57 → 100'),
 ]),
 pick(3, '허프만 의사코드 (pseudocode) 빈칸 · 수행시간 (running time)', [
   ('힙 연산', K(f'O(log {n})'), 'extract_min, insert (min heap 높이)'),
   ('전체', K(nlogn), f'{n} 번 반복'),
 ], code=f"""while {K('len(T) &gt; 1')}:
    x = {K('extract_min')}(T);  y = extract_min(T)
    z = Node(left = x, right = y)
    {K('f(z) = f(x) + f(y)')};  {K('insert')}(T, z)"""),
 pick(4, '강의실 배정 — 결과 구하기', [
   ('정렬 (sort)', K('끝나는 시간 F 오름차순'), ''),
   ('선택', f'{K("F[k] ≤ S[i]")} 이면 선택, k = i', ''),
   ('예시', K('L = [0, 3, 7, 10]'), '4개'),
 ]),
 pick(5, '강의실 배정 — 최적성 증명 (귀류법, proof by contradiction)', [
   ('가정', f'그리디 해는 {K("최적이 아니다")} → {a(1)} ~ {a(5)}', ''),
   ('바꿔치기', f'{K(f"{a(1)} → 0")}, {K(f"{sb("A",1)} ⊂ {sb("G",1)}")} → {a(2)}→3 … {a(4)}→10', '0번이 가장 먼저 끝남'),
   ('모순', f'{a(5)} 를 {K("for 문이 놓칠 리 없음")}', ''),
 ]),
 pick(6, '강의실 배정 — 빈칸 · 수행시간', [
   ('전체', K(nlogn), f'정렬 {nlogn} + for 문 O({n})'),
 ], code=f"""L = {K('[0]')}, k = {K('0')}
for i in range({K('1')}, n):
    if {K('F[k] &lt;= S[i]')}:
        L.append(i), {K('k = i')}"""),
 pick(7, '짧은 일부터 — 최적성 증명', [
   ('멈춤', K(f'{X} + {a(4)} &gt; {T}'), ''),
   ('가정', K(f'{Y} + {b(4)} ≤ {T}'), f'4개 {b(1)} ~ {b(4)} 가능'),
   ('가장 짧음', K(f'{X} ≤ {Y}, {a(4)} ≤ {b(4)}'), ''),
   ('모순', f'{X} + {a(4)} ≤ {T}', ''),
 ]),
 pick(8, '큰 동전부터 — 항상 최적?', [
   ('조건', f'단위가 {K("약수 관계")}일 때만', ''),
   ('반례', f'{K("1, 5, 7원")} · 10원 → {K("4개 vs 2개")}', '7 + 1 + 1 + 1 / 5 + 5'),
 ]),
 pick(9, 'prefix-free code', [
   ('정의', f'어떤 코드도 다른 코드의 {K("앞부분이 아님")}', ''),
   ('이진 트리', f'문자는 {K("리프에만")} → 자동 만족', ''),
   ('반례', '0, 00 → 00 = aa? c?', ''),
 ]),
]
GREEDY = PICKS


# ── 백트래킹 (11-1 ~ 13-1) ──
BT = [
 pick(1, '0/1 Knapsack — 한계함수 (bounding function): 가지를 볼까?', [
   ('MP', f'지금까지 찾은 답 중 {K("최대 가치")}', ''),
   ('왼쪽 X[i] = 1', K('p(v) + P[i] + frac(i+1, K − s(v) − S[i])'), '남은 용량 K − s(v) − S[i]'),
   ('오른쪽 X[i] = 0', K('p(v) + frac(i+1, K − s(v))'), 'P[i] 를 더하지 않음'),
   ('안 감', f'상한 {K("≤ MP")}', '같아도 거름'),
   ('거르기 3', f'(1) {K("넘침")} (2) 안 넣는 가지 (3) {K("fractional 상한 (upper bound) ≤ MP")} (가장 중요)', ''),
 ]),
 pick(2, '0/1 Knapsack 예시 추적 — P = [15, 16, 6], S = [3, 4, 2], K = 5', [
   ('[ ] → 1', f'15 + frac(1, 2) = 15 + {K("8")} = {K("23")}', '아이템 1 을 2/4 만큼'),
   ('[1] → 1', f'{K("4 > 남은 2")} → 넘침', ''),
   ('[1] → 0', f'15 + 6 = {K("21")} → [1, 0]', 's(v) 는 3 그대로'),
   ('[1,0] → 1', f'답, {K("MP = 21")}', ''),
   ('[1,0] → 0', f'15 + 0 = {K("15")} ≤ 21', ''),
   ('[ ] → 0', f'16 + 3 = {K("19")} ≤ 21', '19 는 상한 (답 아님)'),
   ('결과', K('[1, 0, 1], 21'), ''),
 ]),
 pick(3, 'knapsack 코드 빈칸', [
   ('끝', f'{K("i >= n or size == 0")} → update_best', ''),
   ('주의', f'안 넣는 가지는 {K("if S[i] <= size 밖")}', '안쪽이면 답 21 → 6'),
 ], code=f"""if {K('S[i] &lt;= size')}:
    B = frac_knapsack({K('i + 1')}, {K('size - S[i]')})
    if {K('profit + P[i] + B')} &gt; MP:
        X[i] = 1; knapsack(i+1, size-S[i], profit+P[i]); X[i] = 0
B = frac_knapsack(i + 1, {K('size')})
if {K('profit + B')} &gt; MP:
    X[i] = 0; knapsack(i+1, size, profit)"""),
 pick(4, 'fractional vs 0/1 Knapsack', [
   ('관계', f'{K("fractional 최적 ≥ 0/1 최적")} → 상한으로 씀', ''),
   ('fractional', f'{K("가성비 P/S")} 순 그리디 → K = 16 예: {K("115")}', '2 + 5 + 9 (3번을 9/10)'),
   ('0/1', f'가성비 순 80 은 최적 아님 → {K("90")} (2 + 10), {K("백트래킹")}', ''),
 ]),
 pick(5, 'N-Queens — is_safe · 답', [
   ('X[k]', f'k 행 퀸의 {K("열")}', ''),
   ('충돌', f'같은 열 {K("X[i] == c")}, 대각선 (diagonal) {K("|X[i] − c| == |i − k|")}', '대각선: 밑변 = 높이'),
   ('4-Queens', f'{K("[1, 3, 0, 2]")} (첫 해), [2, 0, 3, 1]', ''),
 ]),
 pick(6, 'Subset Sum — 재귀 (recursion) · 점화식 (recurrence) · O(nS)', [
   ('끝', f'S == 0 → {K("True")}, S &lt; 0 or 원소 없음 → {K("False")}', ''),
   ('재귀', f'{K("넣음 (S − z)")} or 안 넣음 (S) — 경우 2<sup>n</sup>', ''),
   ('DP', K('DP[i][S] = DP[i−1][S−A[i]] or DP[i−1][S]'), ''),
   ('시간', f'{K("O(nS)")} — 입력의 {K("값")} S 가 들어가 바람직하지 않음', ''),
 ]),
 pick(7, 'Subset Sum — 답 구하기 · 가지치기', [
   ('sol', f'성공하면 {K("return [z] + result")}, 실패면 안 넣고', '불가능 None'),
   ('sol2', f'X[k] = 1 → k+1, X[k] = 0 → k+1, {K("k == n")} 에서 합 확인', '답 모두 출력'),
   ('가지치기', f'오름차순 + {K("current_sum + A[k] ≤ S")}', '호출 255 → 93'),
 ]),
 pick(8, '미로 find_way', [
   ('순서', f'{K("↓ 먼저")}, 안 되면 →', ''),
   ('구조', f'if 도착 · if safe · else 가 {K("같은 높이")}', '11-1 판서 정정'),
   ('4 × 4', f'(0,0) (1,0) {K("(1,1)")} (2,1) (3,1) (3,2) (3,3)', '0111 / 0010 / 1011 / 0000'),
 ]),
 pick(9, '일반형 · 한계함수 · 상태 공간 트리 (SST)', [
   ('일반형', f'for 후보 c: if {K("B(X[0], …, X[k−1], c)")} → X[k] = c, Backtrack(k+1)', ''),
   ('B', f'{K("한계함수")} — 조건 충돌 검사, 문제마다 다름', '잘 설계하면 효율 ↑'),
   ('SST', f'{K("State-Space Tree")} — 노드 = 상태', ''),
 ]),
]


# ── 행렬 곱셈 순서 (8-1 · 11/16 영상) — 기말 1문제: 점화식 + 행렬 4개 표 ──
def mc(P):
    n = len(P) - 2; D = {(a_, a_): 0 for a_ in range(1, n + 1)}; C = {}
    for d in range(1, n):
        for a_ in range(1, n - d + 1):
            b_ = a_ + d; C[(a_, b_)] = [D[(a_, i)] + D[(i + 1, b_)] + P[a_] * P[i + 1] * P[b_ + 1] for i in range(a_, b_)]; D[(a_, b_)] = min(C[(a_, b_)])
    return D, C
D4, C4 = mc([None, 2, 5, 3, 5, 10])
assert (D4[(1, 2)], D4[(2, 3)], D4[(3, 4)]) == (30, 75, 150) and C4[(1, 3)] == [125, 60] and C4[(2, 4)] == [300, 325] and C4[(1, 4)] == [400, 240, 160]
D3, C3 = mc([None, 2, 3, 2, 5]); assert C3[(1, 3)] == [60, 32]
def MIN(lo): return f'<span style="display:inline-flex;flex-direction:column;align-items:center;line-height:1.05;margin:0 .1em"><span>min</span><span style="font-size:.68em">{lo}</span></span>'
MATRIX = [
 pick(1, '행렬 곱셈 순서 — 점화식 (recurrence) 세우기', [
   ('DP[a][b]', f'M<sub>a</sub> × ⋯ × M<sub>b</sub> 의 {K("최소 cost")}', '단, a ≤ b'),
   ('분할 (split)', f'마지막 곱셈 = M′ × M″ → {K("M′ cost + M″ cost + 마지막 곱셈 cost")}', ''),
   ('점화식', K(f'DP[a][b] = {MIN("i = a, …, b−1")} ( DP[a][i] + DP[i+1][b] + P[a]P[i+1]P[b+1] )'), ''),
   ('바닥 조건', f'{K("DP[i][i] = 0")} (base case), a &gt; b 칸 = None', ''),
   ('답', K('DP[1][n]'), '오른쪽 위 칸'),
   ('입력', f'M<sub>i</sub> 의 크기 = {K("P[i] × P[i+1]")}', 'P[0] = None'),
 ]),
 pick(2, '행렬 4개 표 채우기 — P = [None, 2, 5, 3, 5, 10]', [
   ('순서', f'{K("대각선 (diagonal)")}: b − a = 1 → 2 → 3', 'ㄱ 모양 (같은 행 왼쪽 + 같은 열 아래) 이 먼저 차 있어야 함'),
   ('b − a = 1', f'DP[1][2] = {K("30")}, DP[2][3] = {K("75")}, DP[3][4] = {K("150")}', ''),
   ('DP[1][3]', f'min(125, 60) = {K("60")}', 'i = 1 : 0 + 75 + 2·5·5, i = 2 : 30 + 0 + 2·3·5'),
   ('DP[2][4]', f'min(300, 325) = {K("300")}', 'i = 2 : 0 + 150 + 5·3·10, i = 3 : 75 + 0 + 5·5·10'),
   ('DP[1][4]', f'min(400, 240, 160) = {K("160")}', 'i = 3 : 60 + 0 + 2·5·10'),
 ]),
 pick(3, '행렬 곱셈 비용 · 수행시간 · 함정', [
   ('곱셈 비용', f'(p × q) × (q × r) → {K("O(pqr)")}', '결과 크기 p × r'),
   ('예시', f'P = [None, 2, 3, 2, 5] → {K("32")} ((M₁ × M₂) × M₃) vs 60', '결과는 같고 cost 만 다름'),
   ('수행시간', f'모든 순서 O(4<sup>n</sup>) → DP {K("O(n³)")}', ''),
   ('함정', f'세 번째 인수 {K("P[b+1]")} (P[b] 아님), i 범위 {K("a ~ b − 1")}', ''),
 ]),
]

# ── 그래프 · MST (13-1 ~ 14-2) — 그래프가 주어졌을 때 Prim · Kruskal 적용 ──
sys.path.insert(0, os.path.join(ROOT, 'algorithm/exam/gen'))
from graph_common import GW, msts, prim_cut, kruskal
_c, _m = msts(GW); assert _c == 37 and len(_m) == 2
_PC = prim_cut(GW, 'a', tie=('b', 'c'))
_w = lambda e: GW[e] if e in GW else GW[(e[1], e[0])]
assert [f'{e[0]}{e[1]}' if e in GW else f'{e[1]}{e[0]}' for e in [r['e'] for r in _PC]] == ['ab', 'bc', 'ci', 'cf', 'fg', 'gh', 'cd', 'de']
_KS = kruskal(GW, [('g', 'h'), ('c', 'i'), ('f', 'g'), ('c', 'f'), ('a', 'b'), ('g', 'i'), ('h', 'i'), ('c', 'd'), ('b', 'c'), ('a', 'h'), ('d', 'e')])
assert [s_['e'] for s_ in _KS if not s_['add']] == [('g', 'i'), ('h', 'i'), ('a', 'h')]
GRAPH = [
 pick(1, '최소 신장 트리 (MST) 의 세 성질 (property)', [
   ('tree', f'{K("|E| = |V| − 1")}, edge 삭제 → 2 subtree, 새 edge 삽입 → {K("cycle")}', ''),
   ('cut', f'cut 의 {K("최소")} edge 를 포함하는 MST 가 존재 → {K("Prim")}', ''),
   ('cycle', f'cycle 의 {K("최대")} edge 는 MST 에 존재할 수 없음 → {K("Kruskal")}', ''),
   ('cut 정의', f'V 를 A, B 로 나눴을 때 {K("한쪽 끝은 A, 다른 끝은 B")} 인 edge 전부', ''),
 ]),
 pick(2, 'cut property 증명 (귀류법)', [
   ('가정', f'e 를 포함하는 MST {K("없음")} → e 없는 MST 를 T', ''),
   ('(1)', f'T 는 spanning tree → cut 의 edge {K("e′")} 포함', ''),
   ('(2)', K('cost(e) &lt; cost(e′)'), 'e 가 cut 의 최소'),
   ('(3)', K('T′ = (T − {e′}) ∪ {e}'), 'spanning tree'),
   ('모순', f'{K("cost(T′) &lt; cost(T)")} ↔ T 는 MST', ''),
 ]),
 pick(3, 'cycle property 증명 (귀류법)', [
   ('가정', f'cycle C 의 최대 edge e 를 {K("포함하는")} MST T', ''),
   ('(1)', f'T − e → {K("두 subtree A, B")}', 'tree property'),
   ('(2)', f'C 의 다른 edge {K("e′")} 이 A, B 를 이음', 'C 는 cycle'),
   ('(3)', f'{K("cost(e′) &lt; cost(e)")}, T′ = (T − {{e}}) ∪ {{e′}}', ''),
   ('모순', f'{K("cost(T′) &lt; cost(T)")} ↔ T 는 MST', ''),
 ]),
 pick(4, 'Prim — 예제 graph (a 에서 시작)', [
   ('매 step', f'F 와 V − F 사이 {K("cut 의 최소 edge")} 추가', ''),
   ('고르는 순서', K('a−b 4, b−c 8, c−i 2, c−f 4, f−g 2, g−h 1, c−d 7, d−e 9'), 'b−c 8 · a−h 8 동점 → 어느 쪽이든 MST'),
   ('cost', K('37'), 'MST 2개'),
 ]),
 pick(5, 'Prim 코드 빈칸 · 수행시간 (running time)', [
   ('cost[v]', f'v 와 F 를 잇는 edge 중 {K("최소 cost")} (처음 ∞)', 'E[v] = 그 edge 의 F 쪽 node'),
   ('전체', K('O((m + n) log n)'), 'delete_min n 번 · decrease_key m 번 × O(log n)'),
 ], code=f"""while Q is not empty:
    v = Q.{K('delete_min()')}; F[v] = {K('True')}
    if E[v] != None: T.append(({K('E[v], v')}))
    for each edge (v, w):
        if {K('F[w] == False')} and {K('cost(v, w) &lt; cost[w]')}:
            cost[w] = cost(v, w); Q.{K('decrease_key')}(w, cost[w]); {K('E[w] = v')}"""),
 pick(6, 'Kruskal — 예제 graph', [
   ('순서', f'edge 를 {K("오름차순 정렬 (sort)")} → 작은 것부터, {K("cycle 이면 skip")}', ''),
   ('skip', K('g−i 6, h−i 7, a−h 8'), '이미 같은 tree'),
   ('cost', K('37'), 'edge n − 1 = 8 개'),
 ]),
 pick(7, 'Kruskal 코드 빈칸 · 수행시간', [
   ('union-find', f'make-set, {K("find")} (속한 set), {K("union")} (합치기) — {K("자료구조")}', ''),
   ('전체', K('O(m log m)'), 'sort O(m log m) + find · union O(m log n)'),
 ], code=f"""for each v in V: {K('make-set(v)')}
sort E in {K('non-decreasing')} order of weights
for each e = (u, v) in E:
    if {K('find(u) != find(v)')}:
        T.append(e); {K('union(find(u), find(v))')}
        if {K('|T| == n - 1')}: break"""),
 pick(8, '정의 · 함정', [
   ('신장 트리', f'spanning tree: 모든 node 를 잇는 tree, {K("|E| = |V| − 1")}', ''),
   ('MST', f'최소 신장 트리 = cost 최소 spanning tree, {K("여러 개")} 가능 (동점)', 'weight 가 모두 다르면 하나'),
   ('tree', f'{K("연결 (connected) + 사이클 (cycle) 없음")}', '끊어지면 forest'),
   ('증명', f'둘 다 {K("귀류법")} (판서 "귀납법" 오류)', ''),
 ]),
]


build_memorize(OUT, title='알고리즘 기말 암기노트', subject='알고리즘 기말', h1='알고리즘 암기노트', h1_en='기말',
               ranges=[('행렬 곱셈 순서 Matrix chain', '8-1 · 11/16 영상', '2 ~ 9', MATRIX), ('그리디 Greedy', '9-2 ~ 10-2', '2 ~ 17', GREEDY),
                       ('백트래킹 Backtracking', '11-1 ~ 13-1', '2 ~ 27', BT), ('그래프 Graph · MST', '13-1 ~ 14-2', '2 ~ 24', GRAPH)], pdf='final.pdf')
print('ok', OUT)
