# 그래프 · MST 개념노트 — A4 인쇄판 (build_greedy.py · build_backtracking.py 와 같은 표현법 · 구조: 영문 용어 + 용어 표기 쪽, problem / input / output / example)
# 범위: 13주차 1차시 후반 ~ 14주차 2차시 (그래프 기본 · 표현 · spanning tree · MST 성질 3가지 · Prim · Kruskal) — 기말 범위 끝
import html as H, json, sys, os, heapq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapgen import *
from itertools import combinations
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'algorithm/lecture/chapter/graph.html')
S_ = lambda *xs: '{' + ', '.join(xs) + '}'          # set 표기 (f-string 안에서 중괄호 실수 방지)

# ═════════ 검증 ═════════
# 13주차 1차시 graph (1 ~ 6)
G1 = [(1, 2), (1, 5), (2, 3), (2, 5), (3, 4), (4, 5), (4, 6)]
ADJ1 = {v: sorted([b for a, b in G1 if a == v] + [a for a, b in G1 if b == v]) for v in range(1, 7)}
DEG1 = {v: len(ADJ1[v]) for v in ADJ1}
assert DEG1 == {1: 2, 2: 3, 3: 2, 4: 3, 5: 3, 6: 1} and max(DEG1.values()) == 3

def connected(nodes, edges):
    nodes = list(nodes); seen = {nodes[0]}; st = [nodes[0]]
    while st:
        x = st.pop()
        for a, b in edges:
            for p, q in ((a, b), (b, a)):
                if p == x and q not in seen: seen.add(q); st.append(q)
    return len(seen) == len(nodes)
def spanning_trees(nodes, W):
    """edge n − 1 개를 골라 연결되면 (= cycle 없음) spanning tree"""
    return [c for c in combinations(sorted(W), len(nodes) - 1) if connected(nodes, c)]

# 13주차 2차시 작은 graph (A ~ F)
GS = {('A', 'B'): 3, ('B', 'C'): 5, ('A', 'D'): 1, ('B', 'D'): 6, ('C', 'D'): 7, ('A', 'E'): 5, ('D', 'E'): 1, ('D', 'F'): 11, ('C', 'F'): 9, ('E', 'F'): 2}
PS = {'A': (50, 40), 'B': (180, 40), 'C': (310, 40), 'D': (180, 150), 'E': (50, 260), 'F': (310, 260)}
STS = spanning_trees('ABCDEF', GS); assert len(STS) == 121
COSTS = sorted(sum(GS[e] for e in t) for t in STS); assert COSTS[0] == 12 and COSTS.count(12) == 1 and COSTS[-1] == 34
ORANGE = [('A', 'B'), ('B', 'C'), ('D', 'F'), ('C', 'F'), ('E', 'F')]; BLUE = [('A', 'D'), ('B', 'D'), ('C', 'D'), ('D', 'E'), ('D', 'F')]
MSTS = [('A', 'B'), ('B', 'C'), ('A', 'D'), ('D', 'E'), ('E', 'F')]
assert sum(GS[e] for e in ORANGE) == 30 and sum(GS[e] for e in BLUE) == 26 and sum(GS[e] for e in MSTS) == 12
assert all(tuple(sorted(t)) in {tuple(sorted(s)) for s in STS} for t in (ORANGE, BLUE, MSTS))
ST_EX = [[('A', 'B'), ('B', 'C'), ('A', 'D'), ('A', 'E'), ('D', 'F')], [('A', 'B'), ('C', 'D'), ('A', 'E'), ('D', 'E'), ('E', 'F')], [('B', 'D'), ('A', 'E'), ('D', 'F'), ('C', 'F'), ('E', 'F')]]
assert all(tuple(sorted(t)) in {tuple(sorted(s)) for s in STS} for t in ST_EX)
NOT_CYC = [('A', 'B'), ('A', 'D'), ('B', 'D'), ('C', 'F'), ('E', 'F')]; NOT_D = [('A', 'B'), ('B', 'C'), ('C', 'F'), ('E', 'F')]
assert not connected('ABCDEF', NOT_CYC) and not connected('ABCDEF', NOT_D)

# 예제 graph (a ~ i, edge 14개)
GW = {('a', 'b'): 4, ('a', 'h'): 8, ('b', 'c'): 8, ('b', 'h'): 11, ('c', 'i'): 2, ('c', 'd'): 7, ('c', 'f'): 4,
      ('d', 'f'): 14, ('d', 'e'): 9, ('e', 'f'): 10, ('h', 'i'): 7, ('g', 'i'): 6, ('g', 'h'): 1, ('f', 'g'): 2}
def ek(a, b): return (a, b) if (a, b) in GW else (b, a)
NODES = 'abcdefghi'
ADJ = {v: [] for v in NODES}
for (a, b), w in GW.items(): ADJ[a].append((b, w)); ADJ[b].append((a, w))
STW = spanning_trees(NODES, GW); assert len(STW) == 662
CW = [sum(GW[e] for e in t) for t in STW]; assert min(CW) == 37 and max(CW) == 71
MST1 = [ek(*e) for e in [('a', 'b'), ('b', 'c'), ('c', 'i'), ('c', 'f'), ('f', 'g'), ('g', 'h'), ('c', 'd'), ('d', 'e')]]
MST2 = [e for e in MST1 if e != ('b', 'c')] + [('a', 'h')]
assert sorted(t for t, c in zip(STW, CW) if c == 37) == sorted([tuple(sorted(MST1)), tuple(sorted(MST2))])
# cut_1
CUT_A = set('abhig'); CUT1 = sorted(e for e in GW if (e[0] in CUT_A) != (e[1] in CUT_A))
assert CUT1 == [('b', 'c'), ('c', 'i'), ('f', 'g')]
# cycle property 표 — 최대 edge 가 MST 두 개 모두에 없는지
CYC = [('c − d − f − c', 'cdf'), ('d − e − f − d', 'def'), ('a − b − h − a', 'abh'), ('g − h − i − g', 'ghi'), ('c − f − g − i − c', 'cfgi'), ('b − c − i − h − b', 'bcih')]
def cyc_edges(seq):
    s = list(seq) + [seq[0]]; return [ek(s[k], s[k + 1]) for k in range(len(seq))]
CYC_ROWS = []
for name, seq in CYC:
    order = {'cdf': 'cdf', 'def': 'def', 'abh': 'abh', 'ghi': 'ghi', 'cfgi': 'cfgi', 'bcih': 'bcih'}[seq]
    es = cyc_edges(order); mx = max(GW[e] for e in es); top = [e for e in es if GW[e] == mx]
    assert len(top) == 1 and top[0] not in MST1 and top[0] not in MST2
    CYC_ROWS.append([name, ', '.join(f'{a} − {b} {GW[(a, b)]}' for a, b in es), f'{top[0][0]} − {top[0][1]} ({mx})', '없음'])
TIE = cyc_edges('abcih'); assert sorted(GW[e] for e in TIE)[-2:] == [8, 8]

# Prim — 13주차 2차시 방식 (S = 지금까지 연결한 node, cut 의 min edge, 동점은 b − c / 다른 경우 a − h)
def prim_steps(tie):
    S = ['a']; out = []
    while len(S) < 9:
        cut = sorted((GW[e], e) for e in GW if (e[0] in S) != (e[1] in S))
        m = cut[0][0]; cand = [e for w, e in cut if w == m]
        e = tie if tie in cand else cand[0]
        out.append((list(S), cut, e)); S.append(e[1] if e[0] in S else e[0])
    return out, S
PR1, ORD1 = prim_steps(('b', 'c')); PR2, ORD2 = prim_steps(('a', 'h'))
assert [s[2] for s in PR1] == MST1 and ''.join(ORD1) == 'abcifghde'
assert sorted(s[2] for s in PR2) == sorted(MST2) and ''.join(ORD2) == 'abhgfcide'
assert [len([w for w, e in s[1] if w == min(x for x, _ in s[1])]) for s in PR1].count(2) == 1   # 동점은 2단계 한 번뿐

# Prim — 14주차 1차시 코드 (cost[v], E[v], min heap)
INF = float('inf')
def prim_code():
    cost = {v: INF for v in NODES}; E = {v: None for v in NODES}; F = {v: False for v in NODES}; T = []; rows = []
    for k in range(9):
        Q = [v for v in NODES if not F[v]]
        if k == 0: v = 'a'                                    # 수업: 처음에 a 가 뽑혔다고 가정
        else:
            m = min(cost[x] for x in Q); cand = [x for x in Q if cost[x] == m]
            v = 'c' if set('ch') <= set(cand) else cand[0]   # 수업: c, h 둘 다 8 → 위에 있는 c
        key = cost[v]; F[v] = True; add = None
        if E[v] is not None: add = (E[v], v); T.append(add)
        upd = []
        for w, wt in sorted(ADJ[v]):
            if not F[w] and wt < cost[w]: cost[w] = wt; E[w] = v; upd.append(w)
        heap = sorted([x for x in NODES if not F[x]], key=lambda x: (cost[x], x))
        rows.append(dict(v=v, key=key, add=add, upd=[(w, cost[w], E[w]) for w in upd], heap=[(x, cost[x]) for x in heap], T=list(T)))
    return rows
PC = prim_code()
assert ''.join(r['v'] for r in PC) == 'abcifghde' and sum(GW[ek(*r['add'])] for r in PC if r['add']) == 37 and len(PC[-1]['T']) == 8
assert PC[1]['upd'] == [('c', 8, 'b')] and PC[3]['upd'] == [('g', 6, 'i'), ('h', 7, 'i')] and PC[6]['upd'] == []

# Kruskal — 14주차 2차시 (교수님 순서: 동점은 수업에서 본 순서)
KORD = [('g', 'h'), ('c', 'i'), ('f', 'g'), ('c', 'f'), ('a', 'b'), ('g', 'i'), ('h', 'i'), ('c', 'd'), ('b', 'c'), ('a', 'h'), ('d', 'e'), ('e', 'f'), ('b', 'h'), ('d', 'f')]
KORD = [ek(*e) for e in KORD]; assert sorted(KORD) == sorted(GW) and [GW[e] for e in KORD] == sorted(GW.values())
SAY = {('g', 'h'): ('h', 'g'), ('f', 'g'): ('g', 'f'), ('g', 'i'): ('i', 'g'), ('h', 'i'): ('h', 'i')}   # 수업에서 부른 이름 (u, v)
uv = lambda e: SAY.get(e, e)
def kruskal():
    comp = {v: v for v in NODES}; T = []; steps = []
    for e in KORD:
        u, v = uv(e); fu, fv = comp[u], comp[v]
        before = dict(comp)
        if fu != fv:
            T.append(e)
            for x in NODES:
                if comp[x] == fv: comp[x] = fu
        steps.append(dict(e=e, add=fu != fv, before=before, comp=dict(comp), T=list(T)))
        if len(T) == 8: break
    return steps
KS = kruskal()
def sets(comp):
    roots = []; out = []
    for x in NODES:
        if comp[x] not in roots:
            roots.append(comp[x]); out.append(S_(*[y for y in NODES if comp[y] == comp[x]]))
    return out
