# 기말 모의고사 3회 — final-1 · final-2 · final-3 (기말 범위: 행렬 곱셈 순서 · 그리디 · 백트래킹 · 그래프 MST)
# 회마다 15문항 · 100점 · 75분 권장. 행렬 곱셈 순서 1문제 (교수님: 점화식 설계 + 행렬 4개 표), Huffman 증명 (꼭 나옴), Prim · Kruskal 적용 (과정 · 빈칸)
# 모든 값은 아래 계산으로 구하고 assert 로 확인. 수업 예시와 다른 새 값 · 바뀐 기호를 섞는다
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gx_core import huffman, codes, cost, name, assign, best_count, jobs, tree_svg, coin_greedy, coin_opt
from bt_common import Bk, pre, ctab, page, sst_svg, ss_sst, queens_sst, sol2_all, knap_bt, knap_opt, knap_rows, frac, F_, xs, sub, KN_CODE, KN_NOTE, SAFE_DEF, SOL2_CODE, OX, maze_sst, maze_html, count
from graph_common import *
W = '2026년 12월 9일 작성'
SRC = {
 'room': ['10-1', 's5', '4번 전략 알고리즘'], 'roomex': ['10-1', 's6', '예시에 적용'], 'roompf': ['10-1', 's7', '강의실 증명'], 'job': ['09-2', 's7', '일의 개수'], 'jobpf': ['09-2', 's9', '일의 개수 증명'],
 'hdraw': ['10-1', 's14', '트리 그리기'], 'cost': ['10-1', 's12', 'cost(T)'], 'lem1': ['10-2', 's7', '보조 명제 1'], 'lem2': ['10-2', 's9', '보조 명제 2'], 'step3': ['10-2', 's10', '귀납 3단계'],
 'nq': ['11-1', 's7', 'N-Queens'], 'safe': ['11-1', 's8', 'is_safe'], 'ss1': ['11-1', 's10', 'subsetsum1'], 'sstree': ['11-1', 's11', '재귀 탐색 트리'], 'sol2': ['12-1', 's6', 'subsetsum_sol2'],
 'prune': ['12-1', 's7', '가지치기'], 'gen': ['12-1', 's8', '일반형 · 한계함수'], 'fr': ['12-2', 's3', 'fractional 풀이'], 'bound': ['12-2', 's8', '한계함수 MP'], 'kcode': ['13-1', 's3', 'knapsack'],
 'cut': ['13-2', 's8', '컷 특성'], 'cutpf': ['13-2', 's9', '컷 특성 증명'], 'prim': ['13-2', 's10', 'Prim'], 'tie': ['13-2', 's11', '동점 선택'], 'cyc': ['13-2', 's12', '사이클 특성'],
 'pkey': ['14-1', 's4', 'cost[v] · E[v]'], 'pcode': ['14-1', 's5', 'Prim 코드'], 'ktr': ['14-2', 's4', 'Kruskal 예제 추적'], 'kuf': ['14-2', 's6', 'union-find 코드'],
 'coin': ['09-2', 's3', '거스름돈'], 'coinbad': ['09-2', 's5', '1원 · 5원 · 7원'], 'maze': ['11-1', 's2', '미로 탈출'], 'cyc2': ['13-2', 's12', '사이클 특성'],
 'mrec': ['08-1', 's4', '점화식 (11/16 영상)'], 'mtab': ['08-1', 's5', 'DP 테이블 채우기 (11/16 영상)'],
}
def src(*k): return [SRC[x] for x in k]
def P_(slug, title, scope, exam): page(slug, title, '', scope, exam, written=W)
def es(e): return f'{e[0]} − {e[1]}'
def EB(e):
    u, v = e; return Bk(f'{u} − {v}', f'{v} − {u}', f'{u}-{v}', f'{v}-{u}', f'{u} - {v}', f'{v} - {u}', f'{u}{v}', f'{v}{u}', f'({u}, {v})', f'({v}, {u})')
def OXB(b): return Bk('O', 'o') if b else Bk('X', 'x')
def NB(x): return Bk(str(x))
def LST(xs_, sep=', '):
    xs_ = [str(x) for x in xs_]; return Bk(sep.join(xs_), ','.join(xs_), ''.join(xs_), ' '.join(xs_), '[' + ', '.join(xs_) + ']', '[' + ','.join(xs_) + ']')
RULE = '묶을 때 <b>먼저 꺼낸 (더 작은) 노드를 왼쪽 (0)</b>, 나중에 꺼낸 노드를 오른쪽 (1) 에 둔다. 빈도가 같으면 <b>새로 만든 노드를 먼저</b> 꺼낸다.'

# ── 행렬 곱셈 순서 ──
def mc(P):
    n = len(P) - 2; D = {(a, a): 0 for a in range(1, n + 1)}; C = {}
    for d in range(1, n):
        for a in range(1, n - d + 1):
            b = a + d; C[(a, b)] = [(D[(a, i)] + D[(i + 1, b)] + P[a] * P[i + 1] * P[b + 1], i) for i in range(a, b)]; D[(a, b)] = min(C[(a, b)])[0]
    return D, C
def cells(n): return [(a, a + d) for d in range(1, n) for a in range(1, n - d + 1)]
def mat_rows(D, C, n, Dn='DP', i='i'):
    rows = []
    for a, b in cells(n):
        for x, k in C[(a, b)]: rows.append([f'{Dn}[{a}][{b}]', f'{i} = {k}', NB(x)])
        if len(C[(a, b)]) > 1: rows.append([f'<b>{Dn}[{a}][{b}]</b>', '<b>min</b>', NB(D[(a, b)])])
    return rows
def mat_exp(D, C, P, n, Dn='DP', i='i', fmt=lambda a, k, b: f'P[{a}]P[{k + 1}]P[{b + 1}]'):
    out = []
    for a, b in cells(n):
        parts = [f'{i} = {k}: {Dn}[{a}][{k}] + {Dn}[{k + 1}][{b}] + {fmt(a, k, b)} = {D[(a, k)]} + {D[(k + 1, b)]} + {P[a]}×{P[k + 1]}×{P[b + 1]} = {x}' for x, k in C[(a, b)]]
        out.append(f'<b>{Dn}[{a}][{b}]</b> — ' + ' / '.join(parts) + (f' → <b>{D[(a, b)]}</b>' if len(parts) > 1 else ''))
    return '<br>'.join(out)
def sizes(P, x='M'):
    n = len(P) - 2; return ctab(['행렬'] + [f'{x}<sub>{j}</sub>' for j in range(1, n + 1)], [['크기'] + [f'{P[j]} × {P[j + 1]}' for j in range(1, n + 1)]])
def all_ok(C): return all(len(c) == 1 or sorted(x for x, _ in c)[0] < sorted(x for x, _ in c)[1] for c in C.values())

# ── Prim · Kruskal 표 ──
def KEYB(k, r): return Bk('∞', 'inf') if k == 0 else NB(r['key'])
def prim_trace_rows(rows):
    return [[str(k + 1), Bk(r['v']), KEYB(k, r), Bk(', '.join(f'{w} = {c}' for w, c, _ in sorted(r['upd'])) or '없음', ', '.join(f'{w}={c}' for w, c, _ in sorted(r['upd'])) or '-')] for k, r in enumerate(rows)]
def prim_trace_exp(rows, Cn='cost', En='E'):
    return '<br>'.join(f"{r['v']} (key {'∞' if k == 0 else r['key']}) → " + (', '.join(f'{Cn}[{w}] = {c}, {En}[{w}] = {p}' for w, c, p in r['upd']) or '바뀜 없음') for k, r in enumerate(rows))
