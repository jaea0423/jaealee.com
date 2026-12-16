# 그래프 문제지 6개 — graph-0 (기초 OX) / graph-1a·1b·1c (기본 1·2·3회) / graph-2 (응용) / graph-3 (심화)
# 교수님 기말 안내 (12/07): 그래프가 주어졌을 때 Prim · Kruskal 을 적용할 수 있는지 — 과정 따라가기 · 빈칸 채우기 중심
# 계산 값은 graph_common 으로 구하고 assert 로 확인
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bt_common import Bk, pre, ctab, page, OX
from graph_common import *
W = '2026년 12월 9일 작성'
SRC = {
 'gdef': ['13-1', 's7', '그래프 정의 · degree'], 'grep': ['13-1', 's8', '표현 방법'], 'tree': ['13-2', 's1', '사이클과 트리'],
 'st': ['13-2', 's2', '신장 트리 · MST'], 'cost': ['13-2', 's3', '가중치와 비용'], 'mstp': ['13-2', 's4', 'MST 문제'], 'ex': ['13-2', 's6', '예시 그래프의 MST'],
 'p1': ['13-2', 's7', '성질 1 — 트리'], 'cut': ['13-2', 's8', '컷 특성'], 'cutpf': ['13-2', 's9', '컷 특성 증명'], 'prim': ['13-2', 's10', 'Prim'],
 'tie': ['13-2', 's11', '동점 선택'], 'cyc': ['13-2', 's12', '사이클 특성'], 'kr': ['13-2', 's13', 'Kruskal'],
 'pf': ['14-1', 's1', 'F 와 V − F'], 'pbig': ['14-1', 's2', 'Prim 큰 그림'], 'pkey': ['14-1', 's4', 'cost[v] · E[v]'], 'pcode': ['14-1', 's5', 'Prim 코드'], 'ptime': ['14-1', 's6', 'Prim 수행시간'],
 'kcyc': ['14-2', 's1', '사이클 성질과 Kruskal'], 'kps': ['14-2', 's2', 'Kruskal 의사코드'], 'forest': ['14-2', 's3', 'forest'], 'ktr': ['14-2', 's4', 'Kruskal 예제 추적'],
 'kcode': ['14-2', 's6', 'union-find 코드'], 'ktime': ['14-2', 's8', 'Kruskal 수행시간'],
}
def src(*k): return [SRC[x] for x in k]
def P_(slug, title, level, scope, exam): page(slug, title, level, scope, exam, written=W)
def es(e): return f'{e[0]} − {e[1]}'
def EB(e):
    """간선 답 — 순서 · 표기 차이 허용"""
    u, v = e; return Bk(f'{u} − {v}', f'{v} − {u}', f'{u}-{v}', f'{v}-{u}', f'{u} - {v}', f'{v} - {u}', f'{u}{v}', f'{v}{u}', f'({u}, {v})', f'({v}, {u})', f'{u},{v}')
def OXB(b): return Bk('O', 'o') if b else Bk('X', 'x')
def NB(x): return Bk(str(x))
def LST(xs):
    """노드 목록 답 — "2, 5" · "2,5" · "25" 허용"""
    xs = [str(x) for x in xs]; return Bk(', '.join(xs), ','.join(xs), ''.join(xs), ' '.join(xs)) if xs else Bk('없음', '-')
def lv(q, l): q['lv'] = l; return q
def KEY(r, k): return Bk('∞', 'inf', 'math.inf') if k == 0 else NB(r['key'])
def KS(r, k): return '∞' if k == 0 else str(r['key'])
INFS = '∞'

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
KR_CODE = '''def Kruskal(V, E):
    T = []
    for each v ∈ V:
        make-set(v)
    sort E in non-decreasing order of weights
    for each e = (u, v) in E:
        if find(u) != find(v):
            T.append(e)
            union(find(u), find(v))
        if |T| == n - 1:
            break
    return T'''
def blank(code, reps):
    for a, b in reps:
        assert code.count(a) == 1, a; code = code.replace(a, b)
    return code

# ═════════ 수업 값 ═════════
PC_W = prim_code(GW, 'a', pick=lambda c: 'c' if 'c' in c else c[0])   # 수업: c, h 둘 다 8 → c
assert ''.join(r['v'] for r in PC_W) == 'abcifghde' and sum(GW[ek(GW, *r['add'])] for r in PC_W if r['add']) == 37
PCUT_W = prim_cut(GW, 'a', tie=('b', 'c'))
assert [s['e'] for s in PCUT_W] == [('a', 'b'), ('b', 'c'), ('c', 'i'), ('c', 'f'), ('f', 'g'), ('g', 'h'), ('c', 'd'), ('d', 'e')]
KORD = [ek(GW, *e) for e in [('g', 'h'), ('c', 'i'), ('f', 'g'), ('c', 'f'), ('a', 'b'), ('g', 'i'), ('h', 'i'), ('c', 'd'), ('b', 'c'), ('a', 'h'), ('d', 'e'), ('e', 'f'), ('b', 'h'), ('d', 'f')]]
KS_W = kruskal(GW, KORD); assert [s['add'] for s in KS_W] == [True] * 5 + [False, False, True, True, False, True]
CUT_S = set('abhig'); CUT_W = cut_edges(GW, CUT_S); assert CUT_W == [('c', 'i'), ('f', 'g'), ('b', 'c')]
# 새 graph — 기본 2회 (A ~ G)
GB = {('A', 'B'): 7, ('A', 'F'): 4, ('B', 'C'): 9, ('B', 'G'): 6, ('C', 'D'): 2, ('C', 'G'): 3, ('D', 'E'): 11, ('E', 'G'): 8, ('E', 'F'): 10, ('F', 'G'): 5, ('D', 'G'): 1}
PB = {'A': (36, 110), 'B': (140, 30), 'C': (270, 30), 'D': (374, 110), 'E': (270, 190), 'F': (140, 190), 'G': (205, 110)}
CB_, MB_ = msts(GB); assert CB_ == 26 and len(MB_) == 1
PC_B = prim_code(GB, 'A'); assert ''.join(r['v'] for r in PC_B) == 'AFGDCBE' and not any(r['tie'] for r in PC_B)
KS_B = kruskal(GB); assert [s['add'] for s in KS_B] == [True, True, False, True, True, True, False, True]
# 새 graph — 기본 3회 (1 ~ 8)
GC = {('1', '2'): 12, ('1', '3'): 5, ('2', '3'): 11, ('2', '4'): 6, ('3', '4'): 15, ('3', '5'): 8, ('4', '5'): 13, ('4', '6'): 3, ('5', '6'): 14, ('5', '7'): 10, ('6', '7'): 9, ('6', '8'): 16, ('7', '8'): 4, ('2', '6'): 7}
PCC = {'1': (36, 110), '2': (130, 30), '3': (130, 190), '4': (240, 85), '5': (240, 190), '6': (350, 30), '7': (350, 190), '8': (450, 110)}
CC_, MC_ = msts(GC); assert CC_ == 45 and len(MC_) == 1
PC_C = prim_code(GC, '1'); assert ''.join(r['v'] for r in PC_C) == '13578642' and not any(r['tie'] for r in PC_C)
KS_C = kruskal(GC); assert [s['add'] for s in KS_C] == [True, True, True, True, False, True, True, True]
# 응용 — 동점이 있는 graph
GT = {('A', 'B'): 1, ('B', 'C'): 2, ('A', 'C'): 2, ('C', 'D'): 3, ('B', 'D'): 3, ('D', 'E'): 1, ('C', 'E'): 4}
PT = {'A': (36, 30), 'B': (36, 170), 'C': (180, 30), 'D': (180, 170), 'E': (320, 100)}
CT_, MT_ = msts(GT); assert CT_ == 7 and len(MT_) == 4
ALL_T = set.intersection(*[set(t) for t in MT_]); ANY_T = set.union(*[set(t) for t in MT_])
assert ALL_T == {('A', 'B'), ('D', 'E')} and ANY_T - ALL_T == {('A', 'C'), ('B', 'C'), ('B', 'D'), ('C', 'D')}
# 응용 — 연결 안 된 graph (Kruskal → forest)
GF = {('A', 'B'): 3, ('B', 'C'): 1, ('A', 'C'): 2, ('C', 'D'): 4, ('B', 'D'): 5, ('E', 'F'): 2, ('F', 'G'): 6, ('E', 'G'): 3}
PF = {'A': (36, 30), 'B': (36, 170), 'C': (160, 30), 'D': (160, 170), 'E': (270, 30), 'F': (270, 170), 'G': (380, 100)}
KS_F = kruskal(GF); assert len(KS_F) == len(GF) and len(KS_F[-1]['T']) == 5 and len(sets_of(KS_F[-1]['comp'], nodes_of(GF))) == 2
assert [s['e'] for s in KS_F] == [('B', 'C'), ('A', 'C'), ('E', 'F'), ('A', 'B'), ('E', 'G'), ('C', 'D'), ('B', 'D'), ('F', 'G')]
assert [s['add'] for s in KS_F] == [True, True, True, False, True, True, False, False]
# 응용 — a − h 가 3 으로 바뀌면
GH = dict(GW); GH[('a', 'h')] = 3; CH_, MH_ = msts(GH); assert CH_ == 32 and len(MH_) == 1 and ('a', 'h') in MH_[0] and ('a', 'b') in MH_[0] and ('b', 'c') not in MH_[0]
# 응용 — e 에서 시작한 Prim (cut 방식)
PCUT_E = prim_cut(GW, 'e'); assert sum(GW[s['e']] for s in PCUT_E) == 37 and [s['tie'] for s in PCUT_E].count(True) == 1
# 심화 — 새 graph 전체 heap 추적 (기본 2회 graph 를 D 에서 시작)
EDGE_EVERY = {('g', 'h'): '모든 MST', ('b', 'c'): '일부 MST', ('a', 'h'): '일부 MST', ('d', 'f'): '어느 MST 에도 없음', ('h', 'i'): '어느 MST 에도 없음', ('c', 'i'): '모든 MST'}
for e, k in EDGE_EVERY.items():
    n_in = sum(e in t for t in WMST); assert {'모든 MST': 2, '일부 MST': 1, '어느 MST 에도 없음': 0}[k] == n_in