def setof(comp, x): return S_(*[y for y in NODES if comp[y] == comp[x]])
assert [s['add'] for s in KS] == [True, True, True, True, True, False, False, True, True, False, True]
assert sorted(KS[-1]['T']) == sorted(MST1) and len(KS) == 11 and [len(sets(s['comp'])) for s in KS] == [8, 7, 6, 5, 4, 4, 4, 3, 2, 2, 1]
KCYC = {('g', 'i'): 'i − c − f − g − i', ('h', 'i'): 'h − g − f − c − i − h', ('a', 'h'): 'a − b − c − f − g − h − a'}
for e, c in KCYC.items():   # skip 한 edge 가 그 cycle 의 최대인지
    seq = [x for x in c.split(' − ')][:-1]; es = cyc_edges(seq)
    assert e in es and max(GW[x] for x in es) == GW[e]

# ═════════ 그림 (검정 · 노랑 선택 · 빨강 cycle/모순) ═════════
LY = '#FFF1A8'   # 연한 노랑 = 같은 tree 범위 (Kruskal)
def gfig(P, E, W, Hh, *, bold=(), pick=(), red=(), dash=(), yel=(), hull=(), fs=15, wfs=14, r=15, maxw=None, title='', extra='', arrows=False, wpos=None, cap=None):
    """P: node → (x, y) · E: edge → weight (None = 숫자 안 씀)
    bold = 굵은 검정 (고른 edge) · pick = 노랑 밑칠 + 굵게 (이번에 고름) · red = 빨간 점선 (cycle → skip / 제거)
    dash = 검정 점선 · yel = 노랑 node · hull = 연한 노랑 범위로 묶을 edge (같은 tree)"""
    st = f' style="max-width:{maxw}mm;display:block;margin:0 auto"' if maxw else ''
    o = [f'<svg viewBox="0 0 {W} {Hh}" role="img"{st}><title>{title}</title>']
    if arrows: o.append('<defs><marker id="gar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#000"/></marker></defs>')
    o.append(extra)
    hn = set()
    for (a, b) in hull:
        (x1, y1), (x2, y2) = P[a], P[b]; hn |= {a, b}
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{LY}" stroke-width="{r * 2.6}" stroke-linecap="round"/>')
    for x in hn: o.append(f'<circle cx="{P[x][0]}" cy="{P[x][1]}" r="{r * 1.3}" fill="{LY}"/>')
    for (a, b) in pick:
        (x1, y1), (x2, y2) = P[a], P[b]
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="{r * .9}" stroke-linecap="round"/>')
    for (a, b), w in E.items():
        (x1, y1), (x2, y2) = P[a], P[b]; e = (a, b)
        if e in red: s = f'stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 4"'
        elif e in bold or e in pick: s = 'stroke="#000" stroke-width="3.6"'
        elif e in dash: s = 'stroke="#000" stroke-width="1.5" stroke-dasharray="5 4"'
        else: s = 'stroke="#000" stroke-width="1.2"'
        if arrows:   # node 원 바깥에서 끝나게
            dx, dy = x2 - x1, y2 - y1; L = (dx * dx + dy * dy) ** .5
            x1, y1, x2, y2 = x1 + dx / L * r, y1 + dy / L * r, x2 - dx / L * (r + 2), y2 - dy / L * (r + 2)
            s += ' marker-end="url(#gar)"'
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {s}/>')
    for (a, b), w in E.items():
        if w is None: continue
        (x1, y1), (x2, y2) = P[a], P[b]
        t = (wpos or {}).get((a, b), .5); mx, my = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        col = RED if (a, b) in red else '#000'; bw = wfs * (.62 * len(str(w)) + .5)
        o.append(f'<rect x="{mx - bw / 2:.1f}" y="{my - wfs * .62:.1f}" width="{bw:.1f}" height="{wfs * 1.2:.1f}" fill="#fff"/><text x="{mx:.1f}" y="{my + wfs * .36:.1f}" font-size="{wfs}" font-weight="700" text-anchor="middle" fill="{col}">{w}</text>')
    for v, (x, y) in P.items():
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YEL if v in yel else "#fff"}" stroke="#000" stroke-width="1.6"/><text x="{x}" y="{y + fs * .36:.1f}" font-size="{fs}" font-weight="800" text-anchor="middle">{v}</text>')
    if cap: o.append(f'<text x="{W / 2}" y="{Hh - 6}" font-size="{wfs}" font-weight="700" text-anchor="middle">{cap}</text>')
    o.append('</svg>'); return ''.join(o)

# a ~ i 배치 (13-2 판서와 같은 모양, 절반 폭에서 글자 8pt 이상 되게 줄임)
PW = {k: (round(28 + (x - 50) * .64), round(26 + (y - 50) * .64)) for k, (x, y) in
      {'a': (50, 170), 'b': (160, 50), 'c': (330, 50), 'd': (500, 50), 'e': (610, 170), 'f': (500, 290), 'g': (330, 290), 'h': (160, 290), 'i': (250, 170)}.items()}
WW, WH = 418, 206
def gw(**k): return gfig(PW, GW, WW, WH, **k)
def gw_cap(**k): return gfig(PW, GW, WW, WH + 24, **k)
# 13-1 graph (1 ~ 6)
P1 = {1: (40, 34), 2: (150, 34), 3: (260, 34), 5: (150, 130), 4: (260, 130), 6: (370, 130)}
E1 = {e: None for e in G1}
def g1(**k): return gfig(P1, E1, 410, 164, fs=17, r=17, **k)
# 작은 graph (A ~ F) — 1/3 폭이라 글자를 키움
def gs(edges=None, **k):
    E = {e: GS[e] for e in GS} if edges is None else {e: GS[e] for e in edges}
    return gfig(PS, E, 360, 300, fs=21, wfs=20, r=19, **k)
def gs_sel(sel, red=(), wt=True, **k):
    E = {e: (GS[e] if wt else None) for e in GS}
    return gfig(PS, E, 360, 300, fs=21, wfs=20, r=19, bold=sel, red=red, **k)

def fig_tree_forest():
    PT = {1: (40, 30), 2: (130, 30), 3: (220, 30), 4: (90, 110), 5: (180, 110)}
    t = gfig(PT, {(1, 2): None, (2, 3): None, (1, 4): None, (2, 5): None}, 260, 140, fs=17, r=17, maxw=58, title='tree')
    f = gfig(PT, {(1, 2): None, (1, 4): None, (3, 5): None}, 260, 140, fs=17, r=17, maxw=58, title='forest')
    return t, f

def fig_cutproof(step):
    """A, B 두 무리 + cut edge 4개. step 0 = T (e′ 사용), 1 = T′ (e′ 빼고 e 넣음)"""
    P = {'a1': (70, 52), 'a2': (175, 78), 'a3': (80, 150), 'a4': (180, 182), 'b1': (380, 52), 'b2': (480, 96), 'b3': (390, 150), 'b4': (485, 186)}
    tin = [('a1', 'a2'), ('a1', 'a3'), ('a3', 'a4'), ('b1', 'b2'), ('b1', 'b3'), ('b3', 'b4')]
    cut = [('a2', 'b1'), ('a2', 'b3'), ('a4', 'b3'), ('a4', 'b4')]
    o = ['<svg viewBox="0 0 560 250" role="img" style="max-width:82mm;display:block;margin:0 auto"><title>cut property 증명</title>',
         '<ellipse cx="128" cy="117" rx="108" ry="100" fill="none" stroke="#000" stroke-width="1.4"/><ellipse cx="432" cy="117" rx="108" ry="100" fill="none" stroke="#000" stroke-width="1.4"/>',
         '<text x="14" y="30" font-size="22" font-weight="800">A</text><text x="532" y="30" font-size="22" font-weight="800">B</text>']
    use = ('a2', 'b1') if step == 0 else ('a4', 'b4')
    if step == 1: o.append(f'<line x1="{P["a4"][0]}" y1="{P["a4"][1]}" x2="{P["b4"][0]}" y2="{P["b4"][1]}" stroke="{YEL}" stroke-width="13" stroke-linecap="round"/>')
    for a, b in tin + cut:
        (x1, y1), (x2, y2) = P[a], P[b]
        s = 'stroke="#000" stroke-width="3.4"' if (a, b) in tin or (a, b) == use else 'stroke="#000" stroke-width="1.5" stroke-dasharray="6 4"'
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {s}/>')
    for k, (x, y) in P.items(): o.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#fff" stroke="#000" stroke-width="1.6"/>')
    o.append('<text x="278" y="44" font-size="21" font-weight="800" text-anchor="middle">e′</text><text x="282" y="240" font-size="21" font-weight="800" text-anchor="middle">e (minimum)</text>')
    o.append('</svg>'); return ''.join(o)

def fig_cycproof(step):
    """T 에서 e (cycle C 의 최대) 를 빼면 A, B 로 나뉨 → C 의 다른 crossing edge e′ 로 다시 이음"""
    P = {'a1': (70, 52), 'a2': (175, 78), 'a3': (80, 150), 'a4': (180, 182), 'b1': (380, 52), 'b2': (480, 96), 'b3': (390, 150), 'b4': (485, 186)}
    tin = [('a1', 'a2'), ('a1', 'a3'), ('a3', 'a4'), ('b1', 'b2'), ('b1', 'b3'), ('b3', 'b4')]
    e, e2 = ('a4', 'b4'), ('a2', 'b1')
    C = [e, ('b3', 'b4'), ('b1', 'b3'), e2, ('a1', 'a2'), ('a1', 'a3'), ('a3', 'a4')]
    o = ['<svg viewBox="0 0 560 250" role="img" style="max-width:82mm;display:block;margin:0 auto"><title>cycle property 증명</title>',
         '<ellipse cx="128" cy="117" rx="108" ry="100" fill="none" stroke="#000" stroke-width="1.4" stroke-dasharray="3 3"/><ellipse cx="432" cy="117" rx="108" ry="100" fill="none" stroke="#000" stroke-width="1.4" stroke-dasharray="3 3"/>',
         '<text x="14" y="30" font-size="22" font-weight="800">A</text><text x="532" y="30" font-size="22" font-weight="800">B</text>']
    for a, b in C:   # cycle C = 노랑 밑칠
        (x1, y1), (x2, y2) = P[a], P[b]; o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="12" stroke-linecap="round"/>')
    use = e if step == 0 else e2; drop = e2 if step == 0 else e
    for a, b in tin + [use]:
        (x1, y1), (x2, y2) = P[a], P[b]; o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="3.4"/>')
    (x1, y1), (x2, y2) = P[drop[0]], P[drop[1]]
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.5" stroke-dasharray="6 4"/>')
    for k, (x, y) in P.items(): o.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#fff" stroke="#000" stroke-width="1.6"/>')
    o.append('<text x="278" y="44" font-size="21" font-weight="800" text-anchor="middle">e′</text><text x="282" y="240" font-size="21" font-weight="800" text-anchor="middle">e (C 의 maximum)</text>')
    o.append('</svg>'); return ''.join(o)