PRIM_HEAD = ['차례', '꺼낸 노드', 'key', '바뀐 노드 (= 새 cost)']

# ════════ 계산 · 확인 ════════
# final-1
RS = [1, 3, 0, 4, 6, 5, 8, 9, 11, 12]; RF = [3, 4, 5, 7, 8, 9, 10, 12, 13, 15]
RL, RTR = assign(RS, RF); assert RL == [0, 1, 3, 6, 8] and best_count(RS, RF) == 5 and RF == sorted(RF)
HF1 = dict(a=5, b=9, c=12, d=13, e=16, f=45); HT1, HM1 = huffman(HF1); HC1 = codes(HT1)
assert HC1 == dict(f='0', c='100', d='101', a='1100', b='1101', e='111') and cost(HF1, HC1) == 224 and [s for _, _, s in HM1] == [14, 25, 30, 55, 100]
Q6 = queens_sst(6)[1]; assert Q6 == [1, 3, 5, 0, 2, 4]
SA, SS = [3, 5, 6, 7, 2], 10; SOL2 = sol2_all(SA, SS); assert SOL2 == [[1, 1, 0, 0, 1], [1, 0, 0, 1, 0]]
KP, KS_, KK = [30, 28, 18, 6], [5, 7, 6, 3], 12; KMP, KX = knap_bt(KP, KS_, KK)[:2]; assert (KMP, KX) == (58, [1, 1, 0, 0]) and knap_opt(KP, KS_, KK) == 58
G1 = {('1', '2'): 5, ('1', '3'): 9, ('2', '3'): 3, ('2', '4'): 8, ('3', '5'): 4, ('4', '5'): 2, ('4', '6'): 10, ('5', '6'): 12, ('5', '7'): 7, ('6', '7'): 1, ('3', '4'): 6}
P1 = {'1': (36, 110), '2': (140, 30), '3': (140, 190), '4': (260, 30), '5': (260, 190), '6': (380, 30), '7': (380, 190)}
C1, M1 = msts(G1); assert C1 == 22 and len(M1) == 1
PR1 = prim_code(G1, '1'); assert ''.join(r['v'] for r in PR1) == '1235476' and not any(r['tie'] for r in PR1)
KR1 = kruskal(G1); assert [s['add'] for s in KR1] == [True] * 5 + [False, True]
MP1 = [None, 3, 5, 2, 4, 6]; MD1, MC1 = mc(MP1); assert MD1[(1, 4)] == 114 and min(MC1[(1, 4)])[1] == 2 and all_ok(MC1)
# final-2
JA, JT = [5, 2, 8, 3, 6, 1], 12; assert jobs(JA, JT) == [1, 2, 3, 5]
HF2 = dict(p=3, q=7, r=8, s=10, t=12, u=20); HT2, HM2 = huffman(HF2); HC2 = codes(HT2)
assert HC2 == dict(s='00', t='01', r='100', p='1010', q='1011', u='11') and cost(HF2, HC2) == 148
SA2, SS2 = [4, 6, 3, 5], 9; SST2 = ss_sst(SA2, SS2)
FP, FS, FK = [40, 30, 50, 10], [2, 5, 10, 5], 16; assert frac(FP, FS, 0, FK) == 115   # 가성비 20, 6, 5, 2 → 40 + 30 + 50 × 9/10
G2 = {('a', 'b'): 6, ('a', 'c'): 2, ('b', 'c'): 7, ('b', 'd'): 3, ('c', 'd'): 9, ('c', 'e'): 5, ('d', 'e'): 4, ('d', 'f'): 11, ('e', 'f'): 8, ('e', 'g'): 12, ('f', 'g'): 1, ('b', 'f'): 10}
P2 = {'a': (36, 110), 'b': (140, 30), 'c': (140, 190), 'd': (260, 85), 'e': (260, 190), 'f': (380, 30), 'g': (380, 190)}
C2, M2 = msts(G2); assert C2 == 23 and len(M2) == 1
PC2 = prim_cut(G2, 'g'); assert [s['e'] for s in PC2] == [('f', 'g'), ('e', 'f'), ('d', 'e'), ('b', 'd'), ('c', 'e'), ('a', 'c')] and not any(s['tie'] for s in PC2)
KR2 = kruskal(G2); assert [s['add'] for s in KR2] == [True] * 5 + [False, False, True]
DD2 = [2, 6, 3, 4, 5]; MP2 = [None] + DD2; MD2, MC2 = mc(MP2); assert MD2[(1, 4)] == 100 and min(MC2[(1, 4)])[1] == 3 and all_ok(MC2)
# final-3
HF3 = dict(a=4, b=6, c=6, d=9, e=15); HT3, HM3 = huffman(HF3); assert cost(HF3, codes(HT3)) == 90 and [s for _, _, s in HM3] == [10, 15, 25, 40]
G3 = {('A', 'B'): 2, ('A', 'C'): 4, ('B', 'C'): 4, ('B', 'D'): 3, ('C', 'D'): 5, ('C', 'E'): 1, ('D', 'E'): 5, ('D', 'F'): 2, ('E', 'F'): 6}
P3 = {'A': (36, 110), 'B': (150, 30), 'C': (150, 190), 'D': (280, 30), 'E': (280, 190), 'F': (390, 110)}
C3, M3 = msts(G3); ALL3 = set.intersection(*map(set, M3)); ANY3 = set.union(*map(set, M3))
assert C3 == 12 and len(M3) == 2 and ALL3 == {('A', 'B'), ('B', 'D'), ('C', 'E'), ('D', 'F')} and ANY3 - ALL3 == {('A', 'C'), ('B', 'C')}
MP3 = [None, 3, 2, 6, 4, 1]; MD3, MC3 = mc(MP3); assert MD3[(1, 4)] == 42 and min(MC3[(1, 4)])[1] == 1 and all_ok(MC3)
QX = [1, 3]   # 4-Queens 에서 0, 1 행까지 놓음 → 2 행의 각 열
def safe(X, c):
    k = len(X); return all(X[i] != c and abs(X[i] - c) != abs(i - k) for i in range(k))
QSAFE = [safe([1, 3], c) for c in range(4)]; assert QSAFE == [True, False, False, False]

# ── 15문항으로 늘리며 추가한 문항의 값 ──
assert (coin_greedy([1, 4, 6], 8), coin_opt([1, 4, 6], 8)) == ([(6, 1), (4, 0), (1, 2)], 2)
GM1 = ['0010', '0001', '0100', '1100']; TM1, PM1 = maze_sst(GM1); assert PM1 == [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2), (3, 2), (3, 3)]
RS2 = [2, 1, 4, 3, 6, 5, 8, 7]; RF2 = [4, 5, 6, 7, 9, 10, 11, 12]; RL2 = assign(RS2, RF2)[0]; assert RL2 == [0, 2, 4] and best_count(RS2, RF2) == 3
Q5 = queens_sst(5)[1]; assert Q5 == [0, 2, 4, 1, 3]
KP2, KS2, KK2 = [24, 20, 9, 6], [4, 5, 3, 3], 10; assert frac(KP2, KS2, 0, KK2) == 47 and knap_opt(KP2, KS2, KK2) == 44
CUT2 = cut_edges(G2, {'a', 'b', 'c'}); assert CUT2[0] == ('b', 'd') and G2[CUT2[0]] == 3
G4 = {('p', 'q'): 4, ('p', 'r'): 1, ('q', 'r'): 3, ('q', 's'): 6, ('r', 's'): 5, ('r', 't'): 8, ('s', 't'): 2, ('s', 'u'): 9, ('t', 'u'): 7}
P4 = {'p': (36, 110), 'q': (150, 30), 'r': (150, 190), 's': (270, 110), 't': (390, 190), 'u': (390, 30)}
C4, M4 = msts(G4); KR4 = kruskal(G4); assert C4 == 18 and len(M4) == 1 and [s_['add'] for s_ in KR4] == [True, True, True, False, True, False, True]
GM3 = ['0011', '0001', '1000', '1100']; TM3, PM3 = maze_sst(GM3); assert PM3 == [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3)]
XM3 = count(TM3, 'x')
assert len(jobs([7, 3, 5, 2, 6, 4], 13)) == 3
assert frac([12, 10, 8], [3, 5, 4], 0, 6) == 18 and knap_opt([12, 10, 8], [3, 5, 4], 6) == 12
def pth(p): return ' → '.join(f'({x}, {y})' for x, y in p)
HUF_Q = '''def build(H):
    while (가):
        p = (나)
        q = (나)
        r = Node(left = p, right = q)
        w(r) = (다)
        (라)
    return H'''

