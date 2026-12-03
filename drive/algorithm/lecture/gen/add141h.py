# s5 에 a ~ i 예제 라운드별 추적 (수업 라운드 1 ~ 5 + 보충 6 ~ 9)
from graph9 import GW, GP, ek
sid, stitle, stars, shtml, sraw = M['SECTIONS'].pop()
assert sid == 's5'
INF = float('inf')
fmt = lambda c: '∞' if c == INF else str(int(c))
ADJ = {v: [] for v in GP}
for (a, b), w in GW.items(): ADJ[a].append((b, w)); ADJ[b].append((a, w))

def simulate(order_tie=('c', 'h')):
    """while 문 한 바퀴마다 상태 기록. 동점(c, h 모두 8)은 수업대로 c 먼저"""
    cost = {v: INF for v in GP}; E = {v: None for v in GP}; F = set(); T = []
    rounds = []
    for k in range(len(GP)):
        Q = [v for v in GP if v not in F]
        if k == 0: v = 'a'   # 수업: 전부 ∞ 일 때 a 가 뽑혔다고 가정
        else:
            m = min(cost[x] for x in Q)
            cand = [x for x in Q if cost[x] == m]
            v = order_tie[0] if set(order_tie) <= set(cand) else sorted(cand)[0]
        before_cost, before_E = dict(cost), dict(E)
        F.add(v); added = None
        if E[v] is not None: added = (E[v], v); T.append(added)
        checks = []
        for w, wt in sorted(ADJ[v]):
            if w in F: checks.append((w, wt, None, 'F 안 → 건너뜀')); continue
            if wt < cost[w]:
                checks.append((w, wt, cost[w], 'upd')); cost[w] = wt; E[w] = v
            else: checks.append((w, wt, cost[w], 'keep'))
        rounds.append(dict(v=v, key=before_cost[v], added=added, F=set(F), T=list(T),
                           cost=dict(cost), E=dict(E), checks=checks))
    return rounds
R = simulate()
assert [r['v'] for r in R] == ['a', 'b', 'c', 'i', 'f', 'g', 'h', 'd', 'e']
assert sum(GW[ek(*e)] for e in R[-1]['T']) == 37
# 수업 필기와 대조
assert R[1]['cost']['c'] == 8 and R[1]['cost']['h'] == 8 and R[1]['E']['h'] == 'a'
assert (R[2]['cost']['d'], R[2]['cost']['f'], R[2]['cost']['i']) == (7, 4, 2)
assert (R[3]['cost']['h'], R[3]['cost']['g']) == (7, 6)
assert (R[4]['cost']['g'], R[4]['cost']['d'], R[4]['cost']['e']) == (2, 7, 10)