def fig_fvf(after=False):
    """14-1 판서 그림: F (p, q, r) 와 V − F, 네모 = cost[v]"""
    P = {'p': (52, 52), 'q': (62, 122), 'r': (70, 192), 'A': (232, 42), 'B': (222, 116), 'E': (262, 196), 'C': (334, 100), 'D': (404, 62), 'G': (398, 172)}
    E = {('p', 'A'): 4, ('q', 'A'): 5, ('p', 'B'): 3, ('q', 'B'): 2, ('r', 'B'): 5, ('r', 'E'): 3,
         ('A', 'B'): 3, ('B', 'C'): 4, ('A', 'C'): None, ('C', 'D'): None, ('C', 'E'): None, ('C', 'G'): None, ('D', 'G'): None}
    wpos = {('p', 'A'): .55, ('q', 'A'): .62, ('p', 'B'): .42, ('q', 'B'): .5, ('r', 'B'): .62, ('r', 'E'): .5}
    cost = {'A': '4', 'B': '2', 'C': '∞', 'D': '∞', 'E': '3', 'G': '∞'}
    if after: cost.update(A='3', C='4'); cost.pop('B')
    ex = ['<ellipse cx="62" cy="122" rx="50" ry="102" fill="none" stroke="#000" stroke-width="1.6"/>',
          '<ellipse cx="318" cy="120" rx="118" ry="104" fill="none" stroke="#000" stroke-width="1.4" stroke-dasharray="5 4"/>',
          '<line x1="150" y1="14" x2="150" y2="232" stroke="#000" stroke-width="1.4" stroke-dasharray="2 4"/>',
          '<text x="150" y="250" font-size="14" font-weight="700" text-anchor="middle">cut</text>',
          '<text x="18" y="250" font-size="16" font-weight="800">F</text><text x="398" y="250" font-size="16" font-weight="800">V − F</text>']
    o = gfig(P, E, 450, 258, fs=15, wfs=15, r=14, bold=([('q', 'B')] if after else []), pick=([('q', 'B')] if after else []), yel=(['p', 'q', 'r', 'B'] if after else ['p', 'q', 'r']),
             extra=''.join(ex), wpos=wpos, title='F 와 V − F')
    box = []
    for v, c in cost.items():
        x, y = P[v]; hlc = after and v in ('A', 'C')
        box.append(f'<rect x="{x + 13}" y="{y - 30}" width="22" height="20" fill="{YEL if hlc else "#fff"}" stroke="#000" stroke-width="1.3"/><text x="{x + 24}" y="{y - 15}" font-size="14" font-weight="800" text-anchor="middle">{c}</text>')
    return o.replace('</svg>', ''.join(box) + '</svg>')

def fig_choice():
    """Prim 동점 갈림 — leaf 하나 = 완성된 spanning tree"""
    o = ['<svg viewBox="0 0 560 196" role="img" style="max-width:110mm;display:block;margin:0 auto"><title>동점 선택 tree</title>']
    N = {'r': (280, 16, '1단계 a − b (4)'), 'l': (140, 96, '2단계 b − c (8)'), 'rr': (420, 96, '2단계 a − h (8)'), 'll': (140, 166, 'leaf : cost 37'), 'rl': (420, 166, 'leaf : cost 37')}
    for a, b in (('r', 'l'), ('r', 'rr'), ('l', 'll'), ('rr', 'rl')):
        o.append(f'<line x1="{N[a][0]}" y1="{N[a][1] + 28}" x2="{N[b][0]}" y2="{N[b][1]}" stroke="#000" stroke-width="1.5"{" stroke-dasharray=\"5 4\"" if b in ("ll", "rl") else ""}/>')
    for k, (x, y, t) in N.items():
        o.append(f'<rect x="{x - 78}" y="{y}" width="156" height="28" fill="{YEL if k in ("ll", "rl") else "#fff"}" stroke="#000" stroke-width="1.5"/><text x="{x}" y="{y + 19}" font-size="15" font-weight="800" text-anchor="middle">{t}</text>')
    o.append('<text x="280" y="146" font-size="16" font-weight="700" text-anchor="middle">(3 ~ 8단계는 동점 없음)</text></svg>'); return ''.join(o)

# ── 그림 모음 ──
FIG_G1 = g1(title='graph 예시')
FIG_DEG = g1(yel=[4], bold=[(3, 4), (4, 5), (4, 6)], title='node 4 의 degree')
FIG_PATH = g1(bold=[(2, 3), (1, 2), (1, 5)], yel=[3, 5], title='path 3 → 2 → 1 → 5')
FIG_CYC = g1(bold=[(2, 3), (2, 5), (4, 5), (3, 4)], yel=[3], title='cycle 3 − 2 − 5 − 4 − 3')
FIG_T, FIG_F = fig_tree_forest()
P3 = {1: (50, 50), 2: (250, 50), 3: (150, 180)}
FIG_DIR = gfig(P3, {(1, 2): 3, (3, 2): 2, (3, 1): 1}, 300, 216, fs=18, wfs=17, r=18, arrows=True, title='방향 가중치 graph')
FIG_ST = [gs_sel(t, wt=False, title=f'spanning tree {k + 1}') for k, t in enumerate(ST_EX)]
FIG_GS = gs(title='graph (A ~ F)')
FIG_GS0 = gfig(PS, {e: None for e in GS}, 360, 300, fs=21, r=19, title='graph (A ~ F)')
FIG_NOT1 = gs_sel(NOT_CYC, red=[('A', 'B'), ('A', 'D'), ('B', 'D')], wt=False, title='cycle 있음')
FIG_NOT1 = gfig(PS, {e: None for e in GS}, 360, 300, fs=21, r=19, bold=[('C', 'F'), ('E', 'F')], red=[('A', 'B'), ('A', 'D'), ('B', 'D')], title='cycle 있음')
FIG_NOT2 = gfig(PS, {e: None for e in GS}, 360, 300, fs=21, r=19, bold=NOT_D, title='D 빠짐')
FIG_OR, FIG_BL, FIG_MS = gs_sel(ORANGE, title='판서 tree 1'), gs_sel(BLUE, title='판서 tree 2'), gs_sel(MSTS, yel=list('ABCDEF'), title='MST')
FIG_GW = gfig(PW, GW, WW, WH, maxw=110, title='예제 graph (a ~ i)')
FIG_M1, FIG_M2 = gw(bold=MST1, title='MST 1'), gw(bold=MST2, title='MST 2')
FIG_DEL = gw(bold=[e for e in MST1 if e != ('c', 'd')], red=[('c', 'd')], yel=list('de'), title='edge 삭제')
FIG_INS = gw(bold=MST1, pick=[('h', 'i')], title='edge 삽입')
FIG_CUT = gw(yel=list(CUT_A), dash=CUT1, title='cut_1')
FIG_PRIM = [gw(yel=S, bold=[st[2] for st in PR1[:k]], dash=[e for _, e in cut], pick=[e], title=f'Prim {k + 1}단계') for k, (S, cut, e) in enumerate(PR1)]
FIG_K0 = gw(title='Kruskal 처음')
def kfig(k):
    s = KS[k]; prevT = KS[k - 1]['T'] if k else []
    return gw(hull=s['T'], bold=prevT, pick=[s['e']] if s['add'] else [], red=[] if s['add'] else [s['e']], title=f'Kruskal {k + 1}')
FIG_K = [kfig(k) for k in range(len(KS))]

def figs2(items):
    """[(그림, 캡션), ...] → 2개씩 한 줄"""
    out = ''
    for k in range(0, len(items), 2):
        out += '<div class="figrow">' + ''.join(f'<figure>{f}<figcaption>{c}</figcaption></figure>' for f, c in items[k:k + 2]) + '</div>'
    return out
def figs3(items):
    return '<div class="figrow" style="grid-template-columns:1fr 1fr 1fr;gap:4mm">' + ''.join(f'<figure>{f}<figcaption>{c}</figcaption></figure>' for f, c in items) + '</div>'

E_, V_, G_, n_, m_ = v('E'), v('V'), v('G'), v('n'), v('m')
ed = lambda e: f'{e[0]} − {e[1]}'
CH = []

# 1 ──────────────────────────────
CH.append(('1', 'Graph', '13주차 1차시', [
 unit('', f'''<dl class="def"><dt>graph</dt><dd>{G_} = ({V_}, {E_})</dd>
 <dt>{V_}</dt><dd>vertex (정점, node) 의 set</dd>
 <dt>{E_}</dt><dd>edge (link) 의 set</dd>
 <dt>example</dt><dd>{V_} = {S_('1', '2', '3', '4', '5', '6')}<br>{E_} = {S_('(1, 2)', '(1, 5)', '(2, 3)', '(2, 5)', '(3, 4)', '(4, 5)', '(4, 6)')} → link 7개</dd></dl>
 <div class="figrow"><figure>{FIG_G1}<figcaption>example graph</figcaption></figure><div><p>{hl(f'{V_} 와 {E_} 만 보면 graph 가 하나로 결정')}된다.<br>node 를 어디에 그리는지는 상관없음 — 어떤 node 가 어떤 node 와 이어지는지만 같으면 같은 graph.{fn('확인 필요', '필기에 판서 graph 그림이 없어서 E 의 생략 (…) 부분을 정해 그렸다 — node 4 의 degree 3, path 3 → 2 → 1 → 5, cycle 3 − 2 − 5 − 4 − 3 이 모두 되도록. 판서와 모양은 다를 수 있다.')}</p></div></div>'''),
 unit('degree', f'''<div class="figrow"><figure>{FIG_DEG}<figcaption>node 4 의 degree = 3</figcaption></figure><div>
 <dl class="def"><dt>node 의 degree</dt><dd>node 에 붙은 edge 의 수<br>= node 에서 바로 갈 수 있는 다른 node 의 수</dd>
 <dt>graph 의 degree</dt><dd>{hl('모든 node 의 degree 중 maximum')}</dd></dl></div></div>
 {table(['node'] + [f'^{k}' for k in range(1, 7)], [['adjacent node'] + [', '.join(map(str, ADJ1[k])) for k in range(1, 7)], ['degree'] + [str(DEG1[k]) for k in range(1, 7)]], ['22%'] + ['13%'] * 6)}
 <p>ex) node 4 의 degree = 3 (3곳으로 갈 수 있음)<br>graph 의 degree = 3 (node 2, 4, 5)</p>'''),
 unit('adjacent (인접)', f'''<p>edge (4, 5) 가 있으면 → {hl('node 4 와 5 는 adjacent')}<br>link 하나를 두고 node 두 개가 맞대고 있으면 adjacent 라고 말함.<br>edge (4, 5) 에 adjacent 한 node 는? → 4, 5 라고 말할 수도 있음{fn('보충', 'node ↔ node 관계는 adjacent (인접), edge ↔ node 관계는 보통 incident (부속 · 접속) 라고 따로 부른다. 교재에서는 "edge (4, 5) 는 node 4, 5 에 incident" 로 나올 수 있다. 14주차 1차시 Prim 코드의 "edge (v, w) incident to v" 가 이 뜻.')}</p>'''),
 unit('path (경로)', f'''<div class="figrow"><figure>{FIG_PATH}<figcaption>path 3 → 2 → 1 → 5</figcaption></figure><div>
 <p>edge 로 이어진 node 를 차례로 거쳐 가는 것<br>ex) 3 → 2 → 1, 3 → 2 → 1 → 5</p>
 <p>3 − 2 − 1 − 2 − 5 처럼 {hl('재방문하면 path 가 아님')}{fn('보충', '교재에 따라 재방문을 허용하는 것을 path 또는 walk (보행) 라 하고, 재방문 없는 것을 simple path (단순 경로) 라고 구분하기도 한다. 이 수업의 path = 재방문 없음.')}</p></div></div>'''),
 unit('cycle (사이클)', f'''<div class="figrow"><figure>{FIG_CYC}<figcaption>cycle 3 − 2 − 5 − 4 − 3</figcaption></figure><div>
 <p>{hl('닫힌 path')} = path 의 시작과 끝이 같은 path (A → … → A)<br>ex) 3 − 2 − 5 − 4 − 3{fn('보충', '이 graph 에는 1 − 2 − 5 − 1 도 cycle. 끝점 말고 중간에는 다시 지나는 node 가 없어야 한다.')}</p></div></div>'''),
 unit('cycle 이 없는 graph 와 tree', f'''<p>판서: cycle 이 존재하지 않는 graph ⇒ tree{fn('보충', '13주차 2차시 시작에 다시 짚으신 내용 — 임의의 graph 를 그리고 어디에 cycle 이 있는지 보여 주심.')}</p>
 <div class="figrow"><figure>{FIG_T}<figcaption>tree — 연결 + cycle 없음</figcaption></figure><figure>{FIG_F}<figcaption>forest — cycle 없지만 끊어짐 (tree 2개)</figcaption></figure></div>
 {table(['문장', '참 / 거짓'], [['tree 는 cycle 이 없는 graph 이다', '참'], ['cycle 이 없는 graph 는 tree 이다', '거짓 — 끊어져 있으면 tree 가 아님 (forest)']], ['55%', '45%'])}
 <p>정확히는 {hl('tree = 연결되어 있고 (connected) cycle 이 없는 graph')}.{fn('보충', '판서의 "cycle 이 없는 graph ⇒ tree" 는 연결된 graph 를 전제로 한 말로 보인다. O/X 로 나오면 연결 조건이 있는지 확인. node n 개인 tree 의 edge 는 항상 n − 1 개 (4장).')}</p>'''),
]))