def fig(P, G, **k): return gsvg(P, G, **k)
FIG_W = fig(PW, GW, maxw=105, title='예제 graph')
FIG_B = fig(PB, GB, maxw=95, title='graph B')
FIG_C = fig(PCC, GC, maxw=110, title='graph C')

def prim_rows(rows, after_cols, cols):
    """Prim 코드 추적 — 꺼낸 노드 · key · 꺼낸 뒤 cost[x] (E[x]) 표"""
    out = []
    for r in rows:
        out.append([Bk(r['v']), Bk(str(r['key']) if r['key'] != 0 else '0')] + [Bk(f"{r['cost'][x]} ({r['E'][x]})" if r['E'][x] else (INFS if r['cost'][x] == INF else str(r['cost'][x])), f"{r['cost'][x]}({r['E'][x]})", f"{r['cost'][x]}, {r['E'][x]}") for x in cols])
    return out

# ════════════════ graph-0 기초 OX ════════════════
G0 = [
OX('그래프 기본', 15, '그래프의 정의와 용어에 대한 설명이다. 문장의 "위 그래프" 는 노드 1 ~ 6, 간선 1−2, 1−5, 2−3, 2−5, 3−4, 4−5, 4−6 인 그래프이다.', [
 ('그래프 G = (V, E) 에서 V 는 간선의 집합, E 는 노드의 집합이다.', False, 'V 는 노드 (vertex) 의 집합, E 는 간선 (edge) 의 집합.'),
 ('노드의 차수는 그 노드에 붙어 있는 간선의 수이다.', True, 'incident 한 간선의 수.'),
 ('위 그래프에서 노드 2 의 차수는 3 이다.', True, '1, 3, 5 와 연결.'),
 ('위 그래프에서 차수가 1 인 노드는 없다.', False, '노드 6 (4 와만 연결).'),
 ('두 노드가 간선 하나로 직접 연결되어 있으면 두 노드는 인접하다고 한다.', True, 'adjacent.'),
 ('트리는 연결되어 있고 사이클이 없는 그래프이다.', True, 'connected + no cycle.'),
 ('노드가 n 개인 트리의 간선은 n 개이다.', False, 'n − 1 개.'),
], src('gdef', 'tree')),
OX('그래프 표현', 15, '그래프를 저장하는 방법에 대한 설명이다.', [
 ('노드가 n 개이면 인접 행렬은 n × n 크기이다.', True, '노드마다 행 · 열 하나.'),
 ('방향이 없는 그래프의 인접 행렬은 대칭이다.', True, 'u − v 이면 [u][v] 와 [v][u] 가 모두 1.'),
 ('방향 그래프의 인접 행렬도 항상 대칭이다.', False, 'u → v 만 있으면 [u][v] 만 1.'),
 ('인접 리스트는 노드마다 인접한 노드의 목록을 저장한다.', True, ''),
 ('간선이 적은 그래프에서는 인접 행렬이 인접 리스트보다 공간을 덜 쓴다.', False, '인접 행렬은 간선 수와 상관없이 n² 칸. 간선이 적으면 리스트가 유리.'),
 ('가중치 그래프의 인접 행렬은 1 대신 가중치를 적는다.', True, 'weighted graph.'),
], src('grep')),
OX('신장 트리 · MST', 15, '신장 트리와 최소 신장 트리 (MST) 에 대한 설명이다.', [
 ('신장 트리는 그래프의 모든 노드를 포함하는 트리인 부분 그래프이다.', True, 'spanning = 모든 노드에 뻗어 있음.'),
 ('노드가 |V| 개인 그래프의 신장 트리는 간선이 |V| − 1 개이다.', True, '트리이므로.'),
 ('한 그래프의 신장 트리는 하나뿐이다.', False, '수업의 A ~ F 그래프는 121 개.'),
 ('MST 는 간선 비용의 합이 최소인 신장 트리이다.', True, ''),
 ('MST 는 항상 하나뿐이다.', False, '수업 예제 (a ~ i) 는 비용 37 인 MST 가 2개 (b − c 또는 a − h).'),
 ('MST 가 여러 개이면 비용의 합은 MST 마다 다를 수 있다.', False, '모두 최소 비용이므로 합은 같다.'),
], src('st', 'mstp', 'ex')),
OX('MST 의 성질', 20, 'MST 의 성질 3가지에 대한 설명이다.', [
 ('MST 에서 간선 하나를 삭제해도 모든 노드는 여전히 연결되어 있다.', False, '트리에서 간선 하나를 삭제하면 두 개의 서브트리로 나뉜다 (트리의 성질).'),
 ('MST 에 새 간선을 하나 넣으면 그 간선을 포함한 사이클이 생긴다.', True, '트리의 성질.'),
 ('컷은 노드를 두 무리로 나눌 때 두 무리를 잇는 간선의 집합이다.', True, 'cut.'),
 ('컷 특성: 컷에서 비용이 최소인 간선을 포함하는 MST 가 존재한다.', True, 'cut property.'),
 ('컷에서 비용이 최대인 간선은 항상 MST 에 포함된다.', False, '컷 특성은 컷의 <b>최소</b> 간선을 포함하는 MST 가 존재한다는 것이다.'),
 ('사이클 특성: 사이클에서 비용이 최대인 간선 (하나뿐일 때) 은 MST 에 포함되지 않는다.', True, 'cycle property.'),
 ('간선 비용이 c − d 7, d − f 14, c − f 4 인 사이클 c − d − f 에서 MST 에 포함되지 않는 간선은 c − d 이다.', False, '사이클에서 비용이 최대인 간선 d − f (14) 가 MST 에 포함되지 않는다.'),
 ('Prim 은 사이클 특성, Kruskal 은 컷 특성을 근거로 한다.', False, '반대 — Prim 은 컷 특성, Kruskal 은 사이클 특성.'),
], src('p1', 'cut', 'cutpf', 'cyc')),
OX('Prim', 20, 'Prim 알고리즘과 다음 코드 (cost[v], E[v], F[v], min heap Q) 에 대한 설명이다.' + pre(PRIM_CODE), [
 ('Prim 은 F 와 V − F 사이 컷의 최소 간선을 하나씩 추가한다.', True, 'F = 지금까지 연결한 노드.'),
 ('cost[v] 는 V − F 의 노드 v 와 F 를 잇는 간선 중 최소 비용이다.', True, '없으면 ∞.'),
 ('E[v] 는 v 와 F 를 잇는 최소 간선의 비용이다.', False, '비용은 cost[v]. E[v] 는 그 최소 간선의 F 쪽 끝 노드 — 꺼낼 때 (E[v], v) 를 T 에 추가.'),
 ('Q.delete_min() 은 cost 가 가장 큰 노드를 꺼낸다.', False, '가장 작은 노드 (min heap 의 root).'),
 ('v 를 꺼낸 뒤 F[w] == False 이고 cost(v, w) &lt; cost[w] 이면 cost[w] 를 바꾸고 decrease_key 한다.', True, 'E[w] = v 도 함께.'),
 ('Prim 의 수행시간은 O((m + n) log n) 이다.', True, 'delete_min n 번 + decrease_key 최대 m 번, 각 O(log n).'),
 ('Prim 은 시작 노드에 따라 MST 비용의 합이 달라진다.', False, '고르는 순서 · 간선은 달라질 수 있어도 합은 최소로 같다.'),
], src('prim', 'pkey', 'pcode', 'ptime')),
OX('Kruskal', 15, 'Kruskal 알고리즘과 union-find 에 대한 설명이다. 문장의 "아래 그래프" 는 다음 그래프이다.' + FIG_W, [
 ('간선을 비용의 내림차순으로 정렬한다.', False, '오름차순 (non-decreasing order) — 작은 간선부터 본다.'),
 ('사이클을 만드는 간선은 건너뛴다.', True, '사이클 특성.'),
 ('진행 중의 T 는 항상 하나의 트리이다.', False, '여러 트리 — 포레스트 (forest). 마지막에 하나가 된다.'),
 ('find(u) != find(v) 이면 u, v 는 서로 다른 트리에 있으므로 간선을 추가한다.', True, ''),
 ('|T| == n 이 되면 반복을 멈춘다.', False, '노드 n 개의 MST 간선은 n − 1 개 — |T| == n − 1 이면 멈춘다.'),
 ('아래 그래프에서 처음으로 건너뛰는 간선은 g − i (6) 이다.', True, 'g − h, c − i, f − g, c − f, a − b 추가 뒤 g − i 는 i − c − f − g 사이클.'),
 ('Kruskal 의 수행시간은 정렬이 지배하여 O(m log m) 이다.', True, 'union · find 는 O(log n), n ≪ m.'),
], src('kr', 'kps', 'forest', 'ktr', 'ktime')),
]
P_('graph-0', 'G. 그래프 — 기초 OX', '기초', '13주차 1차시 후반 ~ 14주차 2차시 — 그래프 기본 · 표현 · 신장 트리 · MST 성질 · Prim · Kruskal', G0)

