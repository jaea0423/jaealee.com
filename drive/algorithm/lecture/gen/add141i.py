# s6 수행시간 + 수업 종료 (예상 문제 · 확인 필요 · 단어장)
from graph9 import GW, GP, ek
INF = float('inf')
def prim_from(r):
    """시작 노드 r, 동점이면 알파벳 순. 반환: [(v, cost, 추가간선, 갱신목록)]"""
    adj = {v: [] for v in GP}
    for (a, b), w in GW.items(): adj[a].append((b, w)); adj[b].append((a, w))
    cost = {v: INF for v in GP}; E = {v: None for v in GP}; F = set(); cost[r] = 0; out = []
    while len(F) < len(GP):
        v = min((x for x in GP if x not in F), key=lambda x: (cost[x], x))
        F.add(v); add = (E[v], v) if E[v] else None; upd = []
        for w, wt in sorted(adj[v]):
            if w not in F and wt < cost[w]: cost[w] = wt; E[w] = v; upd.append(f'{w} {wt} ({v})')
        out.append((v, cost[v], add, upd))
    return out
PE = prim_from('e')
assert sum(GW[ek(*a)] for _, _, a, _ in PE if a) == 37
assert len([1 for *_, a, _ in PE if a]) == 8
fmt = lambda c: '∞' if c == INF else str(int(c))
PE_TAB = table(['while', 'v (cost)', 'T 에 추가', '갱신 w cost (E)'],
    [[str(i), f'{v} ({fmt(c)})', f'({a[0]}, {a[1]}) {GW[ek(*a)]}' if a else '—', ', '.join(u) or '—'] for i, (v, c, a, u) in enumerate(PE, 1)])
PE_ORDER = ' → '.join(v for v, *_ in PE)

