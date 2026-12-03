# s5 에 반복 부분 (4 ~ 5) + a 를 꺼낸 첫 라운드
from graph9 import gfig, GW
sid, stitle, stars, shtml, sraw = M['SECTIONS'].pop()
assert sid == 's5'
CODE6 = codebox('Prim 수도코드 → 파이썬 형태 (반복 4 ~ 5)', r"""
# 4. 힙에 노드가 남아 있는 동안 반복 (노드 n 개 → n 번)
while Q is not empty:
    # cost 가 가장 작은 노드를 꺼냄
    v = Q.delete_min()
    # 고려했으니 F 에 넣음
    F[v] = True

    # 첫 노드만 E[v] = None (이어줄 상대가 없음)
    if E[v] != None:
        # F 와 v 를 잇던 간선을 MST 에 추가
        T.append((E[v], v))

    # v 에 붙어 있는(incident) 간선 (v, w) 를 모두 확인
    for each edge (v, w) incident to v:
        # w 가 아직 F 밖이고, v 를 거치는 게 더 싸면 갱신
        # cost(v, w) = 간선 가중치 (cost[w] 와 다른 것)
        if F[w] == False and cost(v, w) < cost[w]:
            cost[w] = cost(v, w)
            # 작아진 cost 에 맞게 힙 안 위치 조정
            Q.decrease_key(w, cost[w])
            # w 를 F 와 잇는 간선의 F 쪽 끝 = v
            E[w] = v

# 5. MST 간선 집합 반환
return T
""", tag='python')
WARN6 = call('warn', '필기 확인', '''<ul>
<li><code>Q..delete_min()</code> → <code>Q.delete_min()</code> (점 하나 오타)</li>
<li><b>"while Q is not empty = |T| &lt; n−1"</b> 은 정확히 같지 않습니다. 힙에서 노드를 하나씩 빼므로 반복은 <b>n 번</b> 돕니다. 첫 번째로 꺼낸 노드는 E[v] = None 이라 간선을 안 넣으므로, 끝났을 때 T 에 들어간 간선은 <b>n − 1 개</b> 가 됩니다. 결과는 같지만 반복 횟수는 n 입니다.</li>
<li><code>cost(v, w)</code> (소괄호) = 간선 가중치, <code>cost[w]</code> (대괄호) = w 와 F 를 잇는 최소 비용. 필기대로 서로 다른 것입니다.</li>
<li>"a 가 뽑혔다고 가정" — 처음엔 cost 가 전부 ∞ 로 같아서 어느 노드가 나올지 정해져 있지 않기 때문입니다. 앞의 보충처럼 cost[a] = 0 으로 두면 a 가 확실히 먼저 나옵니다.</li>
</ul>''')
# a 를 꺼낸 직후: b, h 갱신
INF = '∞'
upd = sorted([(b if a == 'a' else a, w) for (a, b), w in GW.items() if 'a' in (a, b)])
assert upd == [('b', 4), ('h', 8)]
FIG6 = gfig(F=('a',), title='a 를 꺼낸 뒤', note='F = {a} — a 에 붙은 간선 (a, b) 4, (a, h) 8 로 b, h 의 cost 갱신')
TAB6 = table(['노드', 'cost 전 → 후', 'E 전 → 후'], [
    ['a', '∞ (꺼냄)', 'None → T 에 안 넣음'],
    ['b', '∞ → <b>4</b>', 'None → <b>a</b>'],
    ['h', '∞ → <b>8</b>', 'None → <b>a</b>'],
    ['나머지 (c ~ g, i)', '∞ 그대로', 'None 그대로'],
])
shtml += f'''
    <h3>수도코드를 파이썬 형태로 — 반복</h3>
    {CODE6}
    {WARN6}
    <h3>예제: a 가 먼저 뽑혔을 때 (첫 라운드)</h3>
    <div class="fig">{FIG6}</div>
    {TAB6}
    <p>다음 라운드에서는 힙 루트가 cost 4 인 b → (a, b) 가 T 에 들어갑니다. (전체 진행은 2번 섹션 표와 같습니다.)</p>'''
sraw += '''

그렇다면 아까 그 예제 기준으로 모든 노도는 무한대이고 E[v]도 None에서 시작함

4. while Q is not empty:    #내가 써먹을 수 있는 노드들이 남았다면(|T|<n-1)
        v = Q..delete_min()
        F[v] = True     #고려했으니까 트루로 바꿈

아까 예제 보면
delete min 하면 노드 하나 튀어나올건데 그게 a라고 해보면
그게 방금 꺼낸 v이고 F[v] = True가 된거임(a가 뽑혔다고 가정)

        if E[v] != None:     #내가 고른 노드 반대편에 누가 있다면
            T.append((E[v], v))
        for each edge(v, w) incident to v:
            if F[w] == False and cost(v,w) < cost[w] :      #cost(v,w)는 아까 본 cost[v]가 아니고 그냥 weight임
                cost[w] = cost(v,w)
                Q.decrease_key(w, cost[w])
                E[w] = v
                
5. return T'''
M['SECTIONS'].append((sid, stitle, stars, shtml, sraw))
M['KEYS'] += ['반복: delete_min → F[v] = True → E[v] 가 있으면 (E[v], v) 를 T 에 → 이웃 w 중 F 밖이고 더 싸면 cost · E 갱신 + decrease_key. 반복 n 번, T 간선 n − 1 개.']
M['CHECKS'] += ['while 문 한 바퀴 흐름 (delete_min → T 추가 → 이웃 갱신)', 'cost(v, w) 와 cost[w] 차이']
M['TERMS'] += [('인접한 / 붙어 있는', 'incident', '간선이 그 노드를 끝점으로 가짐. "edge incident to v" = v 에 붙은 간선.')]