# 2 ──────────────────────────────
mat = [[str(k)] + ['1' if (k, j) in G1 or (j, k) in G1 else '0' for j in range(1, 7)] for k in range(1, 7)]
assert all(mat[i][j + 1] == mat[j][i + 1] for i in range(6) for j in range(6))
CH.append(('2', 'Graph 표현', '13주차 1차시', [
 unit('adjacency matrix · adjacency list', f'''<p>graph 를 나타내는 법: {hl('행렬')}로 나타내거나 {hl('연결 리스트')}로 나타냄 (1장의 graph)</p>
 <div class="figrow"><div><p><b>adjacency matrix</b> — A[i][j] = 1 이면 i 와 j 사이 edge</p>{table(['^'] + [f'^{k}' for k in range(1, 7)], mat)}</div>
 <div><p><b>adjacency list</b> — node 마다 adjacent node 의 list{fn('보충', 'undirected graph 의 adjacency matrix 는 대칭 (A[i][j] = A[j][i]). 행렬은 공간 n<sup>2</sup> 이지만 "i 와 j 가 adjacent?" 를 O(1) 에 확인. list 는 공간 n + m (m = edge 수) 으로 edge 가 적을 때 유리하고, 한 node 의 이웃을 degree 만큼만 훑으면 된다 (1학기 자료구조).')}</p>{table(['^node', 'list'], [[str(k), ' → '.join(map(str, ADJ1[k]))] for k in range(1, 7)], ['30%', '70%'])}</div></div>'''),
 unit('directed graph · undirected graph', f'''{table(['', 'undirected graph (무방향)', 'directed graph (방향)'], [['edge', 'direction 없음 — (4, 5) = (5, 4)', 'direction 있음 — 1 → 2 와 2 → 1 은 다름'], ['그림', '선', '화살표']], ['16%', '42%', '42%'])}'''),
 unit('weighted graph (가중치 graph)', f'''<p>edge 에 {hl('weight (가중치)')} 가 있는 graph<br>ex) node 1, 2, 3 / 1 → 2, 3 → 2, 3 → 1 이고 weight 가 각각 3, 2, 1{fn('판서 정정', '필기의 "2←3" 은 3 → 2 (3 에서 2 로). 행렬의 A[3][2] = 2 와 맞는다. 가중치 ㅣ그래프 → 가중치 그래프.')}</p>
 <div class="figrow"><figure>{FIG_DIR}<figcaption>directed weighted graph</figcaption></figure><div>{table(['^', '^1', '^2', '^3'], [['1', '1', '3', '0'], ['2', '0', '1', '0'], ['3', '1', '2', '1']])}
 <p>row = 출발, column = 도착<br>A[1][2] = 3, A[3][2] = 2, A[3][1] = 1, edge 가 없으면 0<br>{hl('대각선은 선택하기 나름')} (약속 — 1 이든 0 이든 정하면 됨){fn('보충', 'weight 행렬에서 "edge 없음" 을 0 으로 쓰면 weight 가 0 인 edge 와 구별이 안 되어, 최단 경로 문제에서는 보통 ∞ 로, 대각선은 0 (자기 자신까지 거리 0) 으로 둔다.')}</p></div></div>'''),
]))

# 3 ──────────────────────────────
CH.append(('3', 'Spanning tree · MST', '13주차 2차시', [
 unit('', f'''<dl class="def"><dt>spanning tree</dt><dd>graph 의 {hl('모든 node 를 방문할 수 있도록 edge 가 연결된 tree')} (원래 graph 의 edge 중 일부만 사용)</dd>
 <dt>MST</dt><dd>Minimum Spanning Tree (최소 신장 트리)<br>= spanning tree 중 {hl('cost 가 minimum')} 인 것 = 최소의 cost 로 뻗어 나가는 tree</dd></dl>
 <p>graph 를 input 하면 → spanning tree 를 여러 개 고를 수 있음 → 그중 cost 가 minimum 인 spanning tree 를 찾는 것이 목표 (MST)</p>'''),
 unit('spanning tree example', f'''{figs3([(FIG_GS0, 'graph'), (FIG_ST[0], 'spanning tree 1'), (FIG_ST[1], 'spanning tree 2')])}
 {figs3([(FIG_ST[2], 'spanning tree 3'), (FIG_NOT1, '✕ cycle 있음 (A − B − D)'), (FIG_NOT2, '✕ D 에 못 감')])}
 <p>이 graph 의 spanning tree 는 모두 121 개{fn('보충', 'node 6개를 cycle 없이 모두 잇는 데는 edge 가 항상 5개 (= node 수 − 1). edge 10개 중 5개를 고르는 252 가지 중 모두 연결되는 (= cycle 없는) 121 가지가 spanning tree (코드로 셈). complete graph (모든 쌍이 연결) 이면 n<sup>n − 2</sup> 개까지 늘어나 모두 비교하는 것은 비효율적 → 효율적인 algorithm 이 필요.')} — 이 중 cost 가 minimum 인 것을 찾는 것이 목표.</p>'''),
 unit('weight 와 cost', f'''<p>edge 에는 weight 가 있을 수 있고, {hl('weight 의 합 = 최종 cost')}</p>
 {figs3([(FIG_OR, f'판서 tree 1 : cost {sum(GS[e] for e in ORANGE)}'), (FIG_BL, f'판서 tree 2 : cost {sum(GS[e] for e in BLUE)}'), (FIG_MS, 'MST : cost 12 (보충)')])}
 <p>이렇게 나눈 spanning tree 들 중 weight 합이 가장 작은 것을 찾음 = MST{fn('판서 정정', '"신장그래프를 나누고" → spanning tree. 판서의 D − F (11) 는 두 색이 겹쳐 칠해져 있어 두 tree 모두에 넣었다 (그래야 둘 다 모든 node 가 연결됨).')}{fn('보충', '121 개를 모두 계산하면 cost 12 ~ 34, cost 12 인 것은 하나뿐 (세 번째 그림). 121 개를 다 비교하지 않고 이것을 찾는 방법이 MST algorithm.')}</p>'''),
 unit('MST problem', f'''<dl class="def"><dt>problem</dt><dd>graph 의 MST 구하기</dd>
 <dt>input</dt><dd>{G_} = ({V_}, {E_}) — {hl('undirected graph')} (edge 마다 weight)</dd>
 <dt>output</dt><dd>MST (이 input graph 의 최소 신장 트리)</dd>
 <dt>example</dt><dd>input: 아래 예제 graph (a ~ i)<br>output: cost 37 인 MST</dd></dl>
 <ul class="dot"><li>cost 가 같은 spanning tree (MST) 가 여러 개 존재할 수 있음 → {hl('그중 하나를 output')} 하는 algorithm 에만 집중{fn('보충', 'weight 가 모두 다르면 MST 는 하나뿐.')}</li></ul>
 {table(['어디에 쓰나', 'node', 'edge weight', 'MST 의 뜻'], [['도로 공사', '도시', '도로 공사 cost', '모든 도시를 잇는 가장 싼 도로망'], ['network 망 공사', '건물 · 장비', '케이블 cost', '모든 곳을 잇는 가장 싼 망']], ['20%', '18%', '22%', '40%'])}
 <p>촘촘히 연결하면 좋겠지만 cost 에 한계가 있음 → MST 로 cost 를 minimize 하면서 모든 곳을 연결{fn('판서 정정', '"비용저거" → 비용적인, "ㄴ네트워크" → 네트워크.')}</p>'''),
 unit('앞으로 쓸 예제 graph', f'''<figure>{FIG_GW}<figcaption>node 9개 (a ~ i), edge 14개 — 13주차 2차시 ~ 14주차 2차시 모두 이 graph 로 설명</figcaption></figure>
 {table(['edge'] + [f'^{ed(e)}' for e in KORD[:7]], [['weight'] + [str(GW[e]) for e in KORD[:7]]], ['16%'] + ['12%'] * 7)}
 {table(['edge'] + [f'^{ed(e)}' for e in KORD[7:]], [['weight'] + [str(GW[e]) for e in KORD[7:]]], ['16%'] + ['12%'] * 7)}
 <p>(weight ascending order 로 정리 — Kruskal 에서 이 순서로 봄)</p>'''),
 unit('이 graph 의 MST', f'''{figs2([(FIG_M1, 'MST 1 : b − c (8) 사용'), (FIG_M2, 'MST 2 : a − h (8) 사용')])}
 <p>node 9개 → spanning tree 의 edge 는 항상 8개.<br>{hl('MST 의 cost = 4 + 8 + 2 + 4 + 2 + 1 + 7 + 9 = 37')}<br>cost 37 인 MST 가 2개 — b − c (8) 와 a − h (8) 중 어느 쪽을 쓰느냐만 다름 (cost 가 같은 MST 가 여러 개인 예){fn('보충', '이 graph 의 spanning tree 는 모두 662 개, cost 37 ~ 71 (코드로 셈).')}{fn('판서 정정', '필기의 "4+8+2+3+7+9+21" 은 틀린 식 — 7개 항이고 합이 54. MST 의 edge 8개 합은 4 + 8 + 2 + 4 + 2 + 1 + 7 + 9 = 37.')}</p>'''),
]))