# ════════════════ graph-1a 기본 1회 — 수업 값 · 수업 기호 ════════════════
A1 = adj(G1)
G1A = [
dict(type='table', lv='하', unit='인접 · 차수', pts=8,
 q='<p>다음 그래프에서 각 노드의 인접 노드와 차수를 쓰시오.</p>' + fig(P1, G1, show_w=False, maxw=80, title='13-1 graph'),
 head=['노드', '인접 노드', '차수'], rows=[[v, LST([w for w, _ in A1[v]]), NB(len(A1[v]))] for v in '123456'],
 exp='차수 = 붙어 있는 간선 수. 합 2 + 3 + 2 + 3 + 3 + 1 = 14 = 2 × 간선 7개 (간선 하나가 차수 2 를 만든다).', src=src('gdef')),
dict(type='table', lv='하', unit='인접 행렬', pts=6,
 q='<p>다음 그래프의 인접 행렬에서 노드 2 와 노드 4 의 행을 쓰시오. (열 순서 1, 2, 3, 4, 5, 6)</p>' + fig(P1, G1, show_w=False, maxw=80, title='13-1 graph'), head=['행', '값'],
 rows=[[r, Bk(' '.join('1' if any(w == c for w, _ in A1[r]) else '0' for c in '123456'), ''.join('1' if any(w == c for w, _ in A1[r]) else '0' for c in '123456'), ', '.join('1' if any(w == c for w, _ in A1[r]) else '0' for c in '123456'))] for r in '24'],
 exp='노드 2 는 1, 3, 5 와 인접 → 1 0 1 0 1 0. 노드 4 는 3, 5, 6 → 0 0 1 0 1 1. 방향이 없으므로 행렬은 대칭.', src=src('grep')),
dict(type='table', lv='하', unit='신장 트리', pts=6,
 q='<p>다음 그래프 (노드 A ~ F) 에서 간선 집합이 신장 트리이면 O, 아니면 X 를 쓰시오.</p>' + fig(PS, GS, maxw=70, title='A ~ F'),
 head=['간선 집합', '신장 트리?'],
 rows=[['A−B, B−C, D−F, C−F, E−F', OXB(True)], ['A−B, A−D, B−D, C−F, E−F', OXB(False)], ['A−B, B−C, C−F, E−F', OXB(False)]],
 exp='1번: 간선 5개 (= 6 − 1), 모두 연결, 비용 30. 2번: A − B − D 사이클이 있고 C, F 쪽과 끊김. 3번: 간선 4개 — D 가 빠짐.', src=src('st', 'cost')),
dict(type='table', lv='중', unit='컷', pts=8,
 q='<p>다음 그래프에서 노드를 {a, b, h, i, g} 와 {c, d, e, f} 로 나눈다. 각 간선이 이 컷에 속하면 O, 아니면 X 를 쓰고, 컷의 최소 비용을 쓰시오.</p>' + FIG_W,
 head=['항목', '답'], rows=[[es(e), OXB(e in CUT_W)] for e in [('b', 'c'), ('c', 'i'), ('h', 'i'), ('f', 'g'), ('c', 'f')]] + [['컷의 최소 비용', NB(2)]],
 exp='컷 = 양쪽을 잇는 간선 = b − c (8), c − i (2), f − g (2). 최소 비용 2 (c − i, f − g 동점). 컷 특성 → 이 간선을 포함하는 MST 가 존재.', src=src('cut')),
dict(type='table', lv='중', unit='사이클 특성', pts=8,
 q='<p>다음 그래프의 사이클에서 비용이 최대인 간선 (= MST 에 포함되지 않는 간선) 을 쓰시오.</p>' + FIG_W, head=['사이클', '최대 간선'],
 rows=[[c, EB(max(cycle_edges(GW, q), key=lambda e: GW[e]))] for c, q in [('c − d − f', 'cdf'), ('g − h − i', 'ghi'), ('a − b − h', 'abh'), ('d − e − f', 'def')]],
 exp='c − d 7, d − f 14, c − f 4 → d − f. g − h 1, h − i 7, g − i 6 → h − i. a − b 4, b − h 11, a − h 8 → b − h. d − e 9, e − f 10, d − f 14 → d − f 가 최대 (e − f 가 아님!).', src=src('cyc')),
]
assert max(cycle_edges(GW, 'def'), key=lambda e: GW[e]) == ('d', 'f')
PRIM_DESC = '<p>Prim 구현: cost[v] = 아직 꺼내지 않은 노드 v 와, 이미 꺼낸 노드를 잇는 간선 중 최소 비용 (없으면 ∞), E[v] = 그 최소 간선의 반대쪽 끝 (이미 꺼낸 노드). cost 가 가장 작은 노드 v 를 min heap 에서 꺼내고, v 의 이웃 w 중 아직 꺼내지 않았고 cost(v, w) &lt; cost[w] 인 노드의 cost[w] = cost(v, w), E[w] = v 로 바꾼다.</p>'
G1A += [
dict(type='table', lv='중', unit='Prim (컷)', pts=12,
 q='<p>다음 그래프에 a 에서 시작하는 Prim 을 적용한다 (지금까지 연결한 노드와 나머지 노드 사이 컷의 최소 간선을 하나씩 고르는 방식). 2번째 단계의 동점 (b − c, a − h 모두 8) 에서는 b − c 를 고른다. 단계마다 고른 간선과 비용을 쓰시오.</p>' + FIG_W,
 head=['단계', '간선', '비용'], rows=[[str(k + 1), EB(s['e']), NB(GW[s['e']])] for k, s in enumerate(PCUT_W)] + [['합', '', NB(37)]],
 exp=' → '.join(f'{es(s["e"])} ({GW[s["e"]]})' for s in PCUT_W) + ' = 37. a − h 를 고르면 다른 MST (b − c 대신 a − h, 합은 같은 37).', src=src('prim', 'tie')),
dict(type='table', lv='중', unit='Prim 코드 추적', pts=12,
 q=PRIM_DESC + '<p>이 구현을 다음 그래프에 적용한다. 처음에 a 가 꺼내진다고 하고, cost 가 같으면 c 를 먼저 꺼낸다. (1) 꺼내는 노드의 순서를 쓰고 (2) c 를 꺼내고 갱신까지 마친 직후의 cost 와 E 를 쓰시오.</p>' + FIG_W,
 head=['항목', '답'], rows=[['(1) 꺼내는 순서', Bk('a, b, c, i, f, g, h, d, e', 'abcifghde', 'a b c i f g h d e', 'a,b,c,i,f,g,h,d,e')]] +
      [[f'(2) cost[{x}], E[{x}]', Bk(f"{PC_W[2]['cost'][x]}, {PC_W[2]['E'][x]}", f"{PC_W[2]['cost'][x]},{PC_W[2]['E'][x]}", f"{PC_W[2]['cost'][x]} {PC_W[2]['E'][x]}")] for x in 'dfhi'],
 exp='a: b = 4 (a), h = 8 (a). b: c = 8 (b), h 는 11 &gt; 8 이라 그대로. c, h 둘 다 8 → c. c: i = 2, d = 7, f = 4 (모두 E = c). 그 뒤 i (2) → f (4) → g (2) → h (1) → d (7) → e (9).', src=src('pkey', 'pcode')),
dict(type='table', lv='하', unit='Prim 코드', pts=10,
 q='<p>Prim 코드의 빈칸을 채우시오.</p>' + pre(blank(PRIM_CODE, [('    cost[v] = math.inf', '    cost[v] = (가)'), ('    v = Q.delete_min()', '    v = (나)'), ('        T.append((E[v], v))', '        (다)'),
   ('        if F[w] == False and cost(v, w) < cost[w]:', '        if (라):'), ('            E[w] = v', '            (마)')])),
 head=['빈칸', '답'], rows=[['(가)', Bk('math.inf', '∞', 'inf')], ['(나)', Bk('Q.delete_min()')], ['(다)', Bk('T.append((E[v], v))', 'T.append((E[v],v))')],
   ['(라)', Bk('F[w] == False and cost(v, w) < cost[w]', 'F[w]==False and cost(v,w)<cost[w]', 'not F[w] and cost(v, w) < cost[w]')], ['(마)', Bk('E[w] = v', 'E[w]=v')]],
 exp='처음엔 F 와 이어진 간선이 없어 ∞. 꺼낸 v 의 (E[v], v) 가 MST 간선. 아직 F 에 없는 w 의 cost 가 더 싸지면 갱신.', src=src('pcode')),
dict(type='table', lv='중', unit='Kruskal 추적', pts=12,
 q='<p>다음 그래프에 Kruskal 을 적용한다. 정렬 순서 (동점은 아래 순서) 대로 각 간선을 추가하면 O, 건너뛰면 X 를 쓰시오. 멈추는 곳까지만.</p>' + FIG_W,
 head=['간선 (비용)', '추가?'], rows=[[f"{es(s['e'])} ({GW[s['e']]})", OXB(s['add'])] for s in KS_W],
 exp='g − h, c − i, f − g, c − f, a − b 추가 → g − i (i − c − f − g 사이클), h − i (h − g − f − c − i 사이클) 건너뜀 → c − d, b − c 추가 → a − h (a − b − c − f − g − h 사이클) 건너뜀 → d − e 추가 → 8개 = n − 1 → 멈춤. 합 37.', src=src('ktr', 'kcode')),
dict(type='table', lv='하', unit='Kruskal 코드', pts=8,
 q='<p>Kruskal 코드의 빈칸을 채우시오.</p>' + pre(blank(KR_CODE, [('        make-set(v)', '        (가)'), ('        if find(u) != find(v):', '        if (나):'), ('            union(find(u), find(v))', '            (다)'), ('        if |T| == n - 1:', '        if (라):')])),
 head=['빈칸', '답'], rows=[['(가)', Bk('make-set(v)')], ['(나)', Bk('find(u) != find(v)', 'find(u)!=find(v)')], ['(다)', Bk('union(find(u), find(v))', 'union(find(u),find(v))')], ['(라)', Bk('|T| == n - 1', '|T| == n − 1', 'len(T) == n - 1', '|T|==n-1')]],
 exp='노드마다 집합 하나로 시작 → 서로 다른 집합 (트리) 이면 추가하고 합침 → 간선 n − 1 개면 멈춤.', src=src('kcode')),
dict(type='table', lv='하', unit='수행시간', pts=10,
 q='<p>|V| = n, |E| = m 일 때 빈칸을 채우시오.</p>', head=['항목', '수행시간'],
 rows=[['Prim 전체', Bk('O((m + n) log n)', 'O((m+n)log n)', 'O((m+n) log n)')], ['Prim 의 decrease_key 한 번', Bk('O(log n)', 'O(logn)')], ['Kruskal 의 정렬', Bk('O(m log m)', 'O(mlogm)')],
       ['Kruskal 의 make-set 전체', Bk('O(n)')], ['Kruskal 전체', Bk('O(m log m)', 'O(mlogm)')]],
 exp='Prim: delete_min n 번 + decrease_key 최대 m 번, 각 O(log n). Kruskal: make-set O(1) × n, 정렬 O(m log m), find · union O(log n) — n ≪ m 이라 정렬이 지배.', src=src('ptime', 'ktime')),
]
P_('graph-1a', 'G. 그래프 — 기본 1회', '기본', '<b>그래프 · 기본 1회</b> (13주차 1차시 ~ 14주차 2차시)<br>수업 예시 값과 수업 기호 그대로 — 인접 · 차수 · 컷 · 사이클 특성 · Prim (컷 · 코드) · Kruskal · 수행시간', G1A)