TIME = table(['코드 부분', '하는 일', '횟수', '시간'], [
    ['1. 초기화', 'cost · E · F 를 노드마다 지정', 'n 번', 'O(n)'],
    ['2. T = []', '빈 리스트', '1 번', 'O(1)'],
    ['3. Q = Heap(V, cost)', 'make heap', '1 번', 'O(n log n) → <b>O(n)</b> 가능'],
    ['4. delete_min', '루트 빼고 heapify_down', 'while n 번', '<b>O(n log n)</b>'],
    ['4. for 안 decrease_key', 'cost 줄이고 heapify_up', 'while + for 합쳐 간선 수만큼 (2m)', '<b>O(m log n)</b>'],
    ['4. 나머지 (F[v] = True, T.append …)', '상수 시간', '', 'O(1) 씩'],
    ['합계', '', '', '<b>O((m + n) log n)</b>'],
])
FORM = '<div style="text-align:center;font-size:1.15em;margin:.8em 0"><b>O(n) + O(1) + O(n) + O(n log n) + O(m log n) = O((m + n) log n)</b><br><span style="font-size:.85em;color:var(--ink-2)">n = |V|, m = |E| · 1 ~ 3 은 차수가 낮아서 무시</span></div>'
ANS6 = call('key', '질문 답 — delete_min 이 O(log n) 인 이유', '''네, <b>heapify_down</b> 때문입니다. 루트를 빼고 마지막 원소를 루트 자리로 올린 뒤, 자식과 비교하며 아래로 내립니다. 힙 높이가 log n 이므로 O(log n).<br>
단, <b>decrease_key 는 heapify_up 만</b> 씁니다 ("up or down" 이 아님). min heap 에서 값이 <b>작아지면</b> 부모보다 작아질 수는 있어도 자식보다 커질 일은 없으므로 위로만 올라갑니다.''')
WARN6 = call('warn', '필기 확인', '''<ul>
<li>"while 과 for 를 합치면 m 번" → 정확히는 <b>2m 번</b>. 간선 (v, w) 는 v 를 꺼낼 때 한 번, w 를 꺼낼 때 한 번 — 양 끝에서 두 번 봅니다. 상수배라 O(m) 은 같습니다.</li>
<li>decrease_key 는 cost 가 실제로 줄어들 때만 호출되므로 최대 m 번 (2m 번 확인 중 일부) → O(m log n).</li>
</ul>''')
EXTRA6 = call('extra', '보충', '''<ul>
<li><b>make heap 이 O(n) 인 이유</b>: 아래 레벨부터 heapify_down 을 하는 방법 (bottom-up). 노드 대부분이 아래쪽에 있어 내려갈 거리가 짧아 합이 O(n). 이 예제는 처음 cost 가 전부 ∞ (시작 노드만 0) 라 사실 이미 힙 조건을 만족합니다.</li>
<li><b>연결 그래프면 m ≥ n − 1</b> 이라 O((m + n) log n) = <b>O(m log n)</b> 로도 씁니다.</li>
<li>"다른 heap" — 피보나치 힙 (Fibonacci heap) 을 쓰면 decrease_key 가 평균 O(1) 이라 O(m + n log n). 범위 밖.</li>
<li>Kruskal 은 간선 정렬 O(m log m) 이 지배 → O(m log n) 과 같은 급 (m ≤ n² 이라 log m ≤ 2 log n).</li>
</ul>''')
M['SECTIONS'].append(('s6', 'Prim 수행시간', '★★★', f'''
    <p>가정: |V| = n, |E| = m. 수도코드 부분별로 더함.</p>
    {TIME}
    {FORM}
    {ANS6}
    {WARN6}
    {EXTRA6}''',
'''마지막으로 수행시간 알아보고 마칠건데
수행시간 생각해보면 (가정 : |V| = n, |E| = m)
수도코드에서 1에 해당하는 부분은 각 노드마다 값을 지정해주니까 O(n)만큼 걸림
2부분은 O(1)
3부분은 맨 처음 힙 만들 때는 O(n log n)임. 근데 사실 우리가 배울 때 O(n log n)으로 배운거고(자료구조 수업 기준), 사실 더 잘하는 방법도 가능해서 O(n)까지도 가능. 즉 3에서 메이크힙은 O(n)임
4부분

while문을 계속 돌텐데
돌 때 마다 delete min 이 수행되고 여긴 O(log n)이 수행됨(이게 heapify_up/down 때문인가)
그리고 이 while 문은 대략 n번 돌고
즉 와일문에서 이 부분은 O(n log n)이 수행됨
나머지는 상수시간이고

그리고 while문을 돌면서 for문도 돌아야하는데 
while이랑 for문을 합치면 m번 반복해야하는데
decrease도 heapify_up or down 이라 O(log n)
while for 합쳐서 O(m log n)이 수행되는거임

즉 전부 다 합쳐보면 O(n log n + m log n)이 되고(1~2는 차수가 낮아서 신경쓰지 않아도 됨)
즉 O((m+n) log n) ⇒ 프림 알고리즘 수행시간

(m = |E|, n=|V|)가 됨

참고로 우리가 한 min heap은 자식이 2개인 heap을 생각한건데 이게 아니라 다른 heap이면 좀 더 줄일 수 있음(그냥 그렇다고만 생각하고 우리 범위 밖임. 신경 안써도 됨)

수업 끝'''))
M['sub'] = 'F 와 V − F 의 컷 → cost · E · min heap 으로 구현 → a ~ i 예제 추적 → 수행시간 O((m + n) log n)'
M['KEYS'] += ['수행시간: 초기화 O(n) + make heap O(n) + delete_min n 번 O(n log n) + decrease_key 최대 m 번 O(m log n) = <b>O((m + n) log n)</b>.']
M['CHECKS'] += ['수행시간 부분별 합 → O((m + n) log n)', 'delete_min = heapify_down, decrease_key = heapify_up']
M['TERMS'] += [('make heap', 'build heap', '배열을 힙으로 만듦. bottom-up 으로 O(n).'),
               ('heapify_down / up', '—', '원소를 자식 쪽 / 부모 쪽으로 옮겨 힙 조건 회복. 각 O(log n).')]
