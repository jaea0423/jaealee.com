# 그래프 · MST 문제지 — 계산 · 그림 도우미 (모든 정답 값은 여기서 계산하고 assert 로 확인)
from itertools import combinations
YEL, RED = '#FFD84D', '#C0341D'

def ek(G, a, b): return (a, b) if (a, b) in G else (b, a)
def nodes_of(G): return sorted({x for e in G for x in e})
def adj(G):
    A = {v: [] for v in nodes_of(G)}
    for (a, b), w in G.items(): A[a].append((b, w)); A[b].append((a, w))
    return {v: sorted(A[v]) for v in A}
def degree(G): return {v: len(n) for v, n in adj(G).items()}

def connected(nodes, edges):
    nodes = list(nodes)
    if not nodes: return True
    seen = {nodes[0]}; st = [nodes[0]]
    while st:
        x = st.pop()
        for a, b in edges:
            for p, q in ((a, b), (b, a)):
                if p == x and q not in seen: seen.add(q); st.append(q)
    return len(seen) == len(nodes)
def spanning_trees(G):
    N = nodes_of(G)
    return [c for c in combinations(sorted(G), len(N) - 1) if connected(N, c)]
def msts(G):
    """모든 MST (작은 graph 에서 전수 조사) — (최소 cost, MST 목록)"""
    T = spanning_trees(G); c = [sum(G[e] for e in t) for t in T]; m = min(c)
    return m, [t for t, x in zip(T, c) if x == m]
def cut_edges(G, S): return sorted((e for e in G if (e[0] in S) != (e[1] in S)), key=lambda e: (G[e], e))
def cycle_edges(G, seq):
    s = list(seq) + [seq[0]]; return [ek(G, s[k], s[k + 1]) for k in range(len(seq))]

def prim_cut(G, start, tie=None):
    """13주차 2차시 방식 — S 와 V − S 사이 cut 의 minimum edge. tie: 동점일 때 고를 edge (없으면 이름순 첫 번째)"""
    N = nodes_of(G); S = [start]; out = []
    while len(S) < len(N):
        cut = cut_edges(G, S); m = G[cut[0]]; cand = [e for e in cut if G[e] == m]
        e = tie if tie in cand else cand[0]
        out.append(dict(S=list(S), cut=cut, e=e, tie=len(cand) > 1)); S.append(e[1] if e[0] in S else e[0])
    return out

INF = float('inf')
def prim_code(G, start, pick=None):
    """14주차 1차시 코드 — cost[v], E[v], F[v], min heap. pick(cand) : key 동점일 때 꺼낼 node (없으면 이름순)"""
    N = nodes_of(G); A = adj(G)
    cost = {v: INF for v in N}; E = {v: None for v in N}; F = {v: False for v in N}; T = []; rows = []
    cost[start] = 0
    for _ in N:
        Q = [v for v in N if not F[v]]; m = min(cost[x] for x in Q); cand = sorted(x for x in Q if cost[x] == m)
        v = pick(cand) if (pick and len(cand) > 1) else cand[0]
        key = cost[v]; F[v] = True; add = (E[v], v) if E[v] is not None else None
        if add: T.append(add)
        upd = []
        for w, wt in A[v]:
            if not F[w] and wt < cost[w]: cost[w] = wt; E[w] = v; upd.append(w)
        rows.append(dict(v=v, key=key, add=add, upd=[(w, cost[w], E[w]) for w in upd], tie=len(cand) > 1,
                         cost=dict(cost), E=dict(E), T=list(T)))
    return rows

def kruskal(G, order=None):
    """14주차 2차시 — weight 오름차순 (order 가 있으면 그 순서), find(u) != find(v) 이면 추가 + union. n − 1 개면 멈춤"""
    N = nodes_of(G); order = order or sorted(G, key=lambda e: (G[e], e))
    comp = {v: v for v in N}; T = []; steps = []
    for e in order:
        u, v = e; fu, fv = comp[u], comp[v]; ok = fu != fv
        if ok:
            T.append(e)
            for x in N:
                if comp[x] == fv: comp[x] = fu
        steps.append(dict(e=e, add=ok, comp=dict(comp), T=list(T)))
        if len(T) == len(N) - 1: break
    return steps
def sets_of(comp, N):
    roots, out = [], []
    for x in N:
        if comp[x] not in roots: roots.append(comp[x]); out.append('{' + ', '.join(y for y in N if comp[y] == comp[x]) + '}')
    return out