OX, OY = 40, 40   # 꼬리표 자리 확보용 여백
TAG = {'a': (-30, 34), 'b': (-58, -46), 'c': (-26, -46), 'd': (6, -46), 'e': (-26, 30), 'f': (6, 28), 'g': (-26, 28), 'h': (-58, 28), 'i': (-70, -12)}
def pfig(r=None, title=''):
    """r: 라운드 기록. None 이면 초기 상태"""
    if r is None:
        F, T, v, cost, E, upd, keep, added = set(), [], None, {x: INF for x in GP}, {x: None for x in GP}, set(), set(), None
    else:
        F, T, v, cost, E, added = r['F'], r['T'], r['v'], r['cost'], r['E'], r['added']
        upd = {w for w, _, _, s in r['checks'] if s == 'upd'}
        keep = {w for w, _, _, s in r['checks'] if s == 'keep'}
    Tset = {ek(*e) for e in T}
    o = [f'<svg width="100%" viewBox="0 0 740 420" role="img" style="display:block;max-width:640px;margin:0 auto"><title>{title}</title><g transform="translate({OX},{OY})">']
    for (a, b), w in GW.items():
        (x1, y1), (x2, y2) = GP[a], GP[b]; e = (a, b)
        other = b if a == v else (a if b == v else None)
        if added and e == ek(*added): st, col = 'stroke="#16A34A" stroke-width="6"', '#16A34A'
        elif e in Tset: st, col = 'stroke="var(--accent)" stroke-width="5"', 'var(--accent)'
        elif other in upd: st, col = 'stroke="#EA580C" stroke-width="3"', '#EA580C'
        elif other in keep: st, col = 'stroke="#9CA3AF" stroke-width="2.4" stroke-dasharray="3 5"', '#6B7280'
        else: st, col = 'stroke="var(--line)" stroke-width="1.6"', 'var(--ink-3)'
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {st}/>')
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        o.append(f'<rect x="{mx-11}" y="{my-10}" width="22" height="19" rx="4" fill="var(--bg)"/><text x="{mx}" y="{my+5}" font-size="13" font-weight="700" text-anchor="middle" fill="{col}">{w}</text>')
    for x, (px, py) in GP.items():
        if x == v: fill, stroke = '#BBF7D0', '#16A34A'
        elif x in F: fill, stroke = '#DBEAFE', '#2563EB'
        else: fill, stroke = '#FEF3C7', '#B45309'
        o.append(f'<circle cx="{px}" cy="{py}" r="20" fill="{fill}" stroke="{stroke}" stroke-width="{3 if x == v else 2}"/><text x="{px}" y="{py+5}" font-size="15" font-weight="800" text-anchor="middle" fill="#111">{x}</text>')
        if x in F and x != v: continue
        dx, dy = TAG[x]; tx, ty = px + dx, py + dy
        lab = (fmt(cost[x]) + (f' ({E[x]})' if E[x] else '')) if x != v else 'v'
        hot = x in upd
        wdt = 52
        bg = '#FDE68A' if hot else ('#BBF7D0' if x == v else 'var(--bg)')
        bd = '#B45309' if hot else ('#16A34A' if x == v else '#9CA3AF')
        o.append(f'<rect x="{tx}" y="{ty}" width="{wdt}" height="20" rx="4" fill="{bg}" stroke="{bd}" stroke-width="1.5"/><text x="{tx+wdt/2}" y="{ty+15}" font-size="13" font-weight="700" text-anchor="middle" fill="#111">{lab}</text>')
    o.append('</g></svg>')
    return ''.join(o)

LEGEND = '''<div class="legend" style="display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.86em;margin:.4em 0 .8em">
<span><b style="color:#16A34A">●</b> 이번에 꺼낸 v</span><span><b style="color:#2563EB">●</b> F (이미 고려)</span><span><b style="color:#B45309">●</b> 아직 힙 Q 안</span>
<span><b style="color:#16A34A">━</b> 이번에 T 에 추가</span><span><b style="color:var(--accent)">━</b> 이미 T</span><span><b style="color:#EA580C">━</b> 확인 → 갱신</span><span><b style="color:#9CA3AF">┅</b> 확인 → 갱신 안 함</span>
<span>꼬리표 <code>8 (b)</code> = cost 8, E = b · <span style="background:#FDE68A;padding:0 4px">노랑</span> = 이번에 바뀜</span></div>'''

def round_html(i, r, extra=False):
    rows = []
    for w, wt, old, s in r['checks']:
        if s.startswith('F'): rows.append([w, str(wt), '—', 'F[w] = True → 건너뜀'])
        elif s == 'upd': rows.append([w, str(wt), fmt(old), f'<b>{wt} &lt; {fmt(old)} → cost[{w}] = {wt}, E[{w}] = {r["v"]}</b>'])
        else: rows.append([w, str(wt), fmt(old), f'{wt} ≥ {fmt(old)} → 그대로 (E[{w}] = {r["E"][w]})'])
    addtxt = f'E[{r["v"]}] = {r["added"][0]} → T 에 <b>({r["added"][0]}, {r["v"]})</b> 추가' if r['added'] else f'E[{r["v"]}] = None → if 통과 (T 추가 없음)'
    Q = sorted([x for x in GP if x not in r['F']], key=lambda x: (r['cost'][x], x))
    qtxt = ', '.join(f'{x} {fmt(r["cost"][x])}' for x in Q) or '(비어 있음 → while 종료)'
    Tsum = sum(GW[ek(*e)] for e in r['T'])
    head = f'while {i} 번째' + (' <span style="font-size:.75em;background:#6B7280;color:#fff;padding:1px 6px;border-radius:4px;vertical-align:middle">보충</span>' if extra else '')
    return f'''<h4>{head} — v = {r["v"]} (cost {fmt(r["key"])})</h4>
    <div class="fig">{pfig(r, f"while {i}")}</div>
    <ol class="steps"><li><code>v = Q.delete_min()</code> → <b>{r["v"]}</b>, <code>F[{r["v"]}] = True</code></li><li>{addtxt}</li><li>{r["v"]} 에 붙은 간선 확인</li></ol>
    {table(['w', 'cost(' + r['v'] + ', w)', 'cost[w] 전', '결과'], rows)}
    <p style="font-size:.9em;color:var(--ink-2)">힙 Q (cost 순): {qtxt}<br>T = {{ {", ".join(f"({a}, {b})" for a, b in r["T"])} }} — 합 {Tsum}</p>'''