# 4 ──────────────────────────────
CH.append(('4', 'MST 의 성질', '13주차 2차시', [
 unit('', f'''<p>algorithm 을 보려면 MST 가 갖는 성질을 알아야 하고, {hl('그 성질을 이용해서 algorithm 을 설계')}할 수 있음 → MST 의 성질 3가지</p>
 {table(['^No.', '성질', '쓰는 algorithm'], [['1', 'tree 의 성질', '—'], ['2', 'cut property (컷 특성)', 'Prim (5장)'], ['3', 'cycle property (사이클 특성)', 'Kruskal (6장)']], ['10%', '55%', '35%'])}'''),
 unit('성질 1 — tree 의 성질', f'''<p>MST 는 tree 이기 때문에 {hl('tree 의 성질을 그대로 가져감')} (당연){fn('판서 정정', '"edge 가 더 있을 수 있지만 이것보다 더 많을 이유가 없음 (cost 가 늘어나고)" → tree 는 edge 가 정확히 n − 1 개. 하나라도 더 있으면 (삽입 성질대로) cycle 이 생겨 tree 가 아니다. 그 cycle 의 edge 하나를 빼도 모두 연결되어 있으므로 cost 가 양수라면 더 넣을 이유도 없다 (필기의 "cost 가 늘어나고" 가 이 뜻).')}</p>
 {table(['tree 의 성질', '내용'], [['edge 수', 'node n 개 → edge n − 1 개 (예제: 9 → 8)'], ['edge 삭제', '2개의 subtree (부트리) 로 분할'], ['새 edge 삽입', '그 edge 를 포함한 cycle 이 생성']], ['30%', '70%'])}
 {figs2([(FIG_DEL, 'c − d 삭제 → {d, e} 와 나머지로 분할'), (FIG_INS, 'h − i 삽입 → cycle h − i − c − f − g − h')])}
 '''),
 unit('성질 2 — cut property (컷 특성)', f'''<dl class="def"><dt>cut</dt><dd>graph 의 edge 들의 subset (E 의 subset)<br>= node 를 두 무리 A, B 로 나눴을 때 {hl('한쪽 끝은 A, 다른 끝은 B 에 있는 edge 들')}<br>→ cut 의 edge 를 다 지우면 graph 가 2개 이상의 subgraph 로 분할{fn('보충', '필기의 정의 (지우면 분할되는 edge 들) 는 이 결과를 말한 것. "이해가 잘 안 돼" 에 대한 답: 노드를 먼저 두 무리로 나누고, 두 무리를 가로지르는 edge 를 모은 것이 cut.')}</dd></dl>
 <div class="figrow"><figure>{FIG_CUT}<figcaption>노랑 = A {S_(*sorted(CUT_A))}, 흰색 = B, 점선 = cut_1</figcaption></figure><div>
 <p>cut_1 = {S_('(b, c)', '(c, i)', '(g, f)')}<br>weight 8, 2, 2{fn('보충', 'A 와 B 를 가로지르는 edge 는 이 3개뿐 (코드로 확인). c − f 는 c, f 가 둘 다 B 라서 cut 이 아님.')}</p>
 <ul class="dot"><li>spanning tree 는 모든 node 를 연결 → A 쪽과 B 쪽이 최소 1개는 연결돼 있어야 함</li>
 <li>A, B 를 연결하려면 {hl('cut_1 의 edge 중 무조건 1개를 선택')}</li>
 <li>MST 가 목표 → 그중 cost 가 가장 작은 edge 선택 → (c, i){fn('보충', '(c, i) = (g, f) = 2 로 동점. (g, f) 를 골라도 맞다 (MST 두 개 모두 두 edge 를 다 포함).')}</li></ul></div></div>
 <p><b>cut property</b>: {hl('cut 중 cost 가 minimum 인 edge 를 포함하는 MST 는 최소 하나 이상 존재')} → cut 의 minimum edge 를 선택해서 MST 를 만들자{fn('판서 정정', '"왼쪽 서브트리 A" → cut 으로 나뉜 쪽은 tree 가 아니라 node 무리 (subgraph). "지금은 tree 가 아니라 그냥 graph 아니야?" → 맞다. cut 은 원래 graph 에서 정의하고, 성질의 내용이 "그 cut 의 minimum edge 가 MST 에 들어간다" 라서 MST 의 성질이라 부른다.')}</p>'''),
 unit('cut property 증명 — 귀류법', f'''<p>귀류법: 결론을 부정해서 모순을 발견{fn('참고', '귀류법은 그리디 단원 (√2 무리수 증명) 에서 배운 방법.')}</p>
 {figs2([(fig_cutproof(0), 'T : e′ 으로 A, B 를 이음 (점선 4개 = 하나의 cut)'), (fig_cutproof(1), 'T′ = (T − {e′}) ∪ {e} : e′ 을 빼고 e 를 넣음')])}
 {proof('cut 에서 cost 가 minimum 인 edge e 를 포함하는 MST 가 존재한다', [
   ('as', '가정', 'e 를 포함하는 MST 는 존재하지 않는다', '결론을 부정'),
   ('', '(1)', 'MST 를 하나 잡아 T 라 하자 → T 는 e 를 쓰지 않음', '가정'),
   ('', '(2)', 'T 는 A 와 B 를 잇는 cut 의 edge 를 하나 씀 → 그것을 e′ 이라 하자 (e′ ≠ e)', 'spanning tree 는 모든 node 를 이어야 함'),
   ('', '(3)', 'cost(e′) &gt; cost(e)', 'e 는 cut 에서 cost 가 가장 작음'),
   ('', '(4)', 'T′ = (T − {e′}) ∪ {e} → T′ 도 spanning tree', 'A, B 가 다시 e 로 이어짐'),
   ('', '(5)', 'cost(T′) = cost(T) − cost(e′) + cost(e) &lt; cost(T)', '(3)'),
   ('x', '모순', 'T 보다 cost 가 작은 spanning tree T′ 이 있음 ↔ T 는 MST', ''),
   ('ok', '결론', '가정이 틀림 → e 를 포함하는 MST 가 존재', '')])}
 <p>→ 원래 말한 주장이 참{fn('판서 정정', '필기의 (T − {e′}) ∪ {e′} → (T − {e′}) ∪ {e} (빼는 것은 e′, 더하는 것은 e). cost=(T) cost(T′) → cost(T) &gt; cost(T′). "e′ 을 포함하는 MST 가 조건 존재" → "e′ 을 포함하는 MST 가 존재".')}{fn('보충', '정확히 하려면: T 가 cut 의 edge 를 여러 개 쓸 수도 있어서, e′ 은 T 에 e 를 넣었을 때 생기는 cycle 위의 cut edge 를 골라야 T′ 이 반드시 tree 가 된다. 또 (3) 의 &gt; 는 e 가 유일한 minimum 일 때 — 동점이면 cost(T′) ≤ cost(T) → T′ 도 MST 이고 e 를 포함 → 역시 가정과 모순.')}</p>'''),
 unit('성질 3 — cycle property (사이클 특성)', f'''<p><b>cycle property</b>: {hl('임의의 cycle 의 maximum cost edge 는 MST 에 존재할 수 없다')}{fn('보충', 'cycle 안에서 maximum 이 하나뿐일 때 그대로 성립. 동점이면 아래 표의 마지막처럼 "그 edge 를 쓰지 않는 MST 가 존재한다" 까지만 말할 수 있다.')}</p>
 <ul class="dot"><li>spanning tree 는 cycle 을 가질 수 없음 → ex) cycle c − d − f 의 edge 를 전부 쓸 수는 없고 {hl('최소 1개는 빠져야 함')}{fn('판서 정정', '"c d f 사이클 중 무조건 1개 이상은 엣지를 포함해야 함" 은 틀림 — 반대로 cycle 의 edge 를 전부 포함할 수 없다 (최소 1개는 빠짐) 가 맞다. c − d · d − f · c − f 를 하나도 안 쓰는 spanning tree 도 있다 (d 를 d − e 로만 잇는 경우).')}</li>
 <li>cycle property 는 빠질 edge 가 maximum cost edge 라고 알려 줌</li></ul>
 {table(['cycle', 'edge', 'maximum', '^MST 에?'], CYC_ROWS + [['a − b − c − i − h − a', 'a − b 4, b − c 8, c − i 2, h − i 7, a − h 8', 'b − c 8, a − h 8 (동점)', '하나씩']], ['22%', '42%', '22%', '14%'])}
 <p>예제 graph 의 MST 두 개로 확인 — 마지막 cycle 은 maximum 이 동점이라 MST 1, 2 가 각각 하나씩 씀.</p>'''),
 unit('cycle property 증명 — 귀류법', f'''{figs2([(fig_cycproof(0), 'T : e 를 포함 (노랑 = cycle C), e 를 빼면 A, B 로 분할'), (fig_cycproof(1), 'T′ = (T − {e}) ∪ {e′} : e 대신 e′ 을 넣음')])}
 {proof('cycle C 의 maximum cost edge e 는 MST 에 존재할 수 없다', [
   ('as', '가정', 'e 를 포함하는 MST T 가 존재한다', '결론을 부정'),
   ('', '(1)', 'T 에서 e 를 빼면 tree 가 두 덩어리 A, B 로 나뉨', 'tree 의 성질 (edge 삭제 → 2개의 subtree)'),
   ('', '(2)', 'C 는 e 로 A → B 를 건넜으므로, B → A 로 돌아오는 edge e′ 이 C 안에 반드시 있음', 'cycle 은 출발점으로 돌아옴'),
   ('', '(3)', 'w(e′) &lt; w(e)', 'e 가 C 의 maximum'),
   ('', '(4)', 'T′ = (T − {e}) ∪ {e′} → A 와 B 를 다시 이어 spanning tree', ''),
   ('', '(5)', 'cost(T′) = cost(T) − w(e) + w(e′) &lt; cost(T)', '(3)'),
   ('x', '모순', 'T 가 가장 cost 가 작아야 하지만 그렇지 않은 T′ 이 있음', ''),
   ('ok', '결론', '가정이 틀림 → e 는 MST 에 없다', '')])}
 <p>→ 따라서 이 주장은 참{fn('판서 정정', '"귀납법으로 하면" → 귀류법 (가정 → 모순 구조). 귀납법 (induction) 은 n 에 대해 단계적으로 증명하는 다른 방법. "e 대신 e 을 넣어" → e 대신 e′. "MST 가 존재한다고 가정" → 정확히는 "e 를 포함하는 MST T 가 존재한다고 가정". "Krusball" → Kruskal.')}</p>'''),
]))

