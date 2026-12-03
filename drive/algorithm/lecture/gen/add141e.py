from graph9 import gfig
M['SECTIONS'].append(('s5', '코드 자세히 — 예제 그래프 (a ~ i)', '★★★', f'''
    <p>코드를 자세히 보기 위해 지난 시간 (13-2) 의 a ~ i 그래프를 그대로 사용.</p>
    <div class="fig">{gfig(title="예제 그래프", note="13-2 와 같은 그래프 — 노드 9개, 간선 14개, MST 비용 37")}</div>''',
'''우리가 min heap을 이용할건데 
delete_min도 사용해야하고(가장 비용이 작은 노드를 빼내기 위해서(루트노드를 빼내고 재정렬)
decrease_key 라는 함수도 사용
cost[v]가 갱신이 되면 힙에서 힙에 맞게 위치를 바꿔주는 함수임

그럼 이제 코드를 자세히 들여다봄

지난시간에 우리가 사용했던 a~i까지 있떤 그래프 계속 사용할거임. 이번에도 가져와야해'''))
M['KEYS'] += ['min heap 함수: <b>delete_min</b> (루트 = cost 최소 노드를 빼고 재정렬), <b>decrease_key</b> (cost[v] 가 작아지면 힙 안 위치 조정).']
M['CHECKS'] += ['delete_min · decrease_key 역할']
M['TERMS'] += [('delete_min', '—', 'min heap 의 루트(최솟값)를 빼내고 재정렬.'), ('decrease_key', '—', '값이 작아진 원소를 힙 조건에 맞게 위로 옮김.')]