TIE = call('ask', '동점일 때 (c 8, h 8)', 'min heap 에서 c 와 h 가 둘 다 8 이면 어느 쪽이 나올지는 힙 구현에 따라 다릅니다. 수업처럼 c 를 먼저 꺼내도, h 를 먼저 꺼내도 MST 비용은 37 로 같습니다. (Prim 은 컷의 최소 간선이면 어느 것을 골라도 정답)')
FIX = call('warn', '필기 확인 · 채운 부분', '''<ul>
<li>"T 에 (E[v], v) 를 포함 <b>(a, v)</b>" → <b>(a, b)</b> 입니다. 이때 v = b.</li>
<li>"4가 새로운 v가 되고 (b)" → v 는 노드 <b>b</b>, 4 는 b 의 cost (힙의 키) 입니다.</li>
<li>b 의 이웃에 <b>a</b> 도 있지만 F[a] = True 라 건너뜀 — c, i, f 라운드도 같은 식으로 F 안 이웃 (b, c, …) 은 건너뜁니다.</li>
<li>i, f 라운드에서 빠진 줄 <code>F[i] = True</code>, <code>F[f] = True</code> 를 채웠습니다.</li>
<li>i 라운드에서 h 가 8 → 7 로 바뀌면서 <b>E[h] 도 a → i</b> 로 바뀝니다. (필기의 "E[h] = i" 와 같음)</li>
<li>f 라운드의 d: cost(f, d) = 14 ≥ 7 → 그대로, E[d] = c 유지.</li>
</ul>''')
body = [f'''
    <h3>예제 추적 — while 한 바퀴씩</h3>
    {LEGEND}
    <h4>시작 — 초기화 직후</h4>
    <div class="fig">{pfig(None, "초기 상태")}</div>
    <p style="font-size:.9em;color:var(--ink-2)">모든 cost = ∞, E = None, F = 전부 False, T = [ ]</p>''']
for i, r in enumerate(R, 1):
    body.append(round_html(i, r))
    if i == 2: body.append(TIE)
    if i == 5:
        body.append(FIX)
        body.append(call('warn', '필기 확인 — 6 ~ 9 번째 while', '''<ul>
<li><b>g 가 뽑힌 이유는 알파벳 순이 아니라 cost 가 가장 작아서</b> 입니다. 이때 힙: g 2, h 7, d 7, e 10 → 최소 2 인 g. 알파벳(위에 있는) 순은 cost 가 같을 때만 쓰는 임의 규칙입니다.</li>
<li><b>h 라운드가 빠졌습니다 (중요).</b> g 를 꺼낸 뒤 h 가 1 이 되므로 다음 delete_min 은 d (7) 가 아니라 <b>h (1)</b> 입니다. h 를 꺼내 <b>(g, h) 1</b> 을 T 에 넣고, h 의 이웃 a, b, i, g 는 전부 F 라 갱신 없음. 그 다음이 d, e 입니다.</li>
<li>h 라운드를 빼면 T 간선이 7 개 (n − 1 = 8 이 아님), 합 36 이 되어 틀립니다. <b>while 은 노드 수 n = 9 번</b> 돈다는 것으로 검산할 수 있습니다.</li>
</ul>'''))
body.append(table(['while', 'v (cost)', 'T 에 추가', '갱신된 노드'], [
    [str(i), f'{r["v"]} ({fmt(r["key"])})', f'({r["added"][0]}, {r["added"][1]}) {GW[ek(*r["added"])]}' if r['added'] else '—',
     ', '.join(f'{w} → {wt} ({r["v"]})' for w, wt, _, s in r['checks'] if s == 'upd') or '—'] for i, r in enumerate(R, 1)]))