# 5 ──────────────────────────────
pr_rows = []
for k, (S, cut, e) in enumerate(PR1):
    cs = ', '.join(f'{a}−{b} {w}' for w, (a, b) in cut)
    pick = f'{ed(e)} ({GW[e]})' + (' 동점: a − h' if k == 1 else '')
    pr_rows.append([str(k + 1), S_(*S), cs, pick])
pr2_rows = [[str(k + 1), S_(*S), f'{ed(e)} ({GW[e]})'] for k, (S, cut, e) in enumerate(PR2)]
PRIM_BIG = """
# MST 를 구성하는 edge 를 하나씩 찾는 큰 그림
T = {}                            # MST 를 구성하는 edge (하나씩 넣음)
F = {}                            # 지금까지 고려한 node
while |T| < n - 1:                # edge 가 n − 1 개면 MST 완성
    find min edge (u, v) s.t.     # s.t. = such that (~ 를 만족하는)
        u ∈ F, v ∈ V - F          # 한 끝은 F, 다른 끝은 V − F = cut 의 edge
    T = T ∪ {(u, v)}              # cut 중 cost 가 가장 적은 edge 를 MST 에 포함
    F = F ∪ {v}                   # v 를 F 에 추가
return T                          # MST = G(V, T)"""
PRIM_CODE = """
# Prim — cost[v] 가 minimum 인 node 를 min heap 에서 꺼내 F 에 추가
# 1. 모든 node 초기화
for each node v:
    cost[v] = math.inf            # 무한대 = 아직 F 와 이어지는 edge 없음
    E[v] = None                   # 처음에는 안 정해져 있음
    F[v] = False                  # 고려했으면 True, 아니면 False
# 2. MST 를 구성하는 edge (아직 추가한 것 없음)
T = []
# 3. cost 를 key 로 하는 min heap
Q = Heap(V, cost)
# 4. 써먹을 수 있는 node 가 남았다면
while Q is not empty:
    v = Q.delete_min()            # cost 가 가장 작은 node 를 꺼냄
    F[v] = True                   # 고려했으므로 True
    if E[v] != None:              # 고른 node 반대편에 누가 있다면
        T.append((E[v], v))       # 그 edge 를 MST 에 추가
    for each edge (v, w) incident to v:     # v 에 붙은 edge 를 모두 확인
        if F[w] == False and cost(v, w) < cost[w]:   # 더 싼 edge 가 생겼다면
            cost[w] = cost(v, w)  # cost(v, w) = edge 의 weight
            Q.decrease_key(w, cost[w])      # 작아진 cost 에 맞게 heap 위치 조정
            E[w] = v              # 그 cost 를 만든 edge 의 F 쪽 끝
# 5.
return T"""
fmt = lambda c: '∞' if c == INF else str(int(c))
pc_rows = []
for k, r in enumerate(PC):
    pc_rows.append([str(k + 1), f'{r["v"]} ({fmt(r["key"])})', f'({r["add"][0]}, {r["add"][1]}) {GW[ek(*r["add"])]}' if r['add'] else '— (E = None)',
                    ', '.join(f'{w} → {fmt(c)} ({e})' for w, c, e in r['upd']) or '—', ', '.join(f'{x} {fmt(c)}' for x, c in r['heap']) or '(빔)'])
CH.append(('5', 'Prim algorithm', '13주차 2차시 ~ 14주차 1차시', [
 unit('', f'''<p>{hl('cut property 를 이용')}해서 만든 MST algorithm</p>
 <dl class="def"><dt>F</dt><dd>지금까지 고려한 node 의 set<br>처음에는 빈 set {{ }} 으로 시작해서 node 를 하나씩 추가{fn('보충', 'F = { } 이면 아직 cut 이 없다 (F 쪽 끝이 없음). 실제로는 첫 단계에 시작 node 하나를 F 에 넣고 (예제: a) 그다음부터 cut 의 minimum edge 를 고른다. 13주차 2차시에는 같은 것을 S 라고 불렀다.')}</dd>
 <dt>V − F</dt><dd>아직 F 에 들어가지 않은 나머지 node</dd>
 <dt>cut</dt><dd>F 와 V − F 를 잇는 edge 들</dd></dl>
 <p>매 단계: cut 중 {hl('cost 가 minimum 인 edge 를 추가')}하고, 그 edge 의 V − F 쪽 node 를 F 에 추가 (근거: cut property)</p>'''),
 unit('동작 — 예제 graph (a 에서 시작)', f'''{table(['^step', 'F', 'cut 의 edge (작은 순)', '고른 edge'], pr_rows, ['8%', '24%', '46%', '22%'])}
 <ul class="dot"><li>합 4 + 8 + 2 + 4 + 2 + 1 + 7 + 9 = {hl('37')} = 3장의 MST 1</li>
 <li>2단계: a − h (8), b − c (8) 동점 → 어느 쪽을 골라도 MST (MST 여러 개 가능){fn('판서 정정', '필기 "cup property를 이요한게" → cut property 를 이용한 것, "b i 까지와 따로 분리" → a 하나와 나머지 b ~ i 를 나눈 cut, "가장 비요용이 낮은 친구는 a-b-i" → b − c 를 고른 뒤라면 다음은 c − i (2) 로 i 가 붙음. "4 랑 89ㅅ98 이 안 맞아" 는 해석하지 못했다.')}</li></ul>'''),
 unit('단계별 그림', figs2([(FIG_PRIM[k], f'{k + 1}단계 : {ed(PR1[k][2])} ({GW[PR1[k][2]]})') for k in range(8)]) + '<p>노랑 node = F, 굵은 선 = 이미 고른 edge, 점선 = cut, 노랑 밑칠 = 이번에 고르는 edge</p>'),
 unit('동점에서 갈라지는 선택', f'''<p>동점에서 고르는 edge 에 따라 진행을 tree 로 나눌 수 있고, {hl('마지막에 남은 leaf node 들 = 완성된 spanning tree')} → 모두 cost 37 (minimum) → 그것이 정답{fn('판서 정정', '"역서 최대가 가는 값이 정답" 의 "최대" 는 틀린 표현으로 보인다. Prim 은 매 단계 minimum edge 를 고르고 갈라진 leaf 들은 전부 같은 minimum cost 라 "그중 최대를 고른다" 는 과정이 없다 (추측). 판서가 실제로 "최대" 였다면 확인 필요.')}</p>
 <figure>{fig_choice()}</figure>
 <p><b>2단계에서 a − h 를 고른 경우</b></p>
 {table(['^step', 'F', '고른 edge'], pr2_rows, ['10%', '60%', '30%'])}
 <p>순서 a → b → h → g → f → c → i → d → e, 합 37. 앞과 다른 edge 는 a − h ↔ b − c 하나뿐.</p>'''),
 unit('Prim — 큰 그림 pseudocode', f'''{code('pseudocode', 'Prim (큰 그림)', PRIM_BIG)}
 <dl class="def"><dt>T</dt><dd>MST 를 구성하는 edge (하나씩 집어넣음)</dd>
 <dt>s.t.</dt><dd>such that (~ 를 만족하는){fn('판서 정정', 's.t. 는 "search that" 이 아니라 such that (~ 를 만족하는) 의 약자. "u ㅌ F, V ㅌ V − F" → u ∈ F, v ∈ V − F.')}</dd>
 <dt>|T| = n − 1</dt><dd>MST 완성 (tree 의 성질)</dd>
 <dt>return T</dt><dd>MST = {G_}({V_}, T) — {E_} 대신 찾은 edge set T 를 쓴 graph</dd></dl>'''),
 unit('cost[v] 와 E[v] — cut 의 minimum edge 를 빨리 찾기', f'''<div class="figrow"><figure>{fig_fvf(False)}<figcaption>추가 전 — 네모 = cost[v]</figcaption></figure><figure>{fig_fvf(True)}<figcaption>B 추가 후 — 노랑 네모 = 바뀐 cost</figcaption></figure></div>
 <dl class="def"><dt>cost[v]</dt><dd>V − F 의 node v 와 F 를 직접 잇는 edge 중 {hl('가장 작은 cost')}<br>ex) 4 와 5 로 이어진 node A 의 cost = 4<br>직접 연결돼 있지 않으면 ∞</dd>
 <dt>E[v]</dt><dd>그 cost 를 유발하는 edge 의 반대편 (F 쪽) 끝 점</dd></dl>
 <ul class="dot"><li>매 round: cut 중 cost 가 가장 낮은 edge 추가 = {hl('cost[v] 가 minimum 인 node v 를 F 에 포함')} → (v, E[v]) 를 T 에 추가</li>
 <li>cost[v] 중 minimum 을 빼는 데 가장 좋은 것 = <b>min heap</b> (root 가 항상 minimum)</li>
 <li>B (cost 2) 를 추가하면 새로운 cut 이 생김 → cost 갱신: A 4 → 3, C ∞ → 4{fn('참고', '판서 그림에 node 이름이 없어서 F 쪽 p, q, r, V − F 쪽 A ~ G 로 붙였다. … 은 판서에 weight 가 없던 edge.')}</li></ul>
 {table(['min heap 함수', '하는 일'], [['delete_min', 'cost 가 가장 작은 node (root) 를 빼내고 재정렬'], ['decrease_key', 'cost[v] 가 갱신 (감소) 되면 heap 에 맞게 위치를 바꿔 줌']], ['28%', '72%'])}'''),
 unit('Prim 코드 (pseudocode → python 형태)', f'''{code('python', 'Prim', PRIM_CODE)}
 {table(['변수', '뜻'], [['cost[v]', 'v 와 F 를 잇는 가장 싼 edge 의 weight (처음 ∞)'], ['E[v]', '그 edge 의 F 쪽 끝 node → edge (E[v], v)'], ['F[v]', 'v 를 고려했는지 (set F 를 True / False list 로 표현)'], ['T', 'MST 에 넣은 edge 들'], ['Q', 'cost 를 key 로 하는 min heap → root = cost minimum'], ['cost(v, w)', 'edge (v, w) 의 weight (cost[w] 와 다름)']], ['22%', '78%'])}
 <ul class="dot"><li>Q = Heap(V, cost): cost 를 기준으로 min heap 을 만들어 list 로 저장{fn('판서 정정', '"cost 는 인덱스값" → key (우선순위). heap 에 들어가는 element 는 node v 이고, 정렬 기준이 cost[v]. Q..delete_min() → Q.delete_min().')}</li><li>while Q is not empty: 써먹을 수 있는 node 들이 남았다면{fn('보충', '"while Q is not empty = |T| &lt; n − 1" 은 정확히 같지 않다. heap 에서 node 를 하나씩 빼므로 while 은 n 번 돌고, 첫 node 는 E = None 이라 edge 를 안 넣으므로 끝나면 T 의 edge 는 n − 1 개. 결과는 같다.')}</li><li>예제 기준 처음에는 모든 node 의 cost 가 ∞, E[v] 도 None 에서 시작{fn('보충', '처음에는 cost 가 전부 ∞ 라 첫 delete_min 에서 어느 node 가 나올지 정해져 있지 않다 → 수업은 "a 가 뽑혔다고 가정". 보통은 시작 node 의 cost 를 0 으로 둔다.')}</li></ul>'''),
 unit('코드로 예제 추적', f'''{table(['^while', 'v (cost)', 'T 에 추가', '갱신 w → cost (E)', 'heap Q (while 끝)'], pc_rows, ['9%', '13%', '15%', '33%', '30%'])}
 <ul class="dot"><li>1번째: a 를 꺼냄 → E[a] = None 이라 if 통과 (T 추가 없음) → b 는 ∞ → 4, h 는 ∞ → 8 로 갱신</li>
 <li>2번째: b 의 이웃 h 는 cost(b, h) = 11 ≥ 8 → 갱신 안 함 (E[h] = a 그대로)</li>
 <li>3번째: c, h 둘 다 8 → 위에 있는 c 를 꺼냈다고 봄{fn('보충', 'min heap 에서 동점이면 어느 쪽이 나올지는 heap 구현에 따라 다르다. h 를 먼저 꺼내도 MST cost 는 37.')}</li>
 <li>6번째: g 가 뽑힌 것은 알파벳 순이 아니라 {hl('cost 가 가장 작아서')} (g 2)</li>
 <li>while {hl('n = 9 번')}, T 의 edge 8 개 = n − 1, 합 37{fn('판서 정정', '필기에서 h round (7번째) 가 빠져 있었다. g 를 꺼낸 뒤 h 가 1 이 되므로 다음 delete_min 은 d (7) 가 아니라 h (1). h round 를 빼면 T 의 edge 가 7개, 합 36 이 되어 틀린다.')}</li></ul>'''),
 unit('Prim 수행시간', f'''<p>가정: |{V_}| = {n_}, |{E_}| = {m_}</p>
 {table(['코드', '하는 일', '수행시간'], [
   ['1. 초기화', 'node 마다 cost · E · F 를 지정', f'O({n_})'],
   ['2. T = []', '빈 list', 'O(1)'],
   ['3. Q = Heap(V, cost)', 'make heap', f'O({n_} log {n_}) → O({n_}) 도 가능'],
   ['4. delete_min', f'while 약 {n_} 번 × O(log {n_})', f'O({n_} log {n_})'],
   ['4. decrease_key', f'while + for 합쳐 {m_} 번 × O(log {n_})', f'O({m_} log {n_})'],
   ['4. 나머지', 'F[v] = True, T.append …', '상수 시간'],
   ('tot', ['전체', '', hl(f'O(({m_} + {n_}) log {n_})')])], ['30%', '42%', '28%'])}
 <ul class="dot"><li>make heap: 자료구조 수업에서는 O({n_} log {n_}) 으로 배웠지만 더 잘하는 방법으로 O({n_}) 까지 가능{fn('보충', '아래 level 부터 heapify_down 을 하는 방법 (bottom-up). node 대부분이 아래쪽에 있어 내려갈 거리가 짧아 합이 O(n).')}</li>
 <li>delete_min, decrease_key 는 O(log {n_}){fn('보충', 'delete_min 은 heapify_down 때문 — root 를 빼고 마지막 element 를 root 로 올린 뒤 자식과 비교하며 내림 (heap 높이 log n). decrease_key 는 heapify_up 만 — min heap 에서 값이 작아지면 부모보다 작아질 수는 있어도 자식보다 커지지는 않음.')}{fn('보충', 'while 과 for 를 합친 반복은 정확히는 2m 번 — edge (v, w) 를 양 끝 node 에서 한 번씩 본다. 상수배라 O(m) 은 같다. decrease_key 는 cost 가 실제로 줄 때만 호출 (최대 m 번).')}</li>
 <li>O({n_} log {n_} + {m_} log {n_}) — 1 ~ 3 은 차수가 낮아서 신경 쓰지 않아도 됨</li>
 <li>자식이 2개인 heap 이 아니라 다른 heap 이면 좀 더 줄일 수 있음 (범위 밖){fn('보충', '피보나치 힙 (Fibonacci heap) 이면 O(m + n log n).')}</li></ul>'''),
]))