# ════════════════ graph-1b 기본 2회 — 새 값 (graph B) ════════════════
AB = adj(GB); NB_ = nodes_of(GB)
GROW = [str(GB[ek(GB, 'G', c)]) if c != 'G' and ek(GB, 'G', c) in GB else '0' for c in NB_]; assert GROW == ['0', '6', '3', '1', '8', '5', '0']
CUT_B = cut_edges(GB, set('ABF'))
G1B = [
dict(type='table', lv='하', unit='차수', pts=10,
 q='<p>다음 가중치 그래프 B 에서 각 노드의 차수와, 차수의 합을 쓰시오.</p>' + FIG_B, head=['노드', '차수'],
 rows=[[v, NB(len(AB[v]))] for v in NB_] + [['합', NB(sum(len(AB[v]) for v in NB_))]],
 exp=', '.join(f'{v} {len(AB[v])}' for v in NB_) + f'. 합 {sum(len(AB[v]) for v in NB_)} = 2 × 간선 {len(GB)}개.', src=src('gdef')),
dict(type='table', lv='하', unit='인접 행렬', pts=8,
 q='<p>그래프 B 의 가중치 인접 행렬에서 노드 G 의 행을 쓰시오. (열 순서 A ~ G, 간선이 없으면 0)</p>', head=['행', '값'],
 rows=[['G', Bk(' '.join(GROW), ', '.join(GROW), ','.join(GROW))]],
 exp='G 는 B (6), C (3), D (1), E (8), F (5) 와 연결 → 0 6 3 1 8 5 0.', src=src('grep')),
dict(type='table', lv='중', unit='컷', pts=12,
 q='<p>그래프 B 의 노드를 {A, B, F} 와 나머지로 나눈다. 컷에 속하는 간선을 비용이 작은 순서로 모두 쓰고, 컷 특성으로 MST 에 들어가는 간선을 쓰시오.</p>',
 head=['항목', '답'], rows=[['컷의 간선', Bk(', '.join(es(e) for e in CUT_B), ', '.join(f'{e[0]}-{e[1]}' for e in CUT_B), ' '.join(''.join(e) for e in CUT_B))], ['MST 에 들어가는 간선', EB(CUT_B[0])]],
 exp='컷 = ' + ', '.join(f'{es(e)} ({GB[e]})' for e in CUT_B) + f'. 최소 {es(CUT_B[0])} ({GB[CUT_B[0]]}) → 컷 특성.', src=src('cut')),
dict(type='table', lv='중', unit='사이클 특성', pts=10,
 q='<p>그래프 B 의 사이클에서 MST 에 포함되지 않는 간선 (최대 비용) 을 쓰시오.</p>', head=['사이클', '간선'],
 rows=[[c, EB(max(cycle_edges(GB, s), key=lambda e: GB[e]))] for c, s in [('C − D − G', 'CDG'), ('A − B − G − F', 'ABGF'), ('E − F − G', 'EFG'), ('D − E − G', 'DEG')]],
 exp='C − D 2, D − G 1, C − G 3 → C − G. A − B 7, B − G 6, G − F 5, F − A 4 → A − B. E − F 10, F − G 5, G − E 8 → E − F. D − E 11, E − G 8, G − D 1 → D − E.', src=src('cyc')),
dict(type='table', lv='중', unit='Prim (컷)', pts=16,
 q='<p>그래프 B 에 A 에서 시작하는 Prim (컷 방식) 을 적용한다. 단계마다 고른 간선과 비용을 쓰시오.</p>', head=['단계', '간선', '비용'],
 rows=[[str(k + 1), EB(s['e']), NB(GB[s['e']])] for k, s in enumerate(prim_cut(GB, 'A'))] + [['합', '', NB(CB_)]],
 exp=' → '.join(f'{es(s["e"])} ({GB[s["e"]]})' for s in prim_cut(GB, 'A')) + f' = {CB_}.', src=src('prim')),
dict(type='table', lv='중', unit='Prim 코드 추적', pts=18,
 q='<p>아래 Prim 코드를 그래프 B 에 적용한다 (A 가 먼저 꺼내짐). 노드를 꺼낼 때마다 꺼낸 노드, 그때의 cost (key), 그 뒤 cost 가 바뀐 노드를 쓰시오. (바뀐 노드는 "노드 = 새 cost" 를 이름순으로, 없으면 "없음")</p>' + pre(PRIM_CODE),
 head=['차례', '꺼낸 노드', 'key', '바뀐 노드'],
 rows=[[str(k + 1), Bk(r['v']), KEY(r, k), Bk(', '.join(f'{w} = {c}' for w, c, _ in sorted(r['upd'])) or '없음', ', '.join(f'{w}={c}' for w, c, _ in sorted(r['upd'])) or '-')] for k, r in enumerate(PC_B)],
 exp='<br>'.join(f"{r['v']} (key {KS(r, k)}) → " + (', '.join(f'cost[{w}] = {c}, E[{w}] = {p}' for w, c, p in r['upd']) or '바뀜 없음') for k, r in enumerate(PC_B)) + f'<br>MST 합 {CB_}.', src=src('pkey', 'pcode')),
dict(type='table', lv='중', unit='Kruskal 추적', pts=18,
 q='<p>그래프 B 에 Kruskal 을 적용한다. 비용 순서대로 각 간선을 추가하면 O, 건너뛰면 X 를 쓰고, 처리한 뒤 C 가 속한 집합을 쓰시오. 멈추는 곳까지만.</p>',
 head=['간선 (비용)', '추가?', 'C 의 집합'],
 rows=[[f"{es(s['e'])} ({GB[s['e']]})", OXB(s['add']), LST([y for y in NB_ if s['comp'][y] == s['comp']['C']])] for s in KS_B],
 exp=' → '.join(f'{es(s["e"])} {"추가" if s["add"] else "건너뜀"}' for s in KS_B) + '. C − G 는 C − D − G, A − B 는 A − F − G − B 사이클이라 건너뜀. 간선 6개 = n − 1 에서 멈춤 (B − C, E − F, D − E 는 보지 않음).', src=src('ktr', 'forest')),
dict(type='short', lv='하', unit='MST', pts=8, q='<p>그래프 B 의 MST 비용의 합을 쓰시오.</p>', show=str(CB_), alt=[],
 exp=f'Prim, Kruskal 모두 {CB_} (MST 가 하나뿐: ' + ', '.join(es(e) for e in MB_[0]) + ').', src=src('mstp')),
]
P_('graph-1b', 'G. 그래프 — 기본 2회', '기본', '<b>그래프 · 기본 2회</b> (13주차 1차시 ~ 14주차 2차시)<br>새 그래프 — 차수 · 가중치 인접 행렬 · 컷 · 사이클 특성 · Prim (컷 · 코드 추적) · Kruskal (집합 추적)', G1B)

