# s5 에 초기화 부분 (1 ~ 3) 추가
sid, stitle, stars, shtml, sraw = M['SECTIONS'].pop()
assert sid == 's5'
CODE5 = codebox('Prim 수도코드 → 파이썬 형태 (초기화 1 ~ 3)', r"""
import math                  # math.inf 를 쓰려면 필요 (보충)

# 1. 모든 노드 초기화
for v in V:
    # 무한대 = 아직 F 와 이어지는 간선이 없음
    cost[v] = math.inf
    # 처음에는 어느 간선인지 안 정해져 있음
    E[v] = None
    # F[v] = True 면 F 에 들어간(고려한) 노드
    F[v] = False

# 2. MST 를 이루는 간선 집합 (아직 비어 있음)
T = []

# 3. cost 를 키(key) 로 하는 min heap
Q = Heap(V, cost)
""", tag='python')
TAB5 = table(['변수', '자료형', '뜻'], [
    ['cost[v]', '숫자 (처음 ∞)', 'v 와 F 를 잇는 가장 싼 간선의 가중치'],
    ['E[v]', '노드 (처음 None)', '그 간선의 F 쪽 끝 노드 → 간선 (v, E[v])'],
    ['F[v]', 'True / False', 'v 가 F 에 들어갔는지 (집합 F 를 불리언 리스트로 표현)'],
    ['T', '리스트', 'MST 에 넣은 간선들'],
    ['Q', 'min heap', '아직 F 밖 노드들을 cost 기준으로 정렬 → 루트 = cost 최소'],
])
WARN5 = call('warn', '필기 확인', '''<ul>
<li><b>"cost는 인덱스값"</b> → 정확히는 <b>키(key, 우선순위)</b> 입니다. 힙에 들어가는 원소는 노드 v 이고, 정렬 기준이 cost[v] 입니다. 인덱스는 v 쪽입니다.</li>
<li>"F 는 리스트로 1(True)/0(False)" — 맞습니다. 앞의 집합 F 와 같은 것을 <b>불리언 리스트</b> 로 바꿔 표현한 것이라 <code>v ∈ F</code> 가 <code>F[v] == True</code> 가 됩니다.</li>
</ul>''')
EXTRA5 = call('extra', '보충 — 시작 노드 (추측)', '이대로면 모든 cost 가 ∞ 라 첫 delete_min 에서 아무 노드나 나옵니다. 보통은 시작 노드 r 의 cost[r] = 0 으로 두어 r 이 먼저 나오게 합니다. 수업에서 이 줄이 나오는지 확인해 주세요. (교재 일반형 기준 추측)')
shtml += f'''
    <h3>수도코드를 파이썬 형태로 — 초기화</h3>
    {CODE5}
    {TAB5}
    {WARN5}
    {EXTRA5}'''
sraw += '''

그 예제 그래프 가져와서 수도코드를 파이썬의 형태로 적어보겠음
(프림알고리즘 수도코드임)

1. for each node v:
        cost[v] = math.inf     #무한대라는 뜻임
        E[v] = None    #처음에는 안 정해져있음
        F[v] = False     #F 는 지금까지 고려한 노드 집합인데 리스트로 고려했으면 1(True), 고려안했으면 0(false)인 리스트로 표현할거임.
2. T = [ ]         # T는 Mst를 구성하는 엣지 집합(아직 추가한거 없음)
3. Q = Heap(V, cost)      #cost는 인덱스값이고 이 값을 기준으로 민힙을 만들어서 리스트로 저장하는 Q라는 리스트를 선언한거임'''
M['SECTIONS'].append((sid, stitle, stars, shtml, sraw))
M['KEYS'] += ['Prim 초기화: cost = ∞, E = None, F = False (불리언 리스트), T = [], Q = cost 를 키로 한 min heap.']
M['CHECKS'] += ['초기화 3줄 (cost · E · F, T, Q) 의미']
M['TERMS'] += [('키', 'key', '힙에서 정렬 기준이 되는 값. 여기서는 cost[v].')]