# ═════════ 그림 — 검정 = graph, 굵게 = 고른 edge, 노랑 = 이번에 고른 edge / node, 빨강 점선 = 버린 edge ═════════
def gsvg(P, G, *, bold=(), pick=(), red=(), yel=(), W=None, H=None, r=15, fs=15, wfs=14, maxw=110, title='graph', show_w=True, cap=None):
    W = W or max(x for x, _ in P.values()) + 30; H = H or max(y for _, y in P.values()) + 26 + (22 if cap else 0)
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" style="max-width:{maxw}mm;width:100%;display:block;margin:6px auto;font-family:sans-serif"><title>{title}</title>']
    for (a, b) in pick:
        (x1, y1), (x2, y2) = P[a], P[b]; o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="{r * .9}" stroke-linecap="round"/>')
    for (a, b), w in G.items():
        (x1, y1), (x2, y2) = P[a], P[b]; e = (a, b)
        if e in red: s = f'stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 4"'
        elif e in bold or e in pick: s = 'stroke="#000" stroke-width="3.6"'
        else: s = 'stroke="#000" stroke-width="1.2"'
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {s}/>')
    if show_w:
        for (a, b), w in G.items():
            (x1, y1), (x2, y2) = P[a], P[b]; mx, my = (x1 + x2) / 2, (y1 + y2) / 2; bw = wfs * (.62 * len(str(w)) + .5)
            col = RED if (a, b) in red else '#000'
            o.append(f'<rect x="{mx - bw / 2:.1f}" y="{my - wfs * .62:.1f}" width="{bw:.1f}" height="{wfs * 1.2:.1f}" fill="#fff"/><text x="{mx:.1f}" y="{my + wfs * .36:.1f}" font-size="{wfs}" font-weight="700" text-anchor="middle" fill="{col}">{w}</text>')
    for v, (x, y) in P.items():
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YEL if v in yel else "#fff"}" stroke="#000" stroke-width="1.6"/><text x="{x}" y="{y + fs * .36:.1f}" font-size="{fs}" font-weight="800" text-anchor="middle">{v}</text>')
    if cap: o.append(f'<text x="{W / 2}" y="{H - 6}" font-size="13" font-weight="700" text-anchor="middle">{cap}</text>')
    o.append('</svg>'); return ''.join(o)

# ═════════ 수업 graph ═════════
# 13주차 1차시 (1 ~ 6, weight 없음)
G1 = {(1, 2): 1, (1, 5): 1, (2, 3): 1, (2, 5): 1, (3, 4): 1, (4, 5): 1, (4, 6): 1}
G1 = {(str(a), str(b)): w for (a, b), w in G1.items()}
P1 = {'1': (40, 40), '2': (150, 40), '3': (260, 40), '5': (95, 140), '4': (205, 140), '6': (315, 140)}
assert degree(G1) == {'1': 2, '2': 3, '3': 2, '4': 3, '5': 3, '6': 1}
# 13주차 2차시 작은 graph (A ~ F)
GS = {('A', 'B'): 3, ('B', 'C'): 5, ('A', 'D'): 1, ('B', 'D'): 6, ('C', 'D'): 7, ('A', 'E'): 5, ('D', 'E'): 1, ('D', 'F'): 11, ('C', 'F'): 9, ('E', 'F'): 2}
PS = {'A': (40, 34), 'B': (160, 34), 'C': (280, 34), 'D': (160, 130), 'E': (40, 226), 'F': (280, 226)}
assert len(spanning_trees(GS)) == 121 and msts(GS)[0] == 12 and len(msts(GS)[1]) == 1
# 예제 graph (a ~ i)
GW = {('a', 'b'): 4, ('a', 'h'): 8, ('b', 'c'): 8, ('b', 'h'): 11, ('c', 'i'): 2, ('c', 'd'): 7, ('c', 'f'): 4,
      ('d', 'f'): 14, ('d', 'e'): 9, ('e', 'f'): 10, ('h', 'i'): 7, ('g', 'i'): 6, ('g', 'h'): 1, ('f', 'g'): 2}
PW = {k: (round(28 + (x - 50) * .64), round(26 + (y - 50) * .64)) for k, (x, y) in
      {'a': (50, 170), 'b': (160, 50), 'c': (330, 50), 'd': (500, 50), 'e': (610, 170), 'f': (500, 290), 'g': (330, 290), 'h': (160, 290), 'i': (250, 170)}.items()}
WCOST, WMST = msts(GW); assert WCOST == 37 and len(WMST) == 2
