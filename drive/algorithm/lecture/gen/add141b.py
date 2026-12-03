from graph9 import GW, gfig, ek
def prim_trace(start='a', prefer=(('b','c'),)):
    F = [start]; T = []; rows = []
    while len(T) < 8:
        cross = [e for e in GW if (e[0] in F) != (e[1] in F)]
        m = min(GW[e] for e in cross); cands = [e for e in cross if GW[e] == m]
        e = next((c for c in cands if c in prefer), cands[0])
        u, v = (e[0], e[1]) if e[0] in F else (e[1], e[0])
        T.append(e); F.append(v); rows.append((u, v, GW[e], len(cands) > 1, list(F)))
    return T, rows
PT, PR = prim_trace()
assert sum(GW[e] for e in PT) == 37 and len(PT) == 8
CODE2 = codebox("Prim — 큰 그림", r"""
T = {}                                   # MST 의 간선
F = {r}                                  # 시작 노드 r 하나 (보충: 아래 참고)
while |T| < n − 1:                       # 간선이 n − 1 개가 될 때까지
    find min edge (u, v) s.t.            # s.t. = such that (~ 를 만족하는)
        u ∈ F, v ∈ V − F                 # 한 끝은 F, 다른 끝은 V − F = 컷의 간선
                                         # → 컷 중 비용이 가장 적은 간선
    T = T ∪ {(u, v)}                     # 그 간선을 MST 에 포함
    F = F ∪ {v}                          # v 를 F 에 추가
return T                                 # MST = G(V, T)
""")
WARN2 = call("warn", "필기 확인", '① <b>s.t. 는 "search that" 이 아니라 "such that"</b> (~ 를 만족하는) 의 약자입니다. 수학에서 조건을 붙일 때 씁니다. ② "u ㅌ F, V ㅌ V − F" → <b>u ∈ F, v ∈ V − F</b> (ㅌ 은 ∈, 뒤쪽 V 는 소문자 v). ③ 판서는 F = {} 로 시작했는데, 그러면 첫 반복에서 u ∈ F 인 간선이 없습니다. 그래서 위 코드는 <b>F = {r} (시작 노드 하나)</b> 로 적었습니다 (보충).')
ptab = [[str(i + 1), f'({u}, {v})', str(w) + (' (동점)' if tie else ''), '{' + ', '.join(F) + '}', str(i + 1)] for i, (u, v, w, tie, F) in enumerate(PR)]
M['SECTIONS'].append(('s2', 'Prim 의 큰 그림 pseudocode', '★★★', f'''
    <dl class="def"><dt>T</dt><dd>MST 를 구성하는 간선의 set. {{}} 에서 시작해 간선을 하나씩 넣음</dd>
    <dt>|T| = n − 1</dt><dd>간선이 n − 1 개가 되면 MST 완성 (신장 트리의 간선 수, 13-2 02)</dd></dl>
    {CODE2}
    <p>return 한 T 로 만든 그래프 <b>G(V, T)</b> 가 MST — 원래 그래프 G(V, E) 에서 E 대신 찾은 간선 set T 를 쓴 것.</p>
    <h3>예제 그래프에 적용 (a 시작, 동점은 b − c)</h3>
    {table(['반복', '고른 (u, v)', '가중치', 'F', '|T|'], ptab)}
    <p>|T| = 8 = n − 1 (n = 9) 에서 while 종료 → 합 37 (13-2 10 과 같은 결과).</p>
    {WARN2}''',
'''T = {}
T는 MST를 구성하는 엣지(이 엣지를 하나씩 집어넣을 것임)
|T| = n-1 이면 MST가 완성된 것임

(지난시간 내용이면 굳이 또 안적어도 되기는해. 지금도 리뷰같은 느낌이라서)

그리고 내가 질문이 있으면 그 질문에 대한 답을 먼저 하고 코드 작성해줘

수도코드 한번 적어보면
while |T| < n-1:
    find min edge(u, v) s.t (search that에 약자라고 하심. 설명이 나온대)
        u ㅌ(집합기호. 속한다)F, VㅌV-F
        컷 중 비용이 가장 적은 애를 골라서 MST에 포함시키면 됨
    T = T 합집합 {(u,v)}
    F = F 합집합 {v}
return T

이렇게 하면 MST가 완성이 됨
그러면 return T하면 MST = G(V, T)   (E 대신 우리가 찾은 엣지 T를 집합으로 쓰면 이게 최소신장트리가 됨)

이게 큰 그림에서의 수도코드는 이게 끝
근데 이걸 어떻게 구현할건지에 대해서 더 생각을 해볼것임'''))
M['KEYS'] += ['<b>T</b> = MST 간선 set ({} 시작), <b>|T| = n − 1</b> 이면 완성. pseudocode: while |T| &lt; n − 1 → 컷 (u ∈ F, v ∈ V − F) 의 최소 간선 → T ∪ {(u, v)}, F ∪ {v} → return T (MST = G(V, T)).']
M['CHECKS'] += ['Prim 큰 그림 pseudocode 빈칸', 's.t. = such that', '예제 a 시작 반복 표']
M['TERMS'] += [('T', '—', 'MST 를 구성하는 간선의 set.'), ('s.t.', 'such that', '"~ 를 만족하는". 조건을 붙일 때 쓰는 약자.'), ('∈', 'element of', '집합에 속한다. u ∈ F = u 는 F 의 원소.'), ('∪', 'union', '합집합.')]
M['VOCAB'] += [('such that', '/sʌtʃ ðæt/', 'conj.', '~ 를 만족하는', 'Find an edge (u, v) <b>such that</b> u ∈ F.', 'u ∈ F 를 만족하는 간선 (u, v) 를 찾아라.')]