# 6 ──────────────────────────────
KR_BIG = """
# Kruskal (G = (V, E)) — 큰 그림
# 1. MST 에 포함될 edge 를 선별하여 삽입할 set
MST = {}
# 2. E 의 edge 를 cost 의 ascending order 로 sort
# 3. sort 한 순서대로
for 각 edge e = (u, v):
    if MST ∪ {e} has no cycle:      # cycle 이 안 생기면
        MST = MST ∪ {e}             # e 를 MST 에 추가
    if |MST| == n - 1:              # edge n − 1 개 = MST 완성
        break
# 4.
return MST"""
KR_CODE = """
# Kruskal — union-find 로 cycle 을 확인
def Kruskal(V, E):                  # V, E 는 주어짐
    T = []                          # MST 의 edge 를 하나씩 찾아 넣음
    for each v ∈ V:
        make-set(v)                 # node v 하나로 set 을 만듦
    sort E in non-decreasing order of weights     # edge 를 weight ascending order 로 sort
    for each e = (u, v) in E:       # sort 된 작은 순서대로
        if find(u) != find(v):      # u, v 가 다른 set (tree) 이면 = cycle 안 생김
            T.append(e)
            union(find(u), find(v)) # 두 set (tree) 을 하나로 합침
        if |T| == n - 1:            # 없어도 되지만 더 빨리 끝남
            break
    return T"""
kr_rows = []
for k, s in enumerate(KS):
    e = s['e']; u, w = uv(e)
    kr_rows.append([str(k + 1), f'{u} − {w}', str(GW[e]), '추가' if s['add'] else hl('skip (cycle)'), str(len(s['T'])), str(len(sets(s['comp'])))])
kf_rows = [['처음', 'make-set', '', '', '', ' '.join(sets({x: x for x in NODES}))]]
for k, s in enumerate(KS):
    u, w = uv(s['e'])
    kf_rows.append([str(k + 1), f'({u}, {w})', setof(s['before'], u), setof(s['before'], w), 'T.append, union' if s['add'] else '같음 → skip', ' '.join(sets(s['comp']))])
