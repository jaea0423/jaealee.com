INF = float('inf')
NAME = {'f1': 'p', 'f2': 'q', 'f3': 'r', 'f4': '', 'f5': '', 'x1': 'A', 'x2': 'B', 'x3': 'C', 'x4': 'D', 'x5': 'E', 'x6': 'G'}
BW = {}
for a, b, w in BCUT: BW[(a, b)] = w
BW[('x1', 'x2')] = 3; BW[('x2', 'x3')] = 4
def costs(F):
    c, e = {}, {}
    for v in BN:
        if v in F: continue
        best = (INF, None)
        for (a, b), w in BW.items():
            if b == v and a in F and w < best[0]: best = (w, a)
            if a == v and b in F and w < best[0]: best = (w, b)
        c[v], e[v] = best
    return c, e
F0 = {'f1', 'f2', 'f3', 'f4', 'f5'}
C0, E0 = costs(F0)
assert (C0['x1'], C0['x2'], C0['x5'], C0['x3']) == (4, 2, 3, INF)
F1 = F0 | {'x2'}
C1, E1 = costs(F1)
assert (C1['x1'], C1['x3'], C1['x5']) == (3, 4, 3)   # 판서: 4 → 3, ∞ → 4
def fmt(x): return '∞' if x == INF else str(x)
def cost_fig(C, Fset, newT=None, changed=(), fpath=None):
    s = board_fig(show_cut=False, fpath=fpath)
    add = []
    for v, (x, y) in BN.items():
        if NAME[v]: add.append(f'<text x="{x}" y="{y-26}" font-size="30" font-weight="800" text-anchor="middle" fill="var(--ink)">{NAME[v]}</text>')
        if v in C and v not in Fset:
            hot = v in changed
            add.append(f'<rect x="{x+16}" y="{y+8}" width="{64 if C[v]==INF else 58}" height="40" rx="8" fill="{"#FDE68A" if hot else "#F3F4F6"}" stroke="{"#B45309" if hot else "#9CA3AF"}" stroke-width="2"/><text x="{x+46}" y="{y+38}" font-size="28" font-weight="800" text-anchor="middle" fill="#111">{fmt(C[v])}</text>')
        if v in Fset and v.startswith('x'):
            add.append(f'<circle cx="{x}" cy="{y}" r="17" fill="#2563EB"/>')
    if newT:
        (x1, y1), (x2, y2) = BN[newT[0]], BN[newT[1]]
        add.insert(0, f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#16A34A" stroke-width="9"/>')
    return s.replace('</svg>', ''.join(add) + '</svg>')
FIGC0 = cost_fig(C0, F0)
FIGC1 = cost_fig(C1, F1, newT=('f2', 'x2'), changed=('x1', 'x3'), fpath=FPATH1)
order = ['x1', 'x2', 'x3', 'x4', 'x5', 'x6']
trow = [[NAME[v], fmt(C0[v]), NAME.get(E0[v], '') or '—', ('F 로 이동' if v == 'x2' else fmt(C1[v])), ('—' if v == 'x2' else (NAME.get(E1[v], '') or '—')), ('<b>바뀜</b>' if v in ('x1', 'x3') else '')] for v in order]
CODE4 = codebox('한 라운드 (판서 설명을 코드로)', r"""
# cost[v] 가 최소인 노드 v 를 min heap 루트에서 뽑음 → 이번에 F 로 영입
v = delete_min(heap)
T = T ∪ {(v, E[v])}           # E[v]: 그 cost 를 만든 간선의 F 쪽 끝 점
F = F ∪ {v}
# 새로 생긴 컷의 간선 (v 의 이웃 중 V − F) 만 확인
for w in adj[v]:
    if w not in F and weight(v, w) < cost[w]:
        cost[w] = weight(v, w)  # 더 싼 간선이 생겼으면 갱신
        E[w] = v
        decrease_key(heap, w)   # 작아진 cost 에 맞게 힙 안 위치 조정
""")
WARN4 = call('ask', '이름 붙임', '판서 그림에 노드 이름이 없어서 정리를 위해 F 쪽 p, q, r, V − F 쪽 A ~ G 로 붙였습니다.')
M['SECTIONS'].append(('s4', 'cost[v] 와 E[v] — 컷의 최소 간선을 빨리 찾기', '★★★', f'''
    <p>컷 중 비용이 가장 작은 간선은 2 → 이번 턴에 이 간선을 추가하고, 그 끝 노드를 F 로 영입. 간선의 F 쪽 끝이 <b>u</b>, 아직 포함 안 된 쪽 끝이 <b>v</b>.</p>
    <dl class="def"><dt>cost[v]</dt><dd>V − F 의 노드 v 마다: v 와 F 를 직접 잇는 간선 중 <b>가장 작은 비용</b>. 직접 연결된 간선이 없으면 <b>∞</b>. 예: 4 와 5 로 이어진 노드는 cost = 4</dd>
    <dt>E[v]</dt><dd>그 cost[v] 를 만든 간선의 반대편 (F 쪽) 끝 점</dd></dl>
    <p>매 라운드: 컷의 최소 간선 추가 = <b>cost[v] 가 최소인 노드 v</b> 를 F 에 포함 → (v, E[v]) 를 T 에 추가.</p>
    <p>cost[v] 중 최소를 빼는 데 가장 좋은 것은 <b>min heap</b> (루트가 항상 최소). 루트를 뽑으면 그 노드 v 와 E[v] 를 바로 얻음.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px">
      <div class="fig">{FIGC0}<p style="text-align:center;font-size:13px;color:var(--ink-3)">추가 전 — 네모 = cost[v]</p></div>
      <div class="fig">{FIGC1}<p style="text-align:center;font-size:13px;color:var(--ink-3)">B 추가 후 — 초록 = T 에 넣은 간선 (B, q), 노랑 = 바뀐 cost</p></div></div>
    {table(['v', 'cost (전)', 'E (전)', 'cost (후)', 'E (후)', ''], trow)}
    <p>B 를 F 에 넣으면 <b>새로운 컷이 생김</b> (B 와 이어진 A, C) → cost 갱신: A 는 4 → <b>3</b> (B − A 간선 3), C 는 ∞ → <b>4</b> (B − C 간선 4).</p>
    <h3>min heap 에서 쓰는 두 함수</h3>
    {table(['함수', '하는 일', '시간 (보충)'], [['delete_min', 'cost 가 가장 작은 노드 (루트) 를 빼내고 힙을 재정렬', 'O(log n)'], ['decrease_key', 'cost[v] 가 작아지면 그 노드를 힙에 맞는 위치로 옮김 (위로 올림)', 'O(log n)']])}
    {CODE4}
    {WARN4}''',
'''여기서 비용이 가작 작은 애는 2가 될 것이고
이 2를 이번 턴에 추가해서 새로운 F로 영입을 하고 싶어
그럼 얘를 어떻게 정할건데
왼쪽에 있는 애들이 u 였고
반대편(아직 포함 안된) 애들이 v였음
이 엣지의 비용이 최소가 되게 하는 엣지를 선택했어(MST에)
어떻게 선택할지를 생각해보면
우리 각각 노드마다 cost[v]라는 값을 만들어줌

예를들어서 4랑 5랑 이어져있는 노드의 cost[v]는 더 작은 4가 되는거고~

직접적으로 연결돼있지 않으면 그 cost값은 무한대로 둚

그래서 매번 라운드마다 컷 중 가장 비용이 낮은 애를 추가시켜야하는데
즉 cost[v]가 최소가 되는 노드 v를 포함해야한다는 것임(F에)

그럼 이제 그 노드를 찾으면 반대편 노드도 같이 기록을 해야함. 그 코스트를 유발하는 엣지의끝 점을 E[v]라고 저장

근데 우리는 cost[v] 중 최소 노드를 빼야하는데 이거에 가장 좋은게 min heap 을 사용하는거임(루트가 항상 최소값)
그러면 min heap의 루트노드를 뽑으면 됨. 이 루트의 비용을 유발하는 상대편이 E[v]에 있고
즉 그러면 우리는(v, E[v])를 T에 추가하면 됨

그러면 그 노드까지 포함해서 새로운 F가 됨(F 영역이 늘어남. 방금 추가한 노드까지 포함해서)
그렇다면 cost[v]도 업데이트를 해줘야함

이 과정에서 cost[v]가 2인걸 추가하면서 cost[v] 4인것과 무한대였던게 바뀌어야함(새로운 컷이 생겨버렸기 때문)
그러면 cost[v]가 4가 아닌 3이 되고 무한대는 4가 됨'''))
M['KEYS'] += ['<b>cost[v]</b> = v 와 F 를 직접 잇는 간선 중 최소 (없으면 ∞), <b>E[v]</b> = 그 간선의 F 쪽 끝. 매 라운드 cost 최소인 v 를 <b>min heap</b> 루트로 뽑아 (v, E[v]) 를 T 에 추가 → v 의 이웃 cost 갱신.']
M['CHECKS'] += ['cost[v] · E[v] 의 뜻', '판서 그림 cost 값 (전 · 후)', 'min heap 을 쓰는 이유']
M['TERMS'] += [('cost[v]', '—', 'V − F 의 노드 v 와 F 를 직접 잇는 간선 중 최소 비용. 없으면 ∞.'), ('E[v]', '—', 'cost[v] 를 만든 간선의 F 쪽 끝 점.'), ('min heap', '—', '부모가 자식보다 작은 완전 이진 트리. 루트 = 최솟값.')]
M['VOCAB'] += [('infinity', '/ɪnˈfɪnɪti/', 'n.', '무한대', 'Unreachable nodes start at <b>infinity</b>.', '닿지 않는 노드는 무한대에서 시작한다.')]
