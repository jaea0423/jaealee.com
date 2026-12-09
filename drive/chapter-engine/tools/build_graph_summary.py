# 정리노트 — 그래프 · MST (개념노트 graph.html 의 압축본)
# 시험 안내 (14-2): 수업 내용만, 그래프가 주어졌을 때 Prim · Kruskal 을 적용할 수 있는지 (따라가기 · 빈칸은 필기자 예상)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapgen import *
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'algorithm/summary/graph.html')
sys.path.insert(0, os.path.join(ROOT, 'algorithm/exam/gen'))
from graph_common import GW, msts, prim_cut, prim_code, kruskal, sets_of, nodes_of   # 문제지와 같은 계산

# ── 검증 (개념노트 표와 같은 값) ──
COST, MSTS = msts(GW); assert COST == 37 and len(MSTS) == 2
W = lambda e: GW[e] if e in GW else GW[(e[1], e[0])]
PC = prim_cut(GW, 'a', tie=('b', 'c'))                       # 동점 (a−h 8, b−c 8) 은 수업처럼 b − c
P_EDGES = [r['e'] for r in PC]
assert [W(e) for e in P_EDGES] == [4, 8, 2, 4, 2, 1, 7, 9] and sum(W(e) for e in P_EDGES) == 37
PR = prim_code(GW, 'a', pick=lambda c: 'c' if 'c' in c else c[0])   # 동점 (c 8, h 8) 은 수업처럼 c 먼저
assert [r['v'] for r in PR] == list('abcifghde')
K_ORDER = [('g', 'h'), ('c', 'i'), ('f', 'g'), ('c', 'f'), ('a', 'b'), ('g', 'i'), ('h', 'i'), ('c', 'd'), ('b', 'c'), ('a', 'h'), ('d', 'e')]
KS = kruskal(GW, K_ORDER)
assert [s['add'] for s in KS] == [1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1] and sum(W(s['e']) for s in KS if s['add']) == 37

def nm(e): return f'{e[0]} − {e[1]}'