# ════════════════ graph-1c 기본 3회 — 새 값 + 기호 바꿈 ════════════════
PRIM_C = '''for each node x:
    d[x] = math.inf
    par[x] = None
    done[x] = False
mst = []
pq = Heap(V, d)
while pq is not empty:
    x = pq.delete_min()
    done[x] = True
    if par[x] != None:
        mst.append((par[x], x))
    for each edge (x, y) incident to x:
        if done[y] == False and w(x, y) < d[y]:
            d[y] = w(x, y)
            pq.decrease_key(y, d[y])
            par[y] = x
return mst'''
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
AC = adj(GC); NC_ = nodes_of(GC)
G1C = [
dict(type='table', lv='중', unit='Prim 코드 (기호 바꿈)', pts=14,
 q='<p>다음은 Prim 알고리즘 코드이다. 각 이름이 나타내는 것을 쓰시오.</p>' + pre(PRIM_C), head=['이름', '나타내는 것'],
 rows=[['d[x]', Bk('x 와 이미 꺼낸 노드를 잇는 간선의 최소 비용')], ['par[x]', Bk('그 최소 간선의 반대쪽 끝 (이미 꺼낸 노드)')], ['done[x]', Bk('x 를 이미 꺼냈는지 (MST 에 들어갔는지)')], ['mst', Bk('MST 에 넣은 간선 목록')], ['w(x, y)', Bk('간선 (x, y) 의 비용')], ['pq', Bk('d 값 기준 min heap')], ['y', Bk('x 와 인접한 노드')]],
 exp='d = cost (F 와 잇는 최소 비용), par = E (그 간선의 F 쪽 끝), done = F (꺼냈는지), mst = T. 역할로 읽으면 같은 코드.', src=src('pcode')),
dict(type='table', lv='중', unit='Prim 추적', pts=16,
 q='<p>다음 Prim 코드를 그래프 C 에 적용한다 (1 이 먼저 꺼내짐). 차례마다 꺼낸 노드 x 와 그때의 d[x], par[x] 를 쓰시오.</p>' + pre(PRIM_C) + FIG_C,
 head=['차례', 'x', 'd[x]', 'par[x]'], rows=[[str(k + 1), Bk(r['v']), KEY(r, k), Bk(r['E'][r['v']] or 'None', '없음', '-')] for k, r in enumerate(PC_C)],
 exp='<br>'.join(f"{r['v']} (d = {KS(r, k)}, par = {r['E'][r['v']]}) → " + (', '.join(f'd[{w}] = {c} (par {p})' for w, c, p in r['upd']) or '바뀜 없음') for k, r in enumerate(PC_C)) + f'<br>d[2] 는 12 → 11 → 7 → 6 으로 세 번 줄어든다 (decrease_key). 합 {CC_}.', src=src('pcode', 'pkey')),
dict(type='table', lv='중', unit='Kruskal 코드 (기호 바꿈)', pts=10,
 q='<p>다음은 Kruskal 알고리즘 코드이다. 각 이름이 하는 일 (나타내는 것) 을 쓰시오.</p>' + pre(KR_C), head=['이름', '하는 일'],
 rows=[['init(x)', Bk('x 하나만 든 집합 (트리) 을 만든다')], ['root(a)', Bk('a 가 속한 집합의 대표를 찾는다')], ['merge', Bk('두 집합을 하나로 합친다')], ['R', Bk('MST 에 넣은 간선 목록')], ['len(V) - 1', Bk('MST 의 간선 수 (노드 수 − 1)')]],
 exp='init = make-set, root = find, merge = union. 같은 root 면 같은 트리 → 사이클.', src=src('kcode')),
dict(type='table', lv='중', unit='Kruskal 추적', pts=18,
 q='<p>그래프 C 에 위 Kruskal 코드를 적용한다. 각 간선을 R 에 넣으면 O, 아니면 X 를 쓰고, 그 뒤 노드 2 가 속한 집합을 쓰시오. 멈추는 곳까지만.</p>',
 head=['간선 (비용)', '넣음?', '2 의 집합'],
 rows=[[f"{es(s['e'])} ({GC[s['e']]})", OXB(s['add']), LST([y for y in NC_ if s['comp'][y] == s['comp']['2']])] for s in KS_C],
 exp=' → '.join(f'{es(s["e"])} {"O" if s["add"] else "X"}' for s in KS_C) + '. 2 − 6 은 2 − 4 − 6 사이클 (root 같음). 7개 = 8 − 1 에서 멈춤.', src=src('ktr', 'kcode')),
dict(type='table', lv='중', unit='컷 특성 증명', pts=12,
 q='<p>컷 특성의 증명 (귀류법) 빈칸을 채우시오. (e = 컷에서 비용이 최소인 간선)</p><p>가정: e 를 포함하는 MST 는 (가). → e 를 포함하지 않는 MST 하나를 T 라 하자.<br>(1) T 는 신장 트리이므로 컷의 간선 e′ 을 포함한다.<br>(2) cost(e) (나) cost(e′)<br>(3) T′ = (T − {e′}) ∪ {e} 도 신장 트리이다.<br>(4) cost(T′) = cost(T) − cost(e′) + cost(e) (다) cost(T)<br>모순: T 보다 비용이 작은 신장 트리 T′ 이 존재 ↔ T 는 (라).</p>',
 head=['빈칸', '답'], rows=[['(가)', Bk('존재하지 않는다', '없다')], ['(나)', Bk('<', '&lt;')], ['(다)', Bk('<', '&lt;')], ['(라)', Bk('MST', 'MST 이다', '최소 신장 트리')]],
 exp='결론 ("포함하는 MST 가 존재") 을 부정. e 가 컷의 최소라 cost(e) &lt; cost(e′) → 바꿔 넣은 T′ 이 더 싸다 → T 가 MST 라는 것과 모순.', src=src('cutpf')),
dict(type='table', lv='중', unit='사이클 특성', pts=10,
 q='<p>그래프 C 의 사이클에서 MST 에 포함되지 않는 간선을 쓰시오.</p>', head=['사이클', '간선'],
 rows=[[c, EB(max(cycle_edges(GC, s), key=lambda e: GC[e]))] for c, s in [('2 − 4 − 6', '246'), ('1 − 2 − 3', '123'), ('6 − 7 − 8', '678'), ('3 − 4 − 5', '345')]],
 exp='2 − 4 6, 4 − 6 3, 6 − 2 7 → 2 − 6. 1 − 2 12, 2 − 3 11, 3 − 1 5 → 1 − 2. 6 − 7 9, 7 − 8 4, 8 − 6 16 → 6 − 8. 3 − 4 15, 4 − 5 13, 5 − 3 8 → 3 − 4.', src=src('cyc')),
dict(type='short', lv='하', unit='MST', pts=8, q='<p>그래프 C 의 MST 비용의 합을 쓰시오.</p>', show=str(CC_), alt=[],
 exp=', '.join(f'{es(e)} {GC[e]}' for e in MC_[0]) + f' → {CC_}.', src=src('mstp')),
dict(type='table', lv='하', unit='수행시간', pts=12,
 q='<p>노드 수를 N, 간선 수를 M 이라 할 때 빈칸을 채우시오.</p>', head=['항목', '수행시간'],
 rows=[['pq.delete_min() 한 번', Bk('O(log N)', 'O(logN)')], ['Prim 전체', Bk('O((M + N) log N)', 'O((M+N)log N)', 'O((M+N) log N)')], ['sort E', Bk('O(M log M)', 'O(MlogM)')], ['Kruskal 전체', Bk('O(M log M)', 'O(MlogM)')]],
 exp='수업의 n, m 이 N, M 으로 바뀐 것뿐.', src=src('ptime', 'ktime')),
]
P_('graph-1c', 'G. 그래프 — 기본 3회', '기본', '<b>그래프 · 기본 3회</b> (13주차 1차시 ~ 14주차 2차시)<br>새 그래프 + <b>기호를 바꾼</b> 코드 — 역할로 읽기 · Prim · Kruskal 추적 · 컷 특성 증명 빈칸', G1C)