PRIM_CODE = '''for each node v:
    cost[v] = math.inf
    E[v] = None
    F[v] = False
T = []
Q = Heap(V, cost)
while Q is not empty:
    v = Q.delete_min()
    F[v] = True
    if E[v] != None:
        T.append((E[v], v))
    for each edge (v, w) incident to v:
        if F[w] == False and cost(v, w) < cost[w]:
            cost[w] = cost(v, w)
            Q.decrease_key(w, cost[w])
            E[w] = v
return T'''

# ════════════════ final-1 ════════════════
F1 = [
dict(type='short', lv='하', unit='강의실 배정', pts=6,
 q='<p>강의 10개의 시작 시간 S 와 끝 시간 F 이다 (F 오름차순). 빨리 끝나는 강의부터 배정하는 알고리즘의 결과 L (고른 강의 번호) 을 쓰시오.</p>' + ctab(['i'] + [str(i) for i in range(10)], [['S'] + list(map(str, RS)), ['F'] + list(map(str, RF))]),
 show=xs(RL), alt=['0, 1, 3, 6, 8', '0,1,3,6,8', '01368'],
 exp='시작 0번 (끝 3) → ' + ' → '.join(f'{i}번 (S {s} ≥ {fk})' for i, s, k, fk, ok in RTR if ok) + f' → L = {xs(RL)}, 5개 (최적과 같다).', src=src('room', 'roomex')),
dict(type='table', lv='중', unit='Huffman', pts=10,
 q=f'<p>문자의 빈도수가 다음과 같다. Huffman 코드를 만들고 cost(T) 를 구하시오. {RULE}</p>' + ctab(['문자'] + list(HF1), [['빈도'] + [str(v) for v in HF1.values()]]),
 head=['문자', '코드'], rows=[[ch, Bk(HC1[ch])] for ch in sorted(HF1)] + [['cost(T)', NB(cost(HF1, HC1))]],
 exp=' → '.join(f'{name(x)} + {name(y)} = {s}' for x, y, s in HM1) + f'. cost = 대표 빈도의 합 14 + 25 + 30 + 55 + 100 = 224.' + tree_svg(HT1), src=src('hdraw', 'cost')),
dict(type='essay', lv='상', unit='보조 명제 1', pts=10,
 q='<p>Huffman 증명의 보조 명제 1 "빈도수가 가장 작은 두 문자 x, y 를 가장 깊은 곳에 형제로 갖는 최적 decode tree 가 존재한다" 를 증명하시오. (최적 트리 T 의 가장 깊은 형제를 a, b 라 하자)</p>',
 model='<b>가정</b>: 그런 최적 트리는 없다 → 최적 트리 T 의 가장 깊은 형제 a, b 는 x, y 가 아니다.<br>x 와 a 를 바꾼 트리 T′: cost(T) − cost(T′) = (f(x) − f(a))(d<sub>T</sub>(x) − d<sub>T</sub>(a)) ≥ 0 (f(x) ≤ f(a), d<sub>T</sub>(x) ≤ d<sub>T</sub>(a)) → cost(T′) ≤ cost(T) → T′ 도 최적. 같은 방법으로 y ↔ b → T″ 도 최적.<br><b>모순</b>: T″ 은 x, y 를 가장 깊은 형제로 갖는 최적 트리 → 가정이 틀림.',
 rubric=[['가정 (명제 부정)', 2], ['x ↔ a 교환과 cost 차이 식', 3], ['두 인수의 부호와 이유', 3], ['T″ 최적 → 모순', 2]], src=src('lem1')),
dict(type='short', lv='하', unit='N-Queens', pts=6,
 q='<p>6-Queens 를 0행부터, 각 행에서 0열부터 놓아 보는 백트래킹으로 풀 때 처음 찾는 해 X 를 쓰시오. (X[k] = k 행 퀸의 열)</p>',
 show=xs(Q6), alt=['1, 3, 5, 0, 2, 4', '1,3,5,0,2,4', '135024'], exp='X[0] = 0 아래는 모두 실패 → X[0] = 1 → [1, 3, 5, 0, 2, 4].', src=src('nq', 'safe')),
dict(type='table', lv='중', unit='subsetsum_sol2', pts=6,
 q=f'<p>A = {xs(SA)}, S = {SS}, n = {len(SA)} 에 아래 subsetsum_sol2 를 subsetsum_sol2(0) 부터 돌린다 (X[k] = 1 을 먼저, 그다음 0). 출력되는 X 를 출력 순서대로 쓰시오.</p>' + pre(SOL2_CODE), head=['순서', 'X'],
 rows=[[str(k + 1), LST(x)] for k, x in enumerate(SOL2)],
 exp='포함 (1) 가지를 먼저 끝까지 보므로 3 + 5 + 2 ([1, 1, 0, 0, 1]) 가 먼저, 그다음 3 + 7 ([1, 0, 0, 1, 0]).', src=src('sol2')),
dict(type='table', lv='중', unit='0/1 knapsack', pts=9,
 q=f'<p>가치 P = {xs(KP)}, 무게 S = {xs(KS_)}, K = {KK} (가성비 내림차순). 아래 knapsack 코드 (가지로 가기 전 상한 검사, MP 는 리프 · 용량이 0 일 때 갱신) 로 풀 때 빈칸을 채우시오.</p>' + pre(KN_CODE) + KN_NOTE,
 head=['가지', '상한 (또는 이유)', '감 / 안 감'], rows=knap_rows(KP, KS_, KK) + [['결과 X, MP', Bk(f'{xs(KX)}, {KMP}', f'{xs(KX).replace(" ", "")}, {KMP}'), '']],
 exp=f'가성비 6, 4, 3, 2. MP = {KMP} (아이템 0, 1 = 30 + 28, 무게 12 로 꽉 참). 이후 제외 가지들의 상한은 모두 {KMP} 이하라 가지 않는다.', src=src('bound', 'kcode')),
dict(type='table', lv='중', unit='Prim 코드 추적', pts=10,
 q='<p>다음 그래프에 아래 Prim 코드 (cost[v], E[v], min heap) 를 적용한다 (1 이 먼저 꺼내짐). 차례마다 꺼낸 노드, key, 그 뒤 바뀐 노드를 쓰시오. (바뀐 노드는 이름순 "노드 = 새 cost", 없으면 "없음")</p>' + gsvg(P1, G1, maxw=100, title='graph') + pre(PRIM_CODE),
 head=PRIM_HEAD, rows=prim_trace_rows(PR1), exp=prim_trace_exp(PR1) + f'<br>cost[4] 는 8 → 6 → 2, cost[6] 은 10 → 1 로 줄어든다. MST 합 {C1}.', src=src('pkey', 'pcode')),
dict(type='table', lv='중', unit='Kruskal', pts=7,
 q='<p>다음 그래프에 Kruskal 을 적용한다. 비용 순서대로 각 간선을 추가하면 O, 건너뛰면 X 를 쓰시오 (멈추는 곳까지). 건너뛴 간선이 만드는 사이클도 쓰시오.</p>' + gsvg(P1, G1, maxw=100, title='graph'),
 head=['간선 (비용)', '추가?'], rows=[[f'{es(s["e"])} ({G1[s["e"]]})', OXB(s['add'])] for s in KR1] + [['건너뛴 간선의 사이클', Bk('3 − 4 − 5 − 3', '3-4-5', '3 4 5', '345', '3 − 4 − 5')]],
 exp=' → '.join(f'{es(s["e"])} {"O" if s["add"] else "X"}' for s in KR1) + '. 3 − 4 를 볼 때 3, 4 는 3 − 5 − 4 로 이미 연결 (find 같음) → 사이클 3 − 4 − 5. 6개 = n − 1 에서 멈춤.', src=src('ktr', 'kuf')),
dict(type='table', lv='하', unit='사이클 특성', pts=4,
 q='<p>다음 그래프의 사이클에서 MST 에 포함되지 않는 간선을 쓰시오.</p>' + gsvg(P1, G1, maxw=100, title='graph'), head=['사이클', '간선'],
 rows=[[c, EB(max(cycle_edges(G1, q), key=lambda e: G1[e]))] for c, q in [('1 − 2 − 3', '123'), ('4 − 6 − 7 − 5', '4675'), ('2 − 4 − 3', '243')]],
 exp='1 − 2 5, 2 − 3 3, 3 − 1 9 → 1 − 3. 4 − 6 10, 6 − 7 1, 7 − 5 7, 5 − 4 2 → 4 − 6. 2 − 4 8, 4 − 3 6, 3 − 2 3 → 2 − 4.', src=src('cyc')),
dict(type='table', lv='하', unit='거스름돈', pts=3,
 q='<p>동전 단위가 1원, 4원, 6원이고 거스름돈이 8원이다. 표를 채우시오.</p>', head=['항목', '답'],
 rows=[['큰 단위부터 거슬러 줄 때 동전 개수', NB(3)], ['가능한 최소 동전 개수', NB(2)], ['큰 단위부터가 최적이 아닌 이유', Bk('작은 단위가 큰 단위의 약수가 아니다', '4 가 6 의 약수가 아님', '약수 관계가 아님')]],
 exp='큰 단위부터: 6 + 1 + 1 → 3개. 최적: 4 + 4 → 2개. 4 가 6 의 약수가 아니라서 큰 단위부터가 최적이 아니다.', src=src('coin', 'coinbad')),
dict(type='table', lv='중', unit='미로', pts=5,
 q=f'<p>4 × 4 미로 (회색 = 벽) 에서 (0, 0) 부터 (3, 3) 까지 가는 길을 백트래킹으로 찾는다. 남쪽 (↓) 을 먼저, 동쪽 (→) 을 나중에 시도하고 첫 해에서 멈춘다 (칸은 (행, 열)).</p>{maze_html(GM1)}',
 head=['항목', '답'], rows=[['찾은 경로', Bk(pth(PM1), pth(PM1).replace(' → ', ' '))], ['들어갔다가 더 갈 곳이 없어 되돌아 나온 칸', Bk('(2, 0)', '(2,0)')]],
 exp=pth(PM1) + '. (1, 0) 에서 남쪽 (2, 0) 으로 갔지만 (2, 0) 의 남쪽 (3, 0) 과 동쪽 (2, 1) 이 모두 벽 → (1, 0) 으로 되돌아와 동쪽 (1, 1) 로.' + sst_svg(TM1, W=380, title='미로 SST'), src=src('maze')),
dict(type='table', lv='하', unit='수행시간', pts=4,
 q='<p>각 알고리즘의 수행시간을 Big-O 로 쓰시오 (n = 문자 · 강의 · 노드 · 행렬의 수, m = 간선 수).</p>', head=['알고리즘', '수행시간'],
 rows=[['Huffman 코딩 (min heap)', Bk('O(n log n)')], ['강의실 배정 (정렬 포함)', Bk('O(n log n)')], ['Prim (min heap)', Bk('O((m + n) log n)', 'O(m log n)')], ['Kruskal', Bk('O(m log m)', 'O(m log n)')], ['행렬 곱셈 순서 DP', Bk('O(n³)', 'O(n^3)')]],
 exp='Huffman: 반복 n − 1 번 × heap 연산 O(log n). 강의실: 정렬 O(n log n) + for O(n). Prim: delete_min n 번 + decrease_key m 번, 각 O(log n). Kruskal: 정렬 O(m log m). 행렬 DP: 칸 O(n²) × 후보 O(n).', src=src('pcode', 'mtab')),
dict(type='table', lv='하', unit='Huffman 코드', pts=3,
 q='<p>Huffman 코딩을 이름을 바꿔 쓴 코드이다 (H = 노드들의 min heap, w() = 빈도수). 빈칸을 채우시오.</p>' + pre(HUF_Q), head=['빈칸', '답'],
 rows=[['(가)', Bk('len(H) > 1', 'len(H)>1')], ['(나) (두 곳 같음)', Bk('extract_min(H)')], ['(다)', Bk('w(p) + w(q)', 'w(p)+w(q)')], ['(라)', Bk('insert(H, r)', 'insert(H,r)')]],
 exp='노드가 하나 남을 때까지, 빈도가 가장 작은 두 노드를 꺼내 부모 r 로 묶고 빈도를 합해 다시 넣는다.', src=src('hdraw')),
OX('여러 단원', 3, '알고리즘 설명이다.', [
 ('그리디 방법은 한 번 고른 선택을 되돌리지 않는다.', True, '되돌리는 것은 백트래킹.'),
 ('허프만 코드에서는 어떤 문자의 코드도 다른 문자 코드의 앞부분 (접두어) 이 되지 않는다.', True, 'prefix-free — 문자가 모두 리프에 있기 때문.'),
 ('백트래킹은 최악의 경우에도 다항 시간 안에 끝난다.', False, '모든 경우 (2ⁿ 등) 를 볼 수 있어 지수 시간이 걸릴 수 있다.'),
 ('Kruskal 은 진행하는 동안 항상 트리 하나를 유지한다.', False, '여러 트리 (포레스트) 를 합쳐 간다. 트리 하나를 키우는 것은 Prim.'),
 ('행렬 곱셈 순서 DP 에서 DP[i][i] = 0 이다.', True, '행렬 하나는 곱셈이 필요 없다.'),
], src('room', 'maze', 'ktr', 'mrec')),
dict(type='table', lv='중', unit='행렬 곱셈 순서', pts=14,
 q='<p>P = [None, 3, 5, 2, 4, 6] 이다 (M<sub>i</sub> 의 크기 = P[i] × P[i + 1]).</p>' + sizes(MP1) + '<p>(1) DP[a][b] = min ( DP[a][i] + DP[i + 1][b] + (가) ) 에서 i 의 범위와 (가) 를 쓰시오. (2) DP 테이블을 채우시오.</p>',
 head=['칸', 'i', '값'], rows=[['(1) i 의 범위', '', Bk('a ≤ i < b', 'a … b − 1', 'a ~ b-1', 'a <= i < b', 'i = a … b − 1')], ['(1) (가)', '', Bk('P[a]P[i+1]P[b+1]', 'P[a]P[i + 1]P[b + 1]', 'P[a]×P[i+1]×P[b+1]')]] + mat_rows(MD1, MC1, 4),
 exp='(1) DP[a][b] = min<sub>i = a … b−1</sub> (DP[a][i] + DP[i + 1][b] + P[a]P[i + 1]P[b + 1]), DP[i][i] = 0.<br>' + mat_exp(MD1, MC1, MP1, 4) + '<br>답 114 (i = 2 → (M₁M₂)(M₃M₄)).', src=src('mrec', 'mtab')),
]
P_('final-1', '기말 모의고사 1회', '<b>기말 모의고사 1회</b> (8주차 1차시 행렬 곱셈 순서, 9주차 2차시 ~ 14주차 2차시)<br>강의실 · Huffman 코드 · 보조 명제 1 · N-Queens · Subset Sum · 0/1 knapsack · Prim 코드 추적 · Kruskal · 사이클 특성 · 거스름돈 · 미로 · 수행시간 · Huffman 코드 빈칸 · OX · 행렬 곱셈 순서 (75분 권장)', F1)