CH = []
# 1 ────────────────
CH.append(('1', '그래프', '13-1', 3, [
 sunit('정의 · 표현', f'''<dl class="def"><dt>graph</dt><dd>G = (V, E) — V = 정점 (vertex, node) 의 집합, E = 간선 (edge) 의 집합</dd>
 <dt>tree</dt><dd>{hl('연결 (connected) + 사이클 (cycle) 없음')} → |E| = |V| − 1</dd>
 <dt>forest</dt><dd>cycle 은 없지만 끊어진 graph = tree 여러 개</dd></dl>
 {table(['', '인접 행렬 (adjacency matrix)', '인접 리스트 (adjacency list)'], [['공간', 'n²', 'n + m (m = edge 수)'], ['유리', 'i, j 인접 확인 O(1)', 'edge 가 적을 때'], ['방향 없음', '대칭 A[i][j] = A[j][i]', '양쪽 node 에 모두 적음']], ['18%', '41%', '41%'])}
 <ul class="dot"><li>무방향 (undirected) / 방향 (directed) graph — edge 에 방향이 있는지</li>
 <li>가중 그래프 (weighted graph): edge 에 weight, 행렬은 row = 출발, column = 도착</li></ul>''', 3),
 sunit('', trap(['"cycle 이 없는 graph = tree" 는 <b>연결</b> 조건이 있어야 참 (끊어지면 forest)'])),
]))
# 2 ────────────────
CH.append(('2', '신장 트리 · MST', '13-2', 6, [
 sunit('정의', f'''<dl class="def"><dt>신장 트리</dt><dd>spanning tree: graph 의 {hl('모든 node 를 잇는 tree')} (edge 일부만 사용), |E| = |V| − 1</dd>
 <dt>weight</dt><dd>edge 하나의 값 (가중치)</dd><dt>cost</dt><dd>spanning tree 에 쓴 edge 의 weight 합</dd>
 <dt>MST</dt><dd>최소 신장 트리 (Minimum Spanning Tree) = {hl('cost 가 최소')}인 spanning tree</dd></dl>
 <ul class="dot"><li>cost 가 같은 MST 가 여러 개일 수 있음 → algorithm 은 하나만 output (weight 가 모두 다르면 하나뿐)</li>
 <li>수업 예제 graph (a ~ i): MST cost <b>37</b>, MST 2개 (a − h 8 · b − c 8 동점)</li></ul>''', 6),
]))
# 3 ────────────────
CH.append(('3', 'MST 성질', '13-2', 8, [
 sunit('세 성질 (property)', f'''{table(['성질', '내용', '쓰는 곳'], [
   ['tree property', '|E| = |V| − 1, edge 삭제 → 2 subtree 로 분할 (split), 새 edge 삽입 (insert) → cycle 생성', '증명 도구'],
   ('sel', ['cut property', 'cut 의 <b>최소</b> edge 를 포함하는 MST 가 존재', '<b>Prim</b>']),
   ('sel', ['cycle property', 'cycle 의 <b>최대</b> edge 는 MST 에 존재할 수 없음', '<b>Kruskal</b>'])], ['24%', '56%', '20%'])}
 <dl class="def"><dt>cut</dt><dd>V 를 A, B 로 나눴을 때 {hl('한쪽 끝은 A, 다른 끝은 B')} 인 edge 전부 (E 의 부분집합) → 다 지우면 graph 가 분할됨</dd></dl>''', 8),
 sunit('cut property 증명 (귀류법)', f'''{proof('cut 의 최소 edge e 를 포함하는 MST 가 존재', [
   ('as', '가정', 'e 를 포함하는 MST 없음 → e 없는 MST 를 T', '결론 부정'),
   ('', '(1)', 'T 는 spanning tree → cut 의 edge e′ 을 포함', ''),
   ('', '(2)', 'cost(e) &lt; cost(e′)', 'e 가 최소'),
   ('', '(3)', 'T′ = (T − {e′}) ∪ {e} 도 spanning tree', ''),
   ('', '(4)', 'cost(T′) = cost(T) − cost(e′) + cost(e) &lt; cost(T)', ''),
   ('x', '모순', 'T 보다 cost 가 작은 spanning tree 존재 ↔ T 는 MST', ''),
   ('ok', '결론', 'e 를 포함하는 MST 존재', '')])}''', 10),
 sunit('cycle property 증명 (귀류법)', f'''{proof('cycle C 의 최대 edge e 는 MST 에 존재할 수 없음', [
   ('as', '가정', 'e 를 포함하는 MST T 가 존재', '결론 부정'),
   ('', '(1)', 'T 에서 e 를 빼면 두 subtree A, B 로 분할', 'tree property'),
   ('', '(2)', 'A 와 B 를 잇는 C 의 다른 edge e′', 'C 는 cycle'),
   ('', '(3)', 'cost(e′) &lt; cost(e)', 'e 가 최대'),
   ('', '(4)', 'T′ = (T − {e}) ∪ {e′} 도 spanning tree, cost(T′) &lt; cost(T)', ''),
   ('x', '모순', 'T 보다 cost 가 작은 spanning tree 존재 ↔ T 는 MST', ''),
   ('ok', '결론', 'e 는 MST 에 존재할 수 없음', '')])}
 {trap(['두 증명 모두 <b>귀류법</b> (판서 "귀납법" 은 오류)', 'cut property 의 T′: 빼는 것 <b>e′</b>, 더하는 것 <b>e</b> — cycle property 는 반대',
        'cycle 의 edge 를 <b>전부</b> 포함할 수 없음 (최소 1개는 빠짐) — "최소 1개 포함" 이 아님', '최대 · 최소가 동점이면 "그 edge 를 쓰지 않는 (쓰는) MST 가 존재" 까지만 성립'])}''', 11),
]))
# 4 ────────────────
p_rows = [[str(k + 1), '{' + ', '.join(r['S']) + '}', f'{nm(r["e"])} ({W(r["e"])})'] for k, r in enumerate(PC)]
pc_rows = []
for k, r in enumerate(PR):
    upd = ', '.join(f'{w} → {c} ({e})' for w, c, e in r['upd']) or '—'
    pc_rows.append([str(k + 1), f'{r["v"]} ({"∞" if k == 0 else r["key"]})', f'({r["add"][0]}, {r["add"][1]})' if r['add'] else '—', upd])