body.append('<p><b>while 9 번 = 노드 9 개, T 간선 8 개 = n − 1, 합 4 + 8 + 2 + 4 + 2 + 1 + 7 + 9 = 37</b> (13-2 결과와 같음)</p>')
shtml += ''.join(body)
sraw += '''

자 그러면 예제에서 a가 v로 결정이 되고(cut은 a와 나머지 사이에 선이 생김) 
v 반대편은 없으니까 if 통과되고
w는 b가 되고 (v,w)는 4니까
F[w] == false가 맞고
cost[w]도 무한대인데 더 작은 4로 업데이트가 됨
모든 엣지마다 해주는 거기 때문에 (a, h)도 봐야함. cost[h]는 8이 되고

여기까지가 한 번에 와일문임

이제 그 다음 while을 가야함
이제는 min heap에서 작은 애를 뽑아.
4가 새로운 v가 되고(b)
E[v] = a로 갱신이 돼있는데
그렇기 때문에 if문에 들어가짐
그래서 T에 (E[v], v)를 포함해야함(a,v)

새롭게 추가된 v에 대해서 모든 인접한 엣지를 고려해야함
c까지랑 h까지 있는데 각각 값을 갱신해주면 됨
c는 무한대에서 8로 바뀌고 E[c] = b가 됨(8을 유발한건 b)
h는 11로 바뀌는게 아닌 8보다 커서 갱신되지 않고 그대로 8이 되고 E[h] = a로 남게 됨

이걸 계속 반복해주면

또 다시 while문으로 돌아오게되면
다음 min heap을 꺼내고 둘다 8이니까 위에 있는 c가 v가 된다고 해보자
그렇다면 F[c]도 True가 되고
그럼 b-c도 T에 추가되고
인접한 선들 i f d 갱신을 봐야해. 빠르게 보면
d는 7이 되고 E[d] = c
f는 4가 되고 E[f] = c
i 2 E[i] = c

또 다시 돌아가서 min heap을 꺼냄
i가 v가 되고 
E[i]가 none 이 아니기 때문에
c-i가 T에 포함됨
새롭게 고려해야할 h g를 봐야하고
h는 7이 되고 E[h] = i
g는 6이 되고 E[g] = i가 되는거임

while 또 돌면
f가 v가 돼서 꺼내지고
E[f] !=none이니까 c-f가 T에 들어가고
인접한 g d e 노드를 보면 g는 2, E[g] = f
d 그대로
e는 10으로 변경 E[e] = f
이렇게 되고 또 while을 돌아

while문 다 돌면 알파벳 빠른 기준으로 하면(위에있는)
새로운 v는 g가 되고
edge g-f가 T에 들어가고
h가 1로 바뀌고 E[h] = g로 갱신됨

그 다음 와일문 돌면
d 선택
c-d T에 추가
갱신은 e가 9가 되고 E[e] = d

한번 더 돌면
e선택
d-e가 포함되고 끝남'''
M['SECTIONS'].append((sid, stitle, stars, shtml, sraw))
M['KEYS'] += ['예제 추적: a → b → c → i → f → g → h → d → e 순으로 꺼냄, T 합 37. 꺼낸 노드의 이웃 중 F 밖이고 간선이 더 싸면 cost · E 갱신.']
M['KEYS'] += ['시험 대비: 그래프가 주어지면 while 한 바퀴마다 v · T 추가 · 이웃 cost/E 갱신 을 표로 채울 수 있어야 함. 검산: while n 번, T 간선 n − 1 개.']
M['CHECKS'] += ['a ~ i 예제를 while 한 바퀴씩 cost · E · T 손으로 추적']