# ════════════════ final-2 ════════════════
ROOM_Q = '''L = [0]
k = 0
for i in range(1, n):
    if (가):
        (나)
        (다)
return L'''
BT_Q = '''def Backtrack(k):
    if (가):
        output solution
        return
    for each possible candidate c for X[k]:
        if (나):
            X[k] = c
            (다)'''
KR_C = '''def MST(V, E):
    R = []
    for each x ∈ V:
        init(x)
    sort E by weight (ascending)
    for each (a, b) in E:
        if root(a) != root(b):
            R.append((a, b))
            merge(root(a), root(b))
        if len(R) == len(V) - 1:
            break
    return R'''
F2 = [
dict(type='short', lv='하', unit='일의 개수', pts=4,
 q=f'<p>일 6개의 소요시간 D = {xs(JA)}, 하루 시간 H = {JT} 이다. 짧은 일부터 하는 전략으로 할 수 있는 일의 개수를 쓰시오.</p>',
 show='4', alt=['4개'], exp='정렬 1, 2, 3, 5, 6, 8 → 누적 1, 3, 6, 11, 17 → 11 ≤ 12 까지 4개.', src=src('job')),
dict(type='table', lv='하', unit='강의실 배정 코드', pts=6,
 q='<p>강의실 배정 코드 (F 오름차순 정렬됨) 의 빈칸을 채우시오.</p>' + pre(ROOM_Q), head=['빈칸', '답'],
 rows=[['(가)', Bk('F[k] <= S[i]', 'F[k]<=S[i]', 'S[i] >= F[k]')], ['(나)', Bk('L.append(i)')], ['(다)', Bk('k = i', 'k=i')]],
 exp='k = 가장 최근에 배정한 강의. 그 강의가 끝난 뒤 (같은 시각 포함) 시작하면 배정하고 k 를 바꾼다.', src=src('room')),
dict(type='essay', lv='중', unit='Huffman 트리', pts=10,
 q=f'<p>빈도수 p 3, q 7, r 8, s 10, t 12, u 20 으로 Huffman 트리를 그리고 각 문자의 코드와 cost(T) 를 쓰시오. {RULE}</p>',
 model=tree_svg(HT2) + ', '.join(f'{ch} = {HC2[ch]}' for ch in sorted(HC2)) + f'<br>묶는 순서: ' + ' → '.join(f'{name(x)} + {name(y)} = {s}' for x, y, s in HM2) + f'. r (8) 다음은 새 노드 10 과 s (10) 가 동점 → 새 노드 먼저. cost = 10 + 18 + 22 + 38 + 60 = {cost(HF2, HC2)}.',
 rubric=[['묶는 순서 (동점에서 새 노드 먼저)', 3], ['트리 모양과 0 / 1', 3], ['코드 6개', 2], ['cost 148', 2]], src=src('hdraw', 'cost')),
dict(type='essay', lv='상', unit='일의 개수 증명', pts=12,
 q=f'<p>짧은 일부터 하는 전략이 m 개를 골랐다 ({sub("u",1)} ≤ ⋯ ≤ {sub("u","m")}, 그다음 짧은 일 {sub("u","m+1")}). 이 전략이 최적임을 귀류법으로 증명하시오. (하루 시간 H)</p>',
 model=f'<b>가정</b>: 최적이 아니다 → m + 1 개를 할 수 있는 해가 있다 → 짧은 순 {sub("v",1)} ≤ ⋯ ≤ {sub("v","m+1")}.<br>U = {sub("u",1)} + ⋯ + {sub("u","m")}, V = {sub("v",1)} + ⋯ + {sub("v","m")}<br>(1) U + {sub("u","m+1")} &gt; H (2) V + {sub("v","m+1")} ≤ H (3) U ≤ V (4) {sub("u","m+1")} ≤ {sub("v","m+1")}<br>(3) + (4) → U + {sub("u","m+1")} ≤ V + {sub("v","m+1")} ≤ H ↔ (1) → <b>모순</b>.',
 rubric=[['가정 (m + 1 개)', 3], ['(1) (2)', 3], ['(3) (4) 와 이유', 4], ['모순 · 결론', 2]], src=src('jobpf')),
dict(type='essay', lv='중', unit='Subset Sum 트리', pts=8,
 q=f'<p>A = {xs(SA2)}, S = {SS2}. subsetsum1 의 상태 공간 트리 (SST) 를 그리시오 (노드 = 남은 S, 왼쪽 가지 = 포함 ○, 오른쪽 가지 = 제외 ✕, 첫 True 에서 멈춤).</p>',
 model=sst_svg(SST2, W=420, title='Subset Sum SST') + '노랑 = 처음 True (S = 0). 끝에 상자가 없는 가지 = 찾은 뒤라 보지 않은 가지.',
 rubric=[['포함 먼저 · 남은 S 계산', 3], ['음수 · 원소 끝에서 False', 3], ['첫 True 에서 멈춤', 2]], src=src('ss1', 'sstree')),
dict(type='table', lv='하', unit='Backtrack 일반형', pts=6,
 q='<p>백트래킹 일반형의 빈칸을 채우시오. (B = 한계함수)</p>' + pre(BT_Q), head=['빈칸', '답'],
 rows=[['(가)', Bk('k >= n', 'k>=n', 'k == n')], ['(나)', Bk('B(X[0], X[1], ..., X[k-1], c) == True', 'B(X[0], ..., X[k-1], c)', 'B(X[0],...,X[k-1],c)')], ['(다)', Bk('Backtrack(k + 1)', 'Backtrack(k+1)')]],
 exp='X 를 다 정하면 출력. 후보 c 가 조건과 충돌하지 않을 때 (B 가 True) 만 정하고 다음 자리로.', src=src('gen')),
dict(type='short', lv='하', unit='fractional', pts=4,
 q=f'<p>K = {FK}, 무게 S = {xs(FS)}, 가치 P = {xs(FP)} 을 fractional (쪼개기 허용) 로 채울 때의 최대 가치를 쓰시오.</p>', show='115', alt=['115.0'],
 exp='가성비 20, 6, 5, 2 → 아이템 0 (2), 1 (5) 다 넣고 남은 9 에 아이템 2 의 9/10 → 40 + 30 + 45 = 115.', src=src('fr')),
dict(type='table', lv='중', unit='Prim (컷)', pts=8,
 q='<p>다음 그래프에 <b>g 에서 시작</b>하는 Prim (컷 방식) 을 적용한다. 단계마다 고른 간선과 비용을 쓰시오.</p>' + gsvg(P2, G2, maxw=100, title='graph'),
 head=['단계', '간선', '비용'], rows=[[str(k + 1), EB(s['e']), NB(G2[s['e']])] for k, s in enumerate(PC2)] + [['합', '', NB(C2)]],
 exp=' → '.join(f'{es(s["e"])} ({G2[s["e"]]})' for s in PC2) + f' = {C2}. 두 번째 단계 컷 {{f, g}} 의 간선은 e − g 12, e − f 8, d − f 11, b − f 10 → e − f.', src=src('prim')),
dict(type='table', lv='중', unit='Kruskal (기호 바꿈)', pts=9,
 q='<p>Kruskal 을 다른 이름으로 쓴 코드이다. 아래 그래프에 적용할 때 각 간선을 R 에 넣으면 O, 아니면 X 를 쓰시오 (멈추는 곳까지). 그리고 root, merge 가 하는 일을 쓰시오.</p>' + pre(KR_C) + gsvg(P2, G2, maxw=100, title='graph'),
 head=['항목', '답'], rows=[[f'{es(s["e"])} ({G2[s["e"]]})', OXB(s['add'])] for s in KR2] + [['root', Bk('노드가 속한 집합 (트리) 의 대표를 찾는다 (find)')], ['merge', Bk('두 집합을 하나로 합친다 (union)')]],
 exp=' → '.join(f'{es(s["e"])} {"O" if s["add"] else "X"}' for s in KR2) + '. a − b: a − c − e − d − b 로 연결, b − c: 이미 연결 → 건너뜀. 6개에서 멈춤.', src=src('ktr', 'kuf')),
dict(type='short', lv='하', unit='강의실 배정', pts=4,
 q='<p>강의 8개의 시작 시간 S 와 끝 시간 F 이다 (F 오름차순). 빨리 끝나는 강의부터 배정할 때 고르는 강의 번호를 순서대로 쓰시오.</p>' + ctab(['i'] + [str(i) for i in range(8)], [['S'] + list(map(str, RS2)), ['F'] + list(map(str, RF2))]),
 show=xs(RL2), alt=['0, 2, 4', '0,2,4', '024'], exp='0 (끝 4) → 2 (S 4 ≥ 4, 끝 6) → 4 (S 6 ≥ 6, 끝 9) → 나머지는 모두 9 전에 시작 → [0, 2, 4], 3개.', src=src('room', 'roomex')),
dict(type='short', lv='하', unit='N-Queens', pts=3,
 q='<p>5-Queens 를 0행부터, 각 행에서 0열부터 놓아 보는 백트래킹으로 풀 때 처음 찾는 해 X 를 쓰시오 (X[k] = k 행 퀸의 열).</p>',
 show=xs(Q5), alt=['0, 2, 4, 1, 3', '0,2,4,1,3', '02413'], exp='0행 0열 → 1행 2열 → 2행 4열 → 3행 1열 → 4행 3열. 되돌아갈 필요 없이 바로 찾는다.', src=src('nq', 'safe')),
dict(type='table', lv='중', unit='상한 · 최적', pts=4,
 q=f'<p>가치 P = {xs(KP2)}, 무게 S = {xs(KS2)}, 용량 K = {KK2} 이다 (가성비 내림차순). 표를 채우시오.</p>', head=['항목', '답'],
 rows=[['쪼개 넣을 수 있을 때 (fractional) 최대 가치', NB(47)], ['쪼갤 수 없을 때 (0/1) 최대 가치', NB(44)], ['0/1 에서 넣는 아이템 번호', Bk('0, 1', '0,1', '01')]],
 exp='fractional: 24 (4) + 20 (5) → 남은 1 에 아이템 2 의 1/3 → 3 → 47. 0/1: 아이템 0, 1 = 44 (무게 9). 0, 2, 3 = 39 (무게 10). 따라서 44.', src=src('fr', 'bound')),
dict(type='table', lv='하', unit='컷', pts=3,
 q='<p>아래 그래프에서 노드를 {a, b, c} 와 {d, e, f, g} 로 나눈 컷의 간선을 모두 쓰고, 그중 MST 에 반드시 들어가는 간선을 쓰시오.</p>' + gsvg(P2, G2, maxw=100, title='graph'),
 head=['항목', '답'], rows=[['컷의 간선', Bk(', '.join(es(e) for e in CUT2), ','.join(es(e) for e in CUT2))], ['MST 에 반드시 들어가는 간선', EB(CUT2[0])]],
 exp='컷의 간선: ' + ', '.join(f'{es(e)} ({G2[e]})' for e in CUT2) + f'. 최소 {es(CUT2[0])} (3) 이 유일한 최소 → 컷 특성으로 MST 에 들어간다.', src=src('cut')),
OX('여러 단원', 3, '알고리즘 설명이다.', [
 ('동전 단위가 1원, 5원, 7원일 때 큰 단위부터 거슬러 주면 10원은 동전 2개로 거슬러 준다.', False, '7 + 1 + 1 + 1 → 4개. 최적은 5 + 5 → 2개.'),
 ('강의실 배정에서 시작 시간이 빠른 강의부터 고르는 전략은 항상 최적이다.', False, '일찍 시작해 아주 늦게 끝나는 강의 하나가 여러 강의를 막을 수 있다. 최적은 빨리 끝나는 강의부터.'),
 ('Prim 은 시작 노드가 달라도 MST 비용의 합은 같다.', True, '어떤 컷이든 최소 간선을 포함하는 MST 가 있으므로 어디서 시작해도 MST.'),
 ('N-Queens 에서 행마다 퀸을 하나씩 놓으면 새 퀸을 놓을 때 같은 행은 검사할 필요가 없다.', True, 'X[k] 로 행이 이미 다르다.'),
 ('0/1 knapsack 에서 fractional 로 구한 값은 0/1 최적 값보다 작을 수 있다.', False, 'fractional ≥ 0/1 (그래서 상한으로 쓴다).'),
], src('coin', 'nq', 'cut')),
dict(type='essay', lv='상', unit='행렬 곱셈 순서', pts=16,
 q=f'<p>행렬 A₁ ~ Aₙ 의 크기가 d = [d₀, d₁, …, dₙ] 으로 주어지고 Aᵢ 의 크기는 <b>d[i − 1] × d[i]</b> 이다. (1) Aᵢ × ⋯ × Aⱼ 의 최소 비용 M[i][j] 의 점화식과 바닥 조건을 쓰고, (2) d = {xs(DD2)} 일 때 테이블 M 을 채워 M[1][4] 를 구하시오.</p>',
 model='(1) M[i][j] = min<sub>i ≤ k &lt; j</sub> (M[i][k] + M[k + 1][j] + d[i − 1] d[k] d[j]), M[i][i] = 0.<br>(2) ' + mat_exp(MD2, MC2, MP2, 4, 'M', 'k', fmt=lambda a, k, b: f'd[{a - 1}]d[{k}]d[{b}]') + f'<br>M[1][4] = <b>{MD2[(1, 4)]}</b> (k = 3).',
 rubric=[['점화식 (세 항 · k 범위)', 5], ['바닥 조건', 1], ['길이 2 칸 3개', 3], ['길이 3 칸 2개 (후보와 min)', 4], ['M[1][4] = 100', 3]], src=src('mrec', 'mtab')),
]
P_('final-2', '기말 모의고사 2회', '<b>기말 모의고사 2회</b> (8주차 1차시 행렬 곱셈 순서, 9주차 2차시 ~ 14주차 2차시)<br>일의 개수 · 강의실 코드 · Huffman 트리 · 일의 개수 증명 · Subset Sum SST · 일반형 · fractional · Prim (컷) · Kruskal (기호 바꿈) · 강의실 배정 · 5-Queens · 상한과 0/1 최적 · 컷 · OX · 행렬 곱셈 순서 설계 (75분 권장)', F2)