M['VOCAB'] += [
    ('incident', '/ˈɪnsɪdənt/', 'adj.', '(간선이 노드에) 붙어 있는', 'for each edge (v, w) incident to v', 'v 에 붙어 있는 각 간선 (v, w) 에 대해'),
    ('decrease', '/dɪˈkriːs/', 'v.', '줄이다', 'decrease_key lowers the key of w.', 'decrease_key 는 w 의 키를 줄인다.'),
    ('such that', '/sʌtʃ ðæt/', 'phr.', '~ 을 만족하는 (s.t.)', 'find a min edge (u, v) s.t. u ∈ F', 'u ∈ F 를 만족하는 최소 간선 (u, v) 를 찾아라'),
    ('empty', '/ˈempti/', 'adj.', '비어 있는', 'while Q is not empty', 'Q 가 비어 있지 않은 동안'),
]
M['SQ'] = '''<ul>
<li>시작 노드: 수업은 "a 가 뽑혔다고 가정". 교재 코드에 <code>cost[r] = 0</code> 줄이 있는지 확인.</li>
<li>동점 (c 8, h 8) 일 때 꺼내는 순서 — 시험에서 규칙 (알파벳 순 등) 을 주는지.</li>
<li>make heap 을 시험 답에 O(n) 으로 쓸지, O(n log n) 으로 쓸지 (어느 쪽이든 전체 O((m + n) log n) 은 같음).</li>
</ul>'''
M['Q'] = [
    ('개념', 'b', 'MST 와 Prim 알고리즘의 관계는?', '답', 'MST 는 문제 (모든 노드를 잇는 가중치 합 최소 트리), Prim 은 그 문제를 푸는 알고리즘. Kruskal 도 MST 알고리즘.'),
    ('개념', 'b', 'cost[v] 와 E[v] 의 뜻은?', '답', 'cost[v] = v 와 F 를 잇는 간선 중 최소 가중치 (없으면 ∞). E[v] = 그 간선의 F 쪽 끝 노드 → 간선 (E[v], v).'),
    ('코드', 'b', 'if E[v] != None 이 필요한 이유는?', '답', '처음 꺼낸 시작 노드는 F 와 잇는 간선이 없어 E = None. 이때는 T 에 넣을 간선이 없으므로 건너뜀. 그래서 while 은 n 번, T 간선은 n − 1 개.'),
    ('코드', 'm', 'cost(v, w) 와 cost[w] 의 차이, 갱신 조건은?', '답', 'cost(v, w) = 간선 가중치, cost[w] = w 의 현재 최소 비용. F[w] == False 이고 cost(v, w) &lt; cost[w] 이면 cost[w] = cost(v, w), E[w] = v, decrease_key.'),
    ('추적', 'b', 'a ~ i 예제에서 a 부터 시작할 때 꺼내는 순서와 MST 비용은? (동점은 c 먼저)', '답', 'a → b → c → i → f → g → h → d → e, 비용 37.'),
    ('추적', 'm', 'b 를 꺼낸 라운드에서 h 의 cost 와 E 는? 이유는?', '답', 'cost(b, h) = 11 ≥ cost[h] = 8 이라 갱신 안 함 → cost[h] = 8, E[h] = a 그대로.'),
    ('추적', 'h', f'같은 그래프에서 <b>e 부터</b> 시작 (cost[e] = 0, 동점은 알파벳 순). while 마다 v, T 추가 간선, 갱신을 표로 채워라.', '답', f'순서 {PE_ORDER}, 비용 37.{PE_TAB}'),
    ('시간', 'b', 'Prim 의 수행시간과 각 항의 출처는?', '답', 'O((m + n) log n). delete_min 을 n 번 → O(n log n), decrease_key 를 최대 m 번 → O(m log n). 초기화 · make heap O(n) 은 차수가 낮아 무시.'),
    ('시간', 'm', 'decrease_key 가 heapify_up 만 쓰는 이유는?', '답', 'min heap 에서 키가 작아지면 부모보다 작아질 수는 있지만 자식보다 커지지는 않음 → 위로만 이동. O(log n).'),
    ('시간', 'h', 'while 과 for 를 합친 반복이 m 이 아니라 2m 인 이유와, 그래도 O(m log n) 인 이유는?', '답', '간선 (v, w) 를 양 끝 노드에서 한 번씩 봄 → 2m. 상수배는 O 에서 무시. decrease_key 는 실제로 줄어들 때만 호출 (최대 m 번).'),
]