# ════════════════ graph-2 응용 ════════════════
G2 = [
dict(type='table', lv='중', unit='MST 여러 개', pts=12,
 q='<p>다음 그래프 T 의 MST 비용과 MST 의 개수를 쓰고, 각 간선이 <b>모든 MST</b> 에 있으면 "모두", 일부에만 있으면 "일부", 어느 MST 에도 없으면 "없음" 을 쓰시오.</p>' + fig(PT, GT, maxw=80, title='graph T'),
 head=['항목', '답'], rows=[['MST 비용', NB(CT_)], ['MST 개수', NB(len(MT_))]] + [[es(e), Bk('모두' if e in ALL_T else ('일부' if e in ANY_T else '없음'))] for e in [('A', 'B'), ('A', 'C'), ('C', 'D'), ('C', 'E')]],
 exp='A − B (1), D − E (1) 는 항상. A, B 와 C 를 잇는 2 (A − C 또는 B − C), C · D 를 잇는 3 (C − D 또는 B − D) 에서 하나씩 → 2 × 2 = 4개, 비용 1 + 1 + 2 + 3 = 7. C − E (4) 는 C − D − E 사이클의 최대.', src=src('st', 'tie', 'cyc')),
dict(type='table', lv='중', unit='시작 노드', pts=12,
 q='<p>다음 그래프 W 에 <b>e 에서 시작</b>하는 Prim (컷 방식) 을 적용한다. 비용이 같으면 간선 이름순으로 고른다 (a − h 가 b − c 보다 먼저). 단계마다 고른 간선을 쓰시오.</p>' + fig(PW, GW, maxw=105, title='graph W'),
 head=['단계', '간선'], rows=[[str(k + 1), EB(s['e'])] for k, s in enumerate(PCUT_E)],
 exp=' → '.join(f'{es(s["e"])} ({GW[s["e"]]})' for s in PCUT_E) + ' = 37. 시작이 달라도 합은 같다 (a 에서 시작할 때와 고른 간선 하나가 다른 MST — b − c 대신 a − h).', src=src('prim', 'tie')),
dict(type='line', lv='중', unit='Prim 버그', pts=10,
 q='<p>Prim 코드를 옮겨 적다 <b>한 줄</b>을 잘못 적었다. 아래 그래프 W 에 a 부터 돌리자 이미 꺼낸 노드 a 의 E[a] 가 b 로 바뀌었다. 잘못 적은 줄을 고르시오.</p>' + fig(PW, GW, maxw=105, title='graph W'),
 code='\n' + PRIM_CODE.replace('        if F[w] == False and cost(v, w) < cost[w]:', '        if cost(v, w) < cost[w]:'), answer=[13],
 exp='13번 줄에서 F[w] == False 검사가 빠졌다. a 는 cost[a] = ∞ 인 채로 먼저 꺼내지므로, b 를 꺼낼 때 간선 b − a 를 보면 cost(b, a) = 4 &lt; cost[a] = ∞ → 이미 F 에 있는 a 의 cost, E 가 바뀐다. 꺼낸 노드 (F) 는 다시 갱신하면 안 된다.', src=src('pcode')),
dict(type='line', lv='중', unit='Kruskal 버그', pts=10,
 q='<p>Kruskal 코드에서 <b>한 줄</b>을 잘못 적었다. 아래 그래프 W 에 돌리자 첫 간선 g − h 부터 하나도 추가되지 않았다. 잘못 적은 줄을 고르시오.</p>' + fig(PW, GW, maxw=105, title='graph W'),
 code='\n' + KR_CODE.replace('        if find(u) != find(v):', '        if find(u) == find(v):'), answer=[7],
 exp='처음에는 모든 노드가 다른 집합이라 find(u) == find(v) 가 항상 거짓 → 아무것도 추가 안 됨. 다른 집합 (!=) 일 때 추가해야 사이클이 생기지 않는다.', src=src('kcode')),
dict(type='table', lv='상', unit='포레스트', pts=16,
 q='<p>연결되지 않은 그래프 F 에 Kruskal 을 적용한다 (동점은 간선 이름순). 각 간선을 추가하면 O, 건너뛰면 X 를 쓰고, 끝났을 때의 트리 개수와 간선 수를 쓰시오.</p>' + fig(PF, GF, maxw=90, title='graph F'),
 head=['항목', '답'], rows=[[f'{es(s["e"])} ({GF[s["e"]]})', OXB(s['add'])] for s in KS_F] + [['트리 개수', NB(2)], ['간선 수', NB(5)]],
 exp='|T| 가 n − 1 = 6 에 닿지 않으므로 간선을 끝까지 본다. {A, B, C, D} 에 3개, {E, F, G} 에 2개 → 트리 2개 (forest), 간선 5개. 각 조각의 MST.', src=src('forest', 'kps')),
dict(type='table', lv='상', unit='가중치 변경', pts=14,
 q='<p>아래 그래프 W 에서 a − h 의 비용이 8 에서 <b>3</b> 으로 바뀌었다. 새 MST 의 비용과, 원래 MST (a − b, b − c, …) 에서 빠지는 간선을 쓰시오.</p>' + fig(PW, GW, maxw=105, title='graph W'),
 head=['항목', '답'], rows=[['새 MST 비용', NB(CH_)], ['빠지는 간선', EB(('b', 'c'))]],
 exp='a − h 를 넣으면 사이클 a − b − c − f − g − h − a (4, 8, 4, 2, 1, 3) 가 생긴다. 사이클 특성 → 최대 b − c (8) 가 빠진다. 37 − 8 + 3 = 32.', src=src('cyc', 'p1')),
dict(type='table', lv='중', unit='MST 판정', pts=14,
 q='<p>아래 그래프 W (MST 2개, 비용 37) 에서 각 간선이 모든 MST 에 있으면 "모두", 일부에만 있으면 "일부", 어느 MST 에도 없으면 "없음" 을 쓰시오.</p>' + fig(PW, GW, maxw=105, title='graph W'),
 head=['간선', '답'], rows=[[es(e), Bk({'모든 MST': '모두', '일부 MST': '일부', '어느 MST 에도 없음': '없음'}[k])] for e, k in EDGE_EVERY.items()],
 exp='MST 2개는 b − c 와 a − h 만 다르다 (동점 8). g − h, c − i 는 둘 다에 있다. d − f (14) 는 c − d − f 의, h − i (7) 는 g − h − i 의 최대 → 어느 MST 에도 없음.', src=src('ex', 'tie', 'cyc')),
dict(type='table', lv='중', unit='Kruskal 검사 수', pts=12,
 q='<p>아래 그래프 W 에서 Kruskal 이 멈출 때까지 find 로 검사한 간선 수, 건너뛴 간선 수, 한 번도 보지 않은 간선 수를 쓰시오.</p>' + fig(PW, GW, maxw=105, title='graph W'),
 head=['항목', '답'], rows=[['검사한 간선', NB(len(KS_W))], ['건너뛴 간선', NB(sum(not s['add'] for s in KS_W))], ['보지 않은 간선', NB(len(GW) - len(KS_W))]],
 exp='d − e 에서 8개가 되어 멈춤 → 11개 검사 (8개 추가, g − i · h − i · a − h 3개 건너뜀). e − f, b − h, d − f 3개는 보지 않음.', src=src('ktr')),
]
P_('graph-2', 'G. 그래프 — 응용', '응용', '<b>그래프 · 응용</b> (13주차 1차시 ~ 14주차 2차시)<br>MST 가 여러 개인 그래프 · 다른 시작 노드 · 버그 찾기 · 포레스트 · 가중치 변경 · MST 판정', G2)