CH.append(('6', 'Kruskal algorithm', '13주차 2차시 · 14주차 2차시', [
 unit('', f'''<p>{hl('cycle property 를 이용')}해서 만든 MST algorithm (MST 의 마지막 algorithm)</p>
 <ul class="dot"><li>edge 를 cost 기준 ascending order 로 sort</li>
 <li>작은 cost edge 부터 차례대로 선택하다가 → cycle 이 생성되면 → cycle 내의 가장 큰 edge 를 제외</li>
 <li>그런데 {hl('가장 큰 edge 는 방금 집어넣은 edge')} — ascending order 이므로 최근 선택이 cost 가 가장 크고, 그것을 넣어서 cycle 이 만들어졌기 때문 → 방금 넣은 edge 를 제외 (skip)</li>
 <li>모든 node 를 방문할 수 있는 spanning tree 가 되면 더 볼 필요 없음 → MST 완성</li></ul>'''),
 unit('Kruskal — 큰 그림 pseudocode', f'''{code('pseudocode', 'Kruskal (큰 그림)', KR_BIG)}
 <ul class="dot"><li>cost 가 작은 것부터 넣는 것이 좋기 때문에 ascending order → 예제에서는 h − g (1) 부터 차례로 결정</li>
 <li>e 를 넣으면 cycle 이 생기는 경우: 그 cycle 의 나머지 edge 는 모두 e 보다 먼저 (cost 가 같거나 작을 때) 들어간 것 → {hl('e 가 그 cycle 의 maximum')} → cycle property 로 넣지 않음{fn('판서 정정', '필기의 "방금 넣은게 비용이 가장 큰 엣지일거기 때문" 은 추가하는 줄 (MST = MST ∪ {e}) 옆에 적혀 있었지만, 이 설명은 cycle 이 생겨서 넣지 않는 경우의 근거이다.')}</li>
 <li>node n 개 tree 의 edge 는 n − 1 개 → n − 1 개를 골랐으면 이미 spanning tree (예제: 8개)</li></ul>'''),
 unit('forest — tree 9개에서 1개로', f'''<p>코드 기준으로 생각하면: 맨 처음에는 {hl('각각의 node 를 하나의 (sub)tree')} 로 봄</p>
 <dl class="def"><dt>forest</dt><dd>tree 의 set — 처음에는 node 9개 → tree 9개</dd></dl>
 <p>edge 를 하나 추가할 때마다 tree 두 개가 하나로 합쳐져 tree 의 개수가 줄어듦 → {hl('전체가 1개의 tree 가 될 때까지')} edge 를 계속 추가</p>
 {table(['^추가한 edge 수 |MST|', '^tree 의 개수'], [['0', '9'], ['1', '8'], ['k', '9 − k (일반: n − k)'], ['8 (= n − 1)', '1 → 끝']], ['50%', '50%'])}'''),
 unit('동작 — 예제 graph', f'''{table(['^순서', 'edge', '^cost', '판단', '^|MST|', '^tree 수'], kr_rows, ['11%', '18%', '11%', '30%', '14%', '16%'])}
 <ul class="dot"><li>11번째 d − e 에서 |MST| = 8 = n − 1 → break. 남은 e − f (10), b − h (11), d − f (14) 는 보지 않음</li>
 <li>MST = {S_(*[f'{uv(e)[0]} − {uv(e)[1]}' for e in KS[-1]['T']])}<br>cost = 1 + 2 + 2 + 4 + 4 + 7 + 8 + 9 = {hl('37')} (Prim 과 같은 MST 1)</li>
 <li>같은 cost 2 인 c − i 와 g − f, 같은 cost 8 인 b − c 와 a − h 는 {hl('뭘 먼저 추가할지 상관없음')}{fn('보충', '동점은 sort 결과에 놓인 순서대로 볼 뿐이고 정해진 기준은 없다. 어느 쪽을 먼저 봐도 MST 의 cost 합은 같다. 다만 고르는 edge 는 달라질 수 있다 — 8 에서 a − h 를 먼저 보면 a − h 가 들어가고 b − c 가 skip (MST 2). 13주차 2차시 판서는 이 순서였고, 14주차 2차시는 b − c 를 먼저 봤다.')}</li></ul>'''),
 unit('단계별 그림', figs2([(FIG_K0, '처음 : tree 9개')] + [(FIG_K[k], f'{k + 1}. {uv(KS[k]["e"])[0]} − {uv(KS[k]["e"])[1]} ({GW[KS[k]["e"]]}) ' + ('추가' if KS[k]['add'] else 'skip')) for k in range(len(KS))]) + '<p>연한 노랑 범위 = 하나의 tree, 노랑 밑칠 = 이번에 추가, 빨간 점선 = cycle 이 생겨 skip</p>'),
 unit('skip 한 edge 와 cycle', f'''{table(['skip 한 edge', '추가했다면 생기는 cycle', '그 cycle 의 maximum'], [[f'{uv(e)[0]} − {uv(e)[1]}', c, f'{GW[e]} (자기 자신)'] for e, c in KCYC.items()], ['22%', '50%', '28%'])}
 <p>세 경우 모두 skip 한 edge 가 그 cycle 의 maximum → cycle property 대로 MST 에 없음{fn('판서 정정', '13주차 2차시 필기 "i-g 를 넣을 때 사이클이 생김 → i-g 를 버림, i-h 또 사이클 → 스킵" 은 맞다.')}</p>'''),
 unit('수행시간 — 처음 식', f'''<p>|{V_}| = {n_}, |{E_}| = {m_}</p>
 {table(['단계', '하는 일', '수행시간'], [['1', 'MST = { }', 'O(1)'], ['2', f'edge {m_} 개를 ascending order 로 sort (heap sort, merge sort)', f'O({m_} log {m_})'], ['3', f'for 문 {m_} 번 × cycle 확인 한 번에 c', f'O({m_} · c)'], ('tot', ['전체', '', f'O({m_} log {m_} + {m_} · c)'])], ['12%', '58%', '30%'])}
 <p>sort 하는 것이 node {n_} 개가 아니라 {hl(f'edge {m_} 개')} 이므로 O({n_} log {n_}) 이 아니라 O({m_} log {m_}){fn('보충', '"전에 더 줄일 수 있다고 하지 않았나?" — sort 자체는 비교 정렬로 O(m log m) 보다 줄일 수 없다. 기억한 것은 Prim 의 make heap 이 O(n) 이라는 내용으로 보인다 (heap 을 만드는 것만 O(n), 다 꺼내 sort 하면 다시 O(n log n)).')}<br>MST ∪ {{e}} has no cycle 을 확인하는 시간 c 는 다음 코드에서 확인</p>'''),
 unit('Kruskal 코드 — union-find', f'''<p>MST ∪ {{e}} has no cycle 은 자료구조에서 배운 {hl('union-find')} 를 사용 → 최적화해서 cycle 인지 아닌지 파악</p>
 <dl class="def"><dt>union-find</dt><dd>어떤 element 가 어느 set 에 포함되는지 쉽게 알려 주고, 두 set 을 하나로 합칠 때 유용한 자료구조{fn('판서 정정', '필기는 "알고리즘" 이라 했지만 정확히는 서로 겹치지 않는 set 들을 관리하는 자료구조 (disjoint set). make-set · find · union 이 그 연산.')}<br>이용은 하지만 이미 배운 것이라 자세히 다루지 않음</dd></dl>
 {table(['함수', '하는 일'], [['make-set(v)', 'node v 하나로 set 을 하나 만듦'], ['find(x)', 'x 가 속한 set (tree) 을 return' + fn('보충', '실제 구현에서는 set 전체가 아니라 그 set 의 대표 element (root) 하나를 return 하고, 대표가 같으면 같은 set.')], ['union(A, B)', '두 set (tree) 을 하나로 합침 (합집합)']], ['26%', '74%'])}
 {code('pseudocode', 'Kruskal(V, E)', KR_CODE)}
 <ul class="dot"><li>첫 for 이후 초기 상태: {' '.join(sets({x: x for x in NODES}))}</li>
 <li>find(u) != find(v): u 가 속한 set 과 v 가 속한 set 이 다름 → 추가해도 cycle 이 생기지 않음 / {hl('같은 set 이면 이미 tree 를 구성')}하고 있어서 추가하면 cycle</li>
 <li>if |T| == n − 1: break 는 있어도 되고 없어도 됨 (모든 for 를 다 돌지 않아도 되어 더 효율적){fn('판서 정정', '필기의 if {T} == n-1 → |T| == n − 1 (T 의 element 개수). python 이면 len(T) == n - 1.')}</li>
 <li>non-decreasing order = 감소하지 않는 순서 = 같은 값을 허용하는 ascending order</li></ul>'''),
 unit('코드로 예제 추적', f'''{table(['^순서', 'e = (u, v)', 'find(u)', 'find(v)', '실행', '실행 뒤의 set 들 (forest)'], kf_rows, ['8%', '11%', '17%', '17%', '13%', '34%'])}
 <ul class="dot"><li>처음: u = h, v = g → 각각 {{h}}, {{g}} 에 속함 → union 해서 {{g, h}} (T.append)</li>
 <li>i − g: 둘 다 {setof(KS[5]['before'], 'g')} 에 속함 → 이미 tree 를 구성 → {hl('넣지 않음 (cycle)')}{fn('판서 정정', '필기의 두 번째 "i g 가 u v 가 되는데 … 다른 집합이기 때문에 union" 은 c, i 이다. 두 번째로 보는 edge 는 weight 2 인 (c, i) 이고, (i, g) 는 weight 6 이라 6번째에 보며 그때는 같은 set 이라 skip.')}</li>
 <li>결국 e 까지 추가되어 {{a ~ i}} 가 {hl('하나밖에 없는 forest')} → break → return T 하면 최종 답</li>
 <li>break 가 없어도 더 돌다가 아무 변화 없이 동일하게 끝남</li></ul>'''),
 unit('수행시간 — 최종', f'''{table(['코드', '반복 × 한 번의 시간', '수행시간'], [
   ['for each v ∈ V: make-set(v)', f'{n_} 번 × O(1)', f'O({n_})'],
   ['sort E in non-decreasing order', f'edge {m_} 개 sort', f'O({m_} log {m_})'],
   ['for each e in E: find · union', f'{m_} 번 × O(log {n_}) 을 5번', f'O({m_} log {n_})'],
   ['나머지', '', 'O(1)'],
   ('tot', ['전체', f'O({n_}) + O({m_} log {m_}) + O({m_} log {n_})', hl(f'O({m_} log {m_})')])], ['38%', '36%', '26%'])}
 <ul class="dot"><li>union, find 는 O(log {n_}) ({n_} = node 개수) — union-find 에서 이미 알려진 결과</li>
 <li>edge 마다 O(log {n_}) 을 5번: if 의 find(u), find(v) + union 안의 find(u), find(v) + union 1번 → 상수라 O(log {n_})</li>
 <li>MST 를 구하기에 충분한 일반적인 graph 는 node 보다 edge 가 훨씬 많다고 가정 ({n_} ≪ {m_}) → 차수가 가장 높은 것은 O({m_} log {m_})</li>
 <li>∴ {hl(f'Kruskal algorithm 은 O({m_} log {m_})')}{fn('보충', '처음 식의 c 가 O(log n) 으로 정해진 것. 단순 graph 에서 m &lt; n<sup>2</sup> 이라 log m &lt; 2 log n → O(m log m) = O(m log n) 이므로, Prim 의 O((m + n) log n) 과 n ≪ m 일 때 같은 차수 (수업에서 직접 비교하신 내용은 아님).')}</li></ul>'''),
 unit('Prim 과 Kruskal', f'''{table(['', 'Prim', 'Kruskal'], [
   ['비롯된 성질', 'cut property (성질 2)', 'cycle property (성질 3)'],
   ['방식', 'F 와 V − F 를 잇는 minimum edge 를 추가하며 tree 하나를 키움', 'edge 를 작은 것부터 보며 cycle 이면 skip, 여러 tree (forest) 를 합침'],
   ['쓰는 자료구조', 'min heap (cost[v], E[v])', 'union-find (make-set, find, union)'],
   ['수행시간', f'O(({m_} + {n_}) log {n_})', f'O({m_} log {m_})'],
   ['예제 결과', 'cost 37', 'cost 37']], ['20%', '40%', '40%'])}
 <p>여기까지 MST — Prim, Kruskal algorithm (각각 어떤 성질에서 비롯됐는지, 그 성질도 귀류법으로 증명) {hl('= 기말고사 범위 끝')}{fn('주의', '교수님: 기말고사는 수업 때 한 내용으로만 준비하면 됨. graph 가 주어졌을 때 algorithm 을 적용할 수 있는지 (과정을 따라가거나 채우는 형태도 나올 것 같음 — 필기자 예상).')}</p>'''),
]))

build(OUT, title='Graph · MST 개념노트', run='알고리즘 - 개념노트 - Graph · MST',
      kick='알고리즘 · 윤지현 교수님 · 13주차 1차시 ~ 14주차 2차시', h1='Graph · MST', h1_en='그래프 · 최소 신장 트리',
      chapters=CH, pdf='graph.pdf', pre_page=('용어 표기', glossary([
        ('graph', [('graph', '그래프'), ('vertex · node', '정점 · 노드'), ('edge · link', '간선 · 링크'), ('degree', '차수'), ('adjacent', '인접'), ('incident', '부속 · 붙어 있는'), ('path', '경로'), ('cycle', '사이클'), ('connected', '연결된'), ('subgraph', '부그래프')]),
        ('tree', [('tree', '트리'), ('subtree', '서브트리 · 부트리'), ('forest', '포레스트 (트리의 집합)'), ('leaf · root', '리프 · 루트'), ('spanning tree', '신장 트리'), ('MST (Minimum Spanning Tree)', '최소 신장 트리')]),
        ('표현', [('adjacency matrix', '인접 행렬'), ('adjacency list', '인접 리스트'), ('directed · undirected', '방향 · 무방향'), ('direction', '방향'), ('weighted graph', '가중치 그래프'), ('weight', '가중치'), ('cost', '비용')]),
        ('성질 · 증명', [('cut', '컷'), ('cut property', '컷 특성'), ('cycle property', '사이클 특성'), ('proof by contradiction', '귀류법'), ('induction', '귀납법')]),
        ('algorithm', [('Prim · Kruskal algorithm', '프림 · 크루스칼 알고리즘'), ('min heap', '최소 힙'), ('key', '키 (우선순위)'), ('delete_min · decrease_key', '최솟값 삭제 · 키 감소'), ('union-find', '합집합-찾기 (서로소 집합)'), ('make-set · find · union', '집합 생성 · 찾기 · 합치기'), ('sort', '정렬'), ('ascending (non-decreasing) order', '오름차순 (같은 값 허용)'), ('skip', '건너뜀'), ('pseudocode', '의사코드')]),
        ('공통', [('problem · example', '문제 · 예제'), ('input · output', '입력 · 출력'), ('set · subset · element', '집합 · 부분집합 · 원소'), ('step · round', '단계 · 회차'), ('minimum · maximum', '최소 · 최대'), ('minimize', '최소화'), ('list', '리스트')])],
        note='node 이름은 수업 그대로 (1장 1 ~ 6, 3장 A ~ F, 예제 a ~ i). 판서 그림에 이름이 없던 곳은 정리를 위해 붙였습니다.')))
print('ok', OUT, len(FN), 'notes')