CH.append(('4', 'Prim', '13-2 · 14-1', 12, [
 sunit('아이디어 — cut property', f'''<dl class="def"><dt>F</dt><dd>지금까지 고려한 node 의 집합 (시작 node 하나)</dd>
 <dt>매 step</dt><dd>F 와 V − F 사이 {hl('cut 의 최소 edge')} 를 T 에 추가 → 그 edge 의 V − F 쪽 node 를 F 에 추가</dd></dl>
 {table(['^step', 'F', '고른 edge'], p_rows, ['12%', '56%', '32%'])}
 <p class="sm">동점 (step 2: a − h 8, b − c 8) 은 어느 쪽이든 MST — cost 합 37 은 같음</p>''', 12),
 sunit('코드 — cost[v] · E[v] · min heap', f'''<dl class="def"><dt>cost[v]</dt><dd>V − F 의 v 와 F 를 잇는 edge 중 최소 cost (없으면 ∞)</dd>
 <dt>E[v]</dt><dd>cost[v] 를 만든 edge 의 반대편 (F 쪽) node</dd>
 <dt>min heap</dt><dd>delete_min (최소 cost node 꺼냄), decrease_key (cost[v] 가 줄면 위치 조정)</dd></dl>
 {code('python', 'Prim', """
for each node v:
    cost[v] = math.inf; E[v] = None; F[v] = False
T = []
Q = Heap(V, cost)   # key = cost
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
return T""")}''', 16),
 sunit('코드로 예제 추적 (a 먼저)', f'''{table(['^#', 'v (cost)', 'T 에 추가', '갱신 w → cost (E)'], pc_rows, ['7%', '17%', '18%', '58%'])}
 <p class="sm">c 8 · h 8 동점은 수업처럼 c 를 먼저 꺼냄</p>''', 17),
 sunit('수행시간 (running time) — |V| = n, |E| = m', f'''{table(['부분', '시간'], [['초기화', 'O(n)'], ['make heap', 'O(n log n) (O(n) 도 가능)'], ['delete_min', 'n 번 × O(log n) = O(n log n)'], ['decrease_key', 'm 번 × O(log n) = O(m log n)'], ('sel', ['<b>전체</b>', f'<b>{hl("O((m + n) log n)")}</b>'])], ['36%', '64%'])}''', 17),
]))
# 5 ────────────────
k_rows = []
for k, s in enumerate(KS):
    k_rows.append([str(k + 1), nm(s['e']), str(W(s['e'])), '추가' if s['add'] else '<b>skip (cycle)</b>'])
fin = sets_of(KS[-1]['comp'], nodes_of(GW))
assert len(fin) == 1
CH.append(('5', 'Kruskal', '13-2 · 14-2', 18, [
 sunit('아이디어 — cycle property', f'''<ol class="num"><li>edge 를 cost {hl('오름차순 (ascending order) 으로 정렬 (sort)')}</li>
 <li>작은 edge 부터 보며 {hl('cycle 이 생기면 skip')} (그 edge 가 cycle 의 최대 edge)</li>
 <li>edge n − 1 개 → MST 완성</li></ol>
 <p>처음엔 node 하나하나가 tree → forest (tree 의 집합) 가 edge 를 더할 때마다 하나로 합쳐짐</p>
 {table(['^#', 'edge', '^cost', '판단'], k_rows, ['10%', '30%', '16%', '44%'])}''', 19),
 sunit('union-find 와 코드', f'''{table(['연산', '하는 일'], [['make-set(v)', 'v 하나로 집합 (set) 만들기'], ['find(x)', 'x 가 속한 set (대표) 반환'], ['union(A, B)', '두 set 을 하나로']], ['32%', '68%'])}
 {code('pseudocode', 'Kruskal(V, E)', """
T = []
for each v in V:
    make-set(v)
sort E in non-decreasing order of weights
for each e = (u, v) in E:
    if find(u) != find(v):  # cycle X
        T.append(e)
        union(find(u), find(v))
        if |T| == n - 1:    # 없어도 됨
            break
return T""")}''', 22),
 sunit('수행시간 · Prim 과 비교', f'''{table(['부분', '시간'], [['make-set', 'n 번 × O(1) = O(n)'], ['sort', 'O(m log m)'], ['find · union', 'm 번 × O(log n) = O(m log n)'], ('sel', ['<b>전체</b>', f'<b>{hl("O(m log m)")}</b> (n ≪ m 가정)'])], ['36%', '64%'])}
 {table(['', 'Prim', 'Kruskal'], [['성질', 'cut property', 'cycle property'], ['방식', 'tree 하나를 키움', 'forest 를 합침'], ['자료구조', 'min heap', 'union-find'], ['시간', 'O((m + n) log n)', 'O(m log m)']], ['22%', '39%', '39%'])}''', 24),
 sunit('', exam(['그래프가 주어졌을 때 Prim · Kruskal 을 <b>적용</b>할 수 있는지 — 과정 따라가기 · 빈칸 채우기 (14-2, 형태는 필기자 예상)',
                 '각 알고리즘이 <b>어느 성질에서 나왔는지</b> + 그 성질의 <b>귀류법 증명</b> (14-2 마무리에서 다시 짚음)',
                 '동점이면 문제에 주어진 규칙대로 — 어느 쪽이든 MST cost 는 같음']) +
        trap(['|T| == n − 1 (판서 {T} == n−1)', 'union-find 는 알고리즘이 아니라 <b>자료구조</b> (disjoint set)'])),
]))

build_summary(OUT, title='그래프 · MST 정리노트', unit='그래프 Graph · MST', kick='', h1='그래프 · MST', h1_en='Graph · Minimum Spanning Tree', lead='', chapters=CH, pdf='graph.pdf')
print('ok', OUT)