# ════════════════ graph-3 심화 ════════════════
PCD = prim_code(GB, 'D')
G3 = [
dict(type='essay', lv='상', unit='컷 특성 증명', pts=20,
 q='<p>컷 특성 "컷에서 비용이 최소인 간선 e 를 포함하는 MST 가 존재한다" 를 귀류법으로 증명하시오. (e 는 컷의 유일한 최소 간선이라 하자)</p>',
 model='가정: e 를 포함하는 MST 는 존재하지 않는다 (결론 부정). → e 를 포함하지 않는 MST 하나를 T 라 하자.<br>(1) T 는 신장 트리이므로 컷의 두 쪽을 잇는 간선을 하나 포함한다 → e′.<br>(2) e 는 컷의 최소 → cost(e) &lt; cost(e′).<br>(3) T′ = (T − {e′}) ∪ {e} 도 신장 트리.<br>(4) cost(T′) = cost(T) − cost(e′) + cost(e) &lt; cost(T).<br>모순: T 보다 싼 신장 트리 T′ 이 존재 ↔ T 는 MST. → 가정이 틀렸다 → e 를 포함하는 MST 가 존재한다.',
 rubric=[['결론 부정 가정과 T 잡기', 4], ['T 가 컷의 간선 e′ 을 포함', 4], ['cost(e) < cost(e′)', 3], ['T′ = (T − e′) ∪ e 와 비용 비교', 6], ['모순 → 결론', 3]], src=src('cutpf')),
dict(type='essay', lv='상', unit='사이클 특성 증명', pts=15,
 q='<p>사이클 특성 "사이클 C 에서 비용이 최대인 간선 e (유일) 는 MST 에 포함되지 않는다" 를 귀류법으로 증명하시오.</p>',
 model='가정: e 를 포함하는 MST T 가 존재한다.<br>(1) T 에서 e 를 빼면 두 서브트리 A, B 로 나뉜다 (트리의 성질).<br>(2) C 는 사이클이므로 C 에는 A 와 B 를 잇는 e 말고 다른 간선 e′ 이 있다.<br>(3) e 가 C 의 최대 → cost(e′) &lt; cost(e).<br>(4) T′ = (T − {e}) ∪ {e′} 도 신장 트리, cost(T′) = cost(T) − cost(e) + cost(e′) &lt; cost(T).<br>모순 → e 는 MST 에 포함되지 않는다.',
 rubric=[['가정 (e 를 포함하는 MST T)', 3], ['e 를 빼면 A, B 로 나뉨', 3], ['사이클이라 다른 연결 간선 e′ 존재', 4], ['T′ 의 비용이 더 작음', 3], ['모순 → 결론', 2]], src=src('cyc', 'kcyc')),
dict(type='essay', lv='상', unit='Prim 정당성', pts=12,
 q='<p>Prim 이 매 단계 고르는 간선이 MST 에 들어가도 되는 이유를 컷 특성으로 설명하시오.</p>',
 model='매 단계 F (지금까지 연결한 노드) 와 V − F 로 나누면 하나의 컷이 된다. Prim 은 이 컷에서 비용이 최소인 간선을 고른다 → 컷 특성에 의해 그 간선을 포함하는 MST 가 존재한다. 이것을 n − 1 번 반복하므로 결과는 MST.',
 rubric=[['F 와 V − F 가 컷', 4], ['그 컷의 최소 간선을 고름', 4], ['컷 특성 → 포함하는 MST 존재 · 반복', 4]], src=src('pf', 'prim')),
dict(type='essay', lv='상', unit='Kruskal 정당성', pts=10,
 q='<p>Kruskal 이 건너뛰는 간선은 MST 에 필요 없는 이유를 사이클 특성으로 설명하시오.</p>',
 model='간선을 비용 오름차순으로 보므로, 건너뛰는 간선 e 의 두 끝은 이미 더 싼 (또는 같은) 간선들로 연결되어 있다 → e 를 넣으면 사이클이 생기고 e 는 그 사이클에서 비용이 최대이다 → 사이클 특성에 의해 MST 에 없어도 된다.',
 rubric=[['두 끝이 이미 연결 → 사이클', 4], ['오름차순이라 e 가 그 사이클의 최대', 4], ['사이클 특성 적용', 2]], src=src('kcyc', 'kps')),
dict(type='table', lv='상', unit='Prim 전체 추적', pts=23,
 q='<p>그래프 B 에 아래 Prim 코드를 적용한다. 이번에는 <b>D 가 먼저 꺼내진다</b>. 차례마다 꺼낸 노드, key, 그 뒤 바뀐 cost 를 쓰시오. (바뀐 노드는 "노드 = 새 cost" 를 이름순으로, 없으면 "없음")</p>' + FIG_B + pre(PRIM_CODE),
 head=['차례', '꺼낸 노드', 'key', '바뀐 노드'],
 rows=[[str(k + 1), Bk(r['v']), KEY(r, k), Bk(', '.join(f'{w} = {c}' for w, c, _ in sorted(r['upd'])) or '없음', ', '.join(f'{w}={c}' for w, c, _ in sorted(r['upd'])) or '-')] for k, r in enumerate(PCD)],
 exp='<br>'.join(f"{r['v']} (key {KS(r, k)}) → " + (', '.join(f'cost[{w}] = {c}, E[{w}] = {p}' for w, c, p in r['upd']) or '바뀜 없음') for k, r in enumerate(PCD)) + f'<br>A 에서 시작할 때와 꺼내는 순서는 달라도 MST 와 합 {CB_} 은 같다.', src=src('pcode')),
dict(type='essay', lv='상', unit='동점', pts=10,
 q='<p>어떤 그래프의 사이클 a − b − c − i − h − a 의 간선 비용이 a − b 4, b − c 8, c − i 2, i − h 7, h − a 8 이다. 비용 8 인 간선이 b − c, a − h 두 개 있다. 이 사이클에 사이클 특성을 그대로 적용해 "b − c 는 MST 에 없다" 고 말할 수 있는지 판단하고 이유를 쓰시오.</p>',
 model='말할 수 없다. 최대가 하나뿐일 때만 "포함되지 않는다" 가 성립한다. 동점이면 "그 간선을 쓰지 않는 MST 가 존재한다" 까지만 말할 수 있다 — 실제로 예제의 MST 2개 중 하나는 b − c 를, 다른 하나는 a − h 를 쓴다.',
 rubric=[['말할 수 없다', 3], ['최대가 유일할 때만 성립', 4], ['MST 2개 (b − c / a − h) 근거', 3]], src=src('cyc', 'tie')),
dict(type='table', lv='상', unit='수행시간 비교', pts=10,
 q='<p>|V| = n 인 연결 그래프에서 간선 수 m 이 아래와 같을 때 Prim (O((m + n) log n)) 과 Kruskal (O(m log m)) 의 수행시간을 n 만으로 쓰시오.</p>',
 head=['m', 'Prim', 'Kruskal'],
 rows=[['n − 1 (트리)', Bk('O(n log n)', 'O(nlogn)'), Bk('O(n log n)', 'O(nlogn)')], ['n² 에 가까움', Bk('O(n² log n)', 'O(n^2 log n)', 'O(n²logn)'), Bk('O(n² log n)', 'O(n^2 log n)', 'O(n²logn)')]],
 exp='m = n − 1: (2n − 1) log n → O(n log n), (n − 1) log (n − 1) → O(n log n). m ≈ n²: (n² + n) log n → O(n² log n), n² log n² = 2 n² log n → O(n² log n). 차수가 같다.', src=src('ptime', 'ktime')),
]
P_('graph-3', 'G. 그래프 — 심화', '심화', '<b>그래프 · 심화</b> (13주차 1차시 ~ 14주차 2차시)<br>컷 · 사이클 특성 증명 서술 · Prim · Kruskal 정당성 · 다른 시작의 전체 추적 · 동점 · 수행시간 비교', G3)