# ════════════════ final-3 ════════════════
F3 = [
dict(type='essay', lv='상', unit='Huffman 귀납 3단계', pts=12,
 q='<p>보조 명제 1, 2 와 귀납 가정 (n &lt; k 이면 Huffman 트리는 최적) 을 써서, 문자 k 개의 Huffman 트리 T 가 최적임을 증명하시오.</p>',
 model='T′ = T 에서 처음 묶은 x, y 를 부모 z 로 합친 트리 (k − 1 개). 보조 명제 2 → cost(T′) = cost(T) − f(x) − f(y).<br><b>가정</b>: cost(T″) &lt; cost(T) 인 최적 트리 T″ 이 있다. 보조 명제 1 → x, y 가 가장 깊은 형제인 T″ 을 고를 수 있다. 보조 명제 2 → cost(T″ − {x, y}) = cost(T″) − f(x) − f(y) &lt; cost(T′).<br><b>귀납 가정</b>: T′ 은 k − 1 개의 Huffman 트리 → 최적. <b>모순</b> → T 는 최적.',
 rubric=[['T′ 와 cost(T′) = cost(T) − f(x) − f(y)', 3], ['가정과 보조 명제 1 로 T″ 선택', 3], ['cost(T″ − {x, y}) &lt; cost(T′)', 3], ['귀납 가정 → 모순', 3]], src=src('step3', 'lem1', 'lem2')),
dict(type='table', lv='중', unit='강의실 증명', pts=6,
 q='<p>빨리 끝나는 강의부터 고른 결과 (r₁, …, r<sub>m</sub>) 가 최적임을 보이는 귀류법의 빈칸을 채우시오.</p><p>가정: 최적 해는 (가) 개 이상이다 → o₁, …, o<sub>m+1</sub> (끝 시간 순).<br>r₁ 은 전체 중 가장 빨리 끝나므로 o₁ 을 r₁ 으로 바꿔도 (나).<br>이렇게 차례로 바꾼 결과를 (r₁, …, r<sub>m</sub>, o<sub>m+1</sub>) 이라 하자.<br>그러면 알고리즘의 for 문은 r<sub>m</sub> 다음에 (다) 을 골랐어야 한다 → 모순.</p>',
 head=['빈칸', '답'], rows=[['(가)', Bk('m + 1', 'm+1')], ['(나)', Bk('겹치지 않는다', '겹치지 않음')], ['(다)', Bk('o_{m+1}', 'o<sub>m+1</sub>', 'om+1', 'o m+1')]],
 exp='o<sub>m+1</sub> 은 r<sub>m</sub> 과 겹치지 않으므로 for 문이 건너뛸 이유가 없다 → 알고리즘이 m 개에서 끝났다는 것과 모순.', src=src('roompf')),
dict(type='short', lv='하', unit='Huffman cost', pts=6,
 q=f'<p>빈도수 a 4, b 6, c 6, d 9, e 15 의 Huffman 트리의 cost(T) 를 쓰시오. (빈도가 같으면 새로 만든 노드를 먼저 꺼낸다)</p>', show='90', alt=[],
 exp=' → '.join(f'{name(x)} + {name(y)} = {s}' for x, y, s in HM3) + '. cost = 대표 빈도의 합 10 + 15 + 25 + 40 = 90 (보조 명제 2).', src=src('cost', 'lem2')),
dict(type='table', lv='하', unit='is_safe', pts=8,
 q='<p>4-Queens 에서 X = [1, 3] 까지 정했다 (0행 1열, 1행 3열). 2행의 각 열 c 에 대해 is_safe(2, c) 의 결과와 이유를 쓰시오. (' + SAFE_DEF + ')</p>', head=['c', '결과', '이유'],
 rows=[['0', Bk('True', 'O', '가능'), Bk('없음', '-', '충돌 없음')], ['1', Bk('False', 'X'), Bk('0행과 같은 열', '같은 열')], ['2', Bk('False', 'X'), Bk('1행과 대각선', '대각선')], ['3', Bk('False', 'X'), Bk('1행과 같은 열', '같은 열')]],
 exp='c = 1: X[0] = 1 같은 열. c = 2: |X[1] − 2| = 1 = |1 − 2| → 대각선. c = 3: X[1] = 3 같은 열. c = 0: |1 − 0| = 1 ≠ 2, |3 − 0| = 3 ≠ 1 → 안전.', src=src('safe')),
dict(type='essay', lv='상', unit='한계함수', pts=8,
 q='<p>0/1 knapsack 백트래킹에서 가지의 상한을 fractional knapsack 값으로 구한다. (1) 이 값이 상한이 되는 이유와 (2) "상한 ≤ MP 인 가지는 보지 않아도 된다" 는 이유를 쓰시오.</p>',
 model='(1) 0/1 로 채울 수 있는 방법은 모두 fractional 로도 채울 수 있고, fractional 은 남은 칸을 쪼개서 더 채울 수 있다 → 같은 남은 아이템 · 용량에서 fractional 값 ≥ 0/1 의 어떤 값. 그래서 그 가지 아래에서 얻을 수 있는 가치의 최댓값을 넘지 않는 위쪽 한계 (상한).<br>(2) 그 가지 아래의 어떤 해도 상한을 넘을 수 없으므로, 상한 ≤ MP 이면 지금까지 찾은 MP 보다 좋아질 수 없다 → 가지치기해도 최적을 잃지 않는다.',
 rubric=[['0/1 해 ⊂ fractional 해 (쪼개면 더 채움)', 3], ['그래서 상한', 2], ['상한 ≤ MP 면 더 좋아질 수 없음', 3]], src=src('bound', 'fr')),
dict(type='essay', lv='중', unit='가지치기 코드', pts=8,
 q='<p>오름차순 배열 arr 에서 합이 T 인 부분집합을 모두 출력하는 함수 go(k, cur) (cur = 지금까지 포함한 원소의 합, 선택은 Y[k]) 를 가지치기 (포함해서 T 를 넘으면 포함하지 않음) 를 넣어 쓰시오.</p>',
 model=pre('''def go(k, cur):
    if k == n:
        if cur == T:
            print(Y)
        return
    if cur + arr[k] <= T:
        Y[k] = 1
        go(k + 1, cur + arr[k])
    Y[k] = 0
    go(k + 1, cur)
# 첫 호출: go(0, 0)''') + '수업 subsetsum_sol2 (가지치기) 와 같은 구조. 지금까지의 합을 인자로 넘겨야 가지치기 조건을 계산할 수 있다.',
 rubric=[['k == n 에서 합 확인 · 출력 · return', 2], ['cur + arr[k] ≤ T 조건', 3], ['포함 / 제외 두 재귀와 cur 전달', 3]], src=src('sol2', 'prune')),
dict(type='table', lv='중', unit='MST 여러 개', pts=8,
 q='<p>다음 그래프의 MST 비용과 개수를 쓰고, 각 간선이 모든 MST 에 있으면 "모두", 일부에만 있으면 "일부", 없으면 "없음" 을 쓰시오.</p>' + gsvg(P3, G3, maxw=95, title='graph'),
 head=['항목', '답'], rows=[['MST 비용', NB(C3)], ['MST 개수', NB(len(M3))]] + [[es(e), Bk('모두' if e in ALL3 else ('일부' if e in ANY3 else '없음'))] for e in [('A', 'B'), ('A', 'C'), ('C', 'D'), ('D', 'F')]],
 exp='C − E 1, A − B 2, D − F 2, B − D 3 은 항상. C 를 A, B 쪽과 잇는 4 (A − C 또는 B − C) 중 하나 → 2개, 비용 1 + 2 + 2 + 3 + 4 = 12. C − D 5 는 B − C (4) 를 쓰면 B − C − D 사이클의 최대, A − C 를 쓰면 A − B − D − C 사이클의 최대 → 없음.', src=src('tie', 'cyc')),
dict(type='essay', lv='상', unit='컷 특성 증명', pts=12,
 q='<p>컷 특성 "컷에서 비용이 최소인 간선 e (유일) 를 포함하는 MST 가 존재한다" 를 귀류법으로 증명하시오.</p>',
 model='<b>가정</b>: e 를 포함하는 MST 는 없다 → e 를 포함하지 않는 MST T.<br>(1) T 는 신장 트리 → 컷의 간선 e′ 을 포함. (2) cost(e) &lt; cost(e′). (3) T′ = (T − {e′}) ∪ {e} 도 신장 트리. (4) cost(T′) = cost(T) − cost(e′) + cost(e) &lt; cost(T).<br><b>모순</b>: T 보다 싼 신장 트리 ↔ T 는 MST → e 를 포함하는 MST 존재.',
 rubric=[['가정과 T', 3], ['e′ 과 cost(e) &lt; cost(e′)', 3], ['T′ 과 비용 비교', 4], ['모순 · 결론', 2]], src=src('cutpf')),
dict(type='line', lv='중', unit='Prim 버그', pts=6,
 q='<p>Prim 코드에서 <b>한 줄</b>이 빠져 있다. 실행하면 heap 에서 꺼낸 노드가 F 에 들어가지 않아, 이미 MST 에 넣은 노드의 cost 가 다시 바뀐다. 빠진 줄이 들어가야 할 위치의 <b>바로 앞 줄</b>을 고르시오.</p>',
 code='\n' + PRIM_CODE.replace('    F[v] = True\n', ''), answer=[8],
 exp='v = Q.delete_min() 바로 뒤에 F[v] = True 가 있어야 한다. 없으면 F[w] == False 검사가 꺼낸 노드를 막지 못한다.', src=src('pcode')),
dict(type='short', lv='하', unit='일의 개수', pts=3,
 q='<p>일 6개의 소요시간이 [7, 3, 5, 2, 6, 4], 하루 시간이 13 이다. 짧은 일부터 하는 전략으로 할 수 있는 일의 개수를 쓰시오.</p>',
 show='3', alt=['3개'], exp='정렬 2, 3, 4, 5, 6, 7 → 누적 2, 5, 9, 14 → 9 ≤ 13 까지 3개 (14 &gt; 13).', src=src('job')),
dict(type='table', lv='중', unit='미로', pts=3,
 q=f'<p>4 × 4 미로 (회색 = 벽) 에서 (0, 0) 부터 (3, 3) 까지 가는 길을 백트래킹으로 찾는다. 남쪽 (↓) 을 먼저, 동쪽 (→) 을 나중에 시도하고 첫 해에서 멈춘다 (칸은 (행, 열)). 벽이나 미로 밖이라 실패한 시도의 수도 쓰시오.</p>{maze_html(GM3)}',
 head=['항목', '답'], rows=[['찾은 경로', Bk(pth(PM3), pth(PM3).replace(' → ', ' '))], ['벽 · 미로 밖이라 실패한 시도의 수', NB(XM3)]],
 exp=pth(PM3) + f'. 실패한 시도 = 상태 공간 트리의 ✕ 노드 {XM3}개.' + sst_svg(TM3, W=380, title='미로 SST'), src=src('maze')),
dict(type='table', lv='중', unit='Kruskal', pts=4,
 q='<p>다음 그래프에 Kruskal 을 적용한다. 비용이 작은 간선부터 차례로, 추가하면 O, 사이클이 생겨 건너뛰면 X 를 쓰시오 (멈추는 곳까지). MST 비용도 쓰시오.</p>' + gsvg(P4, G4, maxw=100, title='graph'),
 head=['간선 (비용)', '추가?'], rows=[[f'{es(s_["e"])} ({G4[s_["e"]]})', OXB(s_['add'])] for s_ in KR4] + [['MST 비용', NB(C4)]],
 exp=' → '.join(f'{es(s_["e"])} {"O" if s_["add"] else "X"}' for s_ in KR4) + f'. 노드 6개 → 간선 5개에서 멈춘다. 비용 {C4}.', src=src('ktr')),
dict(type='table', lv='하', unit='fractional · 0/1', pts=3,
 q='<p>가치 [12, 10, 8], 무게 [3, 5, 4], 용량 6 이다. 표를 채우시오.</p>', head=['항목', '답'],
 rows=[['쪼개 넣을 수 있을 때 (fractional) 최대 가치', NB(18)], ['쪼갤 수 없을 때 (0/1) 최대 가치', NB(12)]],
 exp='가성비 4, 2, 2. fractional: 12 (3) + 남은 3 에 가성비 2 짜리 → 6 → 18. 0/1: 무게 3 짜리 (12) 를 넣으면 남은 3 에 아무것도 안 들어감 → 12 (다른 조합은 10, 8 뿐).', src=src('fr')),
OX('여러 단원', 3, '알고리즘 설명이다.', [
 ('Huffman 코딩에서 문자가 n 개이면 while 문은 n − 1 번 반복한다.', True, '반복마다 노드 수가 1 줄어 n 개 → 1 개.'),
 ('Subset Sum 을 원소마다 포함 / 제외로 나누면 확인할 경우는 2ⁿ 가지이다.', True, '원소마다 2가지.'),
 ('사이클에서 비용이 최소인 간선은 MST 에 포함되지 않는다.', False, 'MST 에 포함되지 않는 것은 사이클에서 비용이 최대인 간선 (유일할 때).'),
 ('행렬 곱셈은 교환법칙이 성립하므로 곱하는 행렬의 순서를 바꿔도 된다.', False, '교환법칙은 성립하지 않는다. 바꿀 수 있는 것은 괄호 위치 (결합법칙).'),
 ('Kruskal 의 수행시간은 간선 정렬이 지배하여 O(m log m) 이다.', True, '정렬 O(m log m), find · union m 번 O(m log n).'),
], src('lem2', 'ss1', 'cyc', 'ktr')),
dict(type='table', lv='중', unit='틀린 점화식 · 표', pts=10,
 q='<p>학생이 DP[a][b] = min<sub>i = a … b</sub> (DP[a][i] + DP[i + 1][b] + P[a]P[i]P[b]) 라고 썼다 (Mᵢ 의 크기 = P[i] × P[i + 1]). (1) 틀린 세 곳을 고치고 (2) P = [None, 3, 2, 6, 4, 1] 일 때 올바른 DP[1][4] 와 그때의 i 를 쓰시오.</p>' + sizes(MP3),
 head=['항목', '답'], rows=[['i 의 끝', Bk('b − 1', 'b-1')], ['가운데 P', Bk('P[i + 1]', 'P[i+1]')], ['마지막 P', Bk('P[b + 1]', 'P[b+1]')], ['DP[1][4]', NB(MD3[(1, 4)])], ['그때의 i', NB(1)]],
 exp='i = b 이면 DP[b + 1][b] (존재 X). M′ 의 열 수 = P[i + 1], M″ 의 열 수 = P[b + 1].<br>' + mat_exp(MD3, MC3, MP3, 4), src=src('mrec', 'mtab')),
]
P_('final-3', '기말 모의고사 3회', '<b>기말 모의고사 3회</b> (8주차 1차시 행렬 곱셈 순서, 9주차 2차시 ~ 14주차 2차시)<br>Huffman 귀납 단계 · 강의실 증명 · is_safe · 한계함수 · 가지치기 코드 · MST 여러 개 · 컷 특성 증명 · Prim 버그 · 일의 개수 · 미로 · Kruskal · fractional 과 0/1 · OX · 틀린 점화식 (75분 권장)', F3)
