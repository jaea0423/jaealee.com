"""14주차 2차시 — Kruskal 알고리즘 (MST 마지막, 기말 범위 끝)"""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lec import *
from graph9 import GW, GP, ek

# ── 수업에서 본 순서 (비용 오름차순, 동점은 수업에서 본 순서 그대로) ──
ORDER = [('g', 'h'), ('c', 'i'), ('f', 'g'), ('c', 'f'), ('a', 'b'), ('g', 'i'), ('h', 'i'), ('c', 'd'),
         ('b', 'c'), ('a', 'h'), ('d', 'e'), ('e', 'f'), ('b', 'h'), ('d', 'f')]
ORDER = [ek(*e) for e in ORDER]
assert sorted(ORDER) == sorted(GW) and [GW[e] for e in ORDER] == sorted(GW.values())   # 오름차순이 맞는지 확인
SAY = {('g', 'h'): 'h − g', ('c', 'i'): 'c − i', ('f', 'g'): 'g − f', ('c', 'f'): 'c − f', ('a', 'b'): 'a − b', ('g', 'i'): 'i − g',
       ('h', 'i'): 'h − i', ('c', 'd'): 'c − d', ('b', 'c'): 'b − c', ('a', 'h'): 'a − h', ('d', 'e'): 'd − e'}   # 필기에서 부른 이름
PAL = [('#DBEAFE', '#2563EB'), ('#DCFCE7', '#16A34A'), ('#FCE7F3', '#DB2777'), ('#EDE9FE', '#7C3AED')]   # 트리 색 (연한 색, 진한 색)

def simulate():
    """간선을 하나씩 보며 기록. 사이클 검사는 '두 끝이 같은 트리에 있는가' 로 계산 (수업의 c 에 해당하는 부분)"""
    comp = {v: v for v in GP}; col = {}; mst = []; steps = []; free = list(range(len(PAL)))
    for e in ORDER:
        u, v = e
        if comp[u] == comp[v]:
            steps.append(dict(e=e, add=False, mst=list(mst), comp=dict(comp), col=dict(col)))
        else:
            A = [x for x in GP if comp[x] == comp[u]]; B = [x for x in GP if comp[x] == comp[v]]
            big, small = (A, B) if len(A) >= len(B) else (B, A)
            cb, cs = comp[big[0]], comp[small[0]]
            if cb not in col: col[cb] = col.pop(cs) if cs in col else free.pop(0)   # 색은 큰 쪽 것을 유지
            elif cs in col: free.insert(0, col.pop(cs))
            for x in small: comp[x] = cb
            mst.append(e)
            steps.append(dict(e=e, add=True, mst=list(mst), comp=dict(comp), col=dict(col)))
        if len(mst) == len(GP) - 1: break
    return steps
ST = simulate()
assert [s['add'] for s in ST] == [True, True, True, True, True, False, False, True, True, False, True]   # 필기와 대조
assert sum(GW[e] for e in ST[-1]['mst']) == 37 and len(ST[-1]['mst']) == 8
def ntree(s): return len(set(s['comp'].values()))
assert [ntree(s) for s in ST] == [8, 7, 6, 5, 4, 4, 4, 3, 2, 2, 1]
def members(s, root): return ''.join(x for x in sorted(GP) if s['comp'][x] == root)
assert members(ST[3], ST[3]['comp']['c']) == 'cfghi' and members(ST[7], ST[7]['comp']['c']) == 'cdfghi' and members(ST[8], ST[8]['comp']['c']) == 'abcdfghi'

def kfig(s=None, title='', note=''):
    """트리(같은 묶음)를 색 범위로 감싸서 그림. s = None 이면 처음 상태 (트리 9개)"""
    comp = s['comp'] if s else {v: v for v in GP}; col = s['col'] if s else {}
    mst = set(s['mst']) if s else set(); cur = s['e'] if s else None; add = s['add'] if s else None
    o = [f'<svg width="100%" viewBox="0 0 660 {366 if note else 336}" role="img" style="display:block;max-width:600px;margin:0 auto"><title>{title}</title>']
    # 1) 트리 범위 (연한 색 덩어리): 트리 간선을 굵게 + 노드 둘레 원
    for e in GW:
        if e in mst:
            (x1, y1), (x2, y2) = GP[e[0]], GP[e[1]]
            o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{PAL[col[comp[e[0]]]][0]}" stroke-width="62" stroke-linecap="round"/>')
    for v, (x, y) in GP.items():
        if comp[v] in col: o.append(f'<circle cx="{x}" cy="{y}" r="31" fill="{PAL[col[comp[v]]][0]}"/>')
    # 2) 간선
    for (a, b), w in GW.items():
        (x1, y1), (x2, y2) = GP[a], GP[b]; e = (a, b)
        if e == cur and add: st, tc = 'stroke="#16A34A" stroke-width="5.5"', '#16A34A'
        elif e == cur: st, tc = 'stroke="#DC2626" stroke-width="3" stroke-dasharray="7 5"', '#DC2626'
        elif e in mst: st, tc = f'stroke="{PAL[col[comp[a]]][1]}" stroke-width="4"', 'var(--ink-3)'
        else: st, tc = 'stroke="var(--line)" stroke-width="1.6"', 'var(--ink-3)'
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {st}/>')
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        o.append(f'<rect x="{mx-11}" y="{my-10}" width="22" height="19" rx="4" fill="#fff"/><text x="{mx}" y="{my+5}" font-size="13" font-weight="700" text-anchor="middle" fill="{tc}">{w}</text>')
    # 3) 노드
    for v, (x, y) in GP.items():
        f, sk = (('#fff', PAL[col[comp[v]]][1]) if comp[v] in col else ('#FEF3C7', '#B45309'))
        o.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{f}" stroke="{sk}" stroke-width="2.4"/><text x="{x}" y="{y+5}" font-size="15" font-weight="800" text-anchor="middle" fill="#111">{v}</text>')
    if note: o.append(f'<text x="330" y="354" font-size="13" text-anchor="middle" fill="var(--ink-2)">{note}</text>')
    o.append('</svg>'); return ''.join(o)

def trees_text(s):
    roots = []
    for x in sorted(GP):
        if s['comp'][x] not in roots: roots.append(s['comp'][x])
    big = ['{' + ', '.join(members(s, r)) + '}' for r in roots if len(members(s, r)) > 1]
    single = [members(s, r) for r in roots if len(members(s, r)) == 1]
    return ' '.join(big) + (' · 혼자: ' + ', '.join(single) if single else '')

ROWS = []
for i, s in enumerate(ST):
    e = s['e']
    ROWS.append([str(i + 1), SAY[e], str(GW[e]), '<b style="color:#16A34A">추가</b>' if s['add'] else '<b style="color:#DC2626">skip (사이클)</b>',
                 str(len(s['mst'])), str(ntree(s)), trees_text(s)])
FIGS = ''.join(
    f'<div class="fig">{kfig(s, title=f"{i+1}번째 간선", note=(f"{i+1}. {SAY[s["e"]]} ({GW[s["e"]]}) " + ("추가 → 트리 " + str(ntree(s)) + "개" if s["add"] else "→ 두 끝이 이미 같은 트리 → 사이클 → skip")))}</div>'
    for i, s in enumerate(ST))
CYC = {('g', 'i'): 'i − c − f − g − i', ('h', 'i'): 'h − g − f − c − i − h', ('a', 'h'): 'a − b − c − f − g − h − a'}

RAW0 = '''MST 알고리즘 중 마지막 크루스칼 알고리즘
여기까지가 시험범위 끝임
10일 14일 17일 21일
17일 : 기말
14일 21일 → 동영상 대체
근데 진도 끝나서
12월 10일 14일 21일 기말고사 범위 포함되는 것도 있음

(정정) 범위에 포함되는건 이전에 했던거 복습이나 심화 또는 범위 외
10일 14일 21일 온라인강의 대체는 맞는데 그 날 올라오는 강의가 아니라 그 3개에 해당하는 영상을 올려주신다는거고 시험 전에 날짜 관계 없이 3개가 올라오는거야. 이걸로 출석 대체'''
RAW1 = '''MST 성질 중 3번째 성질 : cycle property : 임의의 cycle의 최대비용 Edge는 MST에 포함되지 않는다.
이에 해당하는 크루스칼 알고리즘 Kruskal Algorithm을 배울거임
오늘도 이전에 했었던 그래프 예제 가지고 수업을 하실 것임'''
RAW2 = '''크루스칼 알고리즘(G = (V,E))

1. MST = { }    ← 여기에 MST에 포함될 엣지들을 선별하여 삽입할 것임
2. E의 엣지들을 비용의 오름차순으로 정렬(비용이 작은거부터 넣는게 좋기 때문에 오름차순인거임)

그래프로 따지면 h-g가 1이니까 이거부터 순차적으로 결정하게 될 것임.

3. (2에서 오름차순 정렬한 순서대로) for 각 엣지 e = (u, v):

              if MST 합집합 {e} has no cycle:
                   MST = MST 합집합 {e}    방금 넣은게 비용이 가장 큰 엣지일거기 때문(오름차순이기 때문)
              if |MST| == n-1 :
                  break

4. return MST'''
RAW3 = '''그래프 예제 보고 코드 기준으로 생각을 해보면
맨 처음에는 각각의 노드들을 하나의 서브트리라고 생각함
즉 각 노드를 트리라고 생각해 그냥
tree 집합 = forest 라고 말하는데
처음에는 노드 9개니까 트리가 9개 존재함
근데 엣지들을 연결해나가면 이 트리 개수가 줄어듦
전체가 1개의 트리가 될 때 까지 엣지를 계속 추가해주면 됨
맨 처음 시작은 코드 짤 때
각 노드를 1개씩만 포함하는 트리 9개가 있다고 생각하고
엣지를 계속 추가해서 전체가 한 트리가 될 때까지 하면 됨'''
RAW4 = '''그렇다면 비용이 가장 작은 h-g(1)을 먼저 포함하게 될 건데
그렇다면 이제 h랑 g가 하나로 묶이고
나머지 노드들은 그대로 각각 하나의 트리
(트리를 할 때 범위로 묶어주면 좋을 거 같아. 시각화할 때)
그러면 트리가 8개가 됨 엣지 하나 추가했으니까

비용 오름차순이니까 비용이 2인 것을 확인하면 c-i를 보게 되고 저것도 합쳐지게 됨
즉 c i 도 하나의 트리가 되면서 트리가 8개 → 7개

그 다음은 비용 2인 g-f를 보게 되고 h g f가 묶임
트리도 6개로 줄어듦(같은 2인데 c-i를 먼저 본 특별한 이유나 기준이 있나? 별로 중요하진 않을 거 같은데)

그 다음은 c-f를 보고 c i f g h가 하나의 트리가 됨

a-b 4를 보고 a b 가 한 트리가 되고
스탭바이스탭으로 시각화하면 좋을 거 같아

그 다음 i-g를 보는데 이걸 추가하면 사이클이 생기기 때문에 skip

h-i 보는데 이것도 추가하면 사이클이 생기기 때문에 skip

c-d를 보면 추가할 수 있음
그러면 트리에 포함이 되면서 c d i h g f가 하나의 트리로 묶임
그 다음 b-c 추가하면 a b c d i h g f 가 하나의 트리가 되고(뭘 먼저 추가할지는 그냥 상관 없대)

a-h 보면 사이클 생겨서 skip

d-e 추가하면 a~모든 노드 하나의 트리로 묶이게 됨

break에서 나오게 되면서 MST가 출력되면됨'''
RAW5 = '''메커니즘 봤으니까 수도코드 적을 거임
그 전에 수행시간 보면

|V| = n ,  |E| = m 이라고 하면
1번 과정은 O(1)
2번 과정은 오름차순이니까 heap sort나 merge sort 같은거 하면 O(n log n)이었는데 우리는 n개를 하는게 아닌 엣지를 정렬하는 것이기 때문에 비용은 O(m log m)(근데 전에 더 줄일 수 있다고 하지 않았나? 그건 다른거였나 힙이었나)
3번 과정은 각 엣지마다니까 for문이 m번 반복하고
여기서 중요한건 MST 합집합 {e} has no cycle : 이 있는데 사이클이 있는지 없는지 파악해야하는데 이걸 C만큼 걸린다고 하면
m*c만큼 걸리게 될 것임

즉 전체적으로는 O(m log m + mc) 이정도 소요됨(c가 얼마인지는 뒤에서 확인할 예정)'''

S0 = f'''
    <p>오늘 <b>Kruskal 알고리즘</b>이 MST 알고리즘의 마지막이고, <b>기말고사 범위의 끝</b>.</p>
    {table(['날짜', '내용'], [
        ['12/7 (월) · 오늘', 'Kruskal 알고리즘 — 새 진도는 여기까지'],
        ['12/10 · 12/14 · 12/21', '<b>온라인 강의 (동영상) 로 대체</b> — 영상 3개가 날짜와 관계없이 <b>시험 전에</b> 올라옴. 시청 = 출석 대체'],
        ['12/17 (목)', '<b>기말고사</b>'],
    ])}
    <p>영상 3개의 내용: 이전에 한 내용의 <b>복습 · 심화</b> (범위 안) 이거나 <b>범위 밖</b> 내용.</p>
    {call("warn", "필기 확인", "처음 필기의 '14일 21일 → 동영상 대체' 는 <b>10일 · 14일 · 21일 세 번 모두</b> 대체로 정정하셨습니다. 영상이 그 날짜에 올라오는 것이 아니라 시험 (17일) 전에 3개가 모두 올라옵니다.")}'''
S1 = f'''
    <p>MST 의 세 번째 성질 — <b>사이클 성질 (cycle property)</b>: 임의의 사이클에서 <b>비용이 최대인 간선</b>은 MST 에 포함되지 않는다.</p>
    <p>이 성질을 쓰는 알고리즘이 <b>Kruskal 알고리즘</b>. 예제는 지난 시간과 같은 그래프 (a ~ i, 간선 14개).</p>
    <div class="fig">{kfig(None, title="예제 그래프", note="노드 9개, 간선 14개 — 13-2 · 14-1 과 같은 그래프")}</div>
    {call("extra", "보충 — 성질이 그대로 성립하는 조건", "간선 비용이 <b>모두 다를 때</b> '최대 간선은 MST 에 없다' 가 그대로 성립합니다. 비용이 같은 간선이 있으면 최대 간선이 여러 개일 수 있어 '그 간선이 없는 MST 가 존재한다' 까지만 말할 수 있습니다 (이 예제도 2, 4, 7, 8 이 두 개씩). 수업에서 이 조건을 따로 말씀하셨는지는 필기에 없습니다.")}
    {call("extra", "보충 — Prim 과의 차이", "Prim 은 <b>컷 성질</b> (컷의 최소 간선은 MST 에 포함) 로 노드를 하나씩 F 에 붙였고, Kruskal 은 <b>사이클 성질</b> 로 간선을 싼 것부터 보면서 사이클을 만드는 간선을 버립니다. 둘 다 같은 MST 문제를 푸는 알고리즘입니다.")}'''
CODE = codebox('Kruskal 알고리즘 (G = (V, E))', r"""
# 1. MST 에 포함될 엣지를 골라 넣을 집합
MST = { }

# 2. E 의 엣지를 비용의 오름차순으로 정렬
#    (비용이 작은 것부터 넣는 것이 좋으므로)

# 3. 정렬한 순서대로 엣지를 하나씩 봄
for 각 엣지 e = (u, v):
    if MST ∪ {e} has no cycle:      # 사이클이 안 생기면
        MST = MST ∪ {e}             # e 를 MST 에 추가
    if |MST| == n - 1:              # 엣지 n − 1 개 = 트리 완성
        break

# 4.
return MST
""")
S2 = f'''
    {CODE}
    <p>예제에서는 h − g 가 비용 1 로 가장 작으므로 이것부터 차례로 결정.</p>
    {call("warn", "필기 확인 — '방금 넣은게 비용이 가장 큰 엣지' 의 위치", "이 설명은 <b>추가하는 줄이 아니라 버리는 경우</b>에 해당합니다. e 를 넣으면 사이클이 생기는 경우, 그 사이클의 나머지 간선은 모두 e 보다 먼저 (= 비용이 같거나 작을 때) 들어간 것입니다. 따라서 <b>e 가 그 사이클의 최대 비용 간선</b>이고, 사이클 성질에 따라 MST 에 넣지 않습니다. 추가하는 경우 (사이클 없음) 에는 사이클 성질을 쓸 일이 없습니다.")}
    {call("extra", "보충 — 왜 n − 1 개에서 멈추는가", "노드 n 개의 트리는 간선이 정확히 n − 1 개 (1학기 자료구조 · 이산수학의 트리 성질). 사이클 없이 n − 1 개를 골랐으면 이미 신장 트리이므로 남은 간선은 볼 필요가 없습니다. 예제에서는 9 − 1 = 8 개.")}'''
S3 = f'''
    <p>코드 기준으로 생각하면: 맨 처음에는 <b>노드 하나하나를 각각 하나의 트리</b>로 봄.</p>
    <dl class="def"><dt>forest</dt><dd>트리들의 집합. 처음에는 노드가 9개이므로 트리가 9개인 forest</dd></dl>
    <p>엣지를 하나 추가할 때마다 트리 두 개가 하나로 합쳐져 <b>트리 개수가 1 씩 줄어듦</b>. 전체가 <b>트리 1개</b>가 될 때까지 엣지를 추가.</p>
    <div class="fig">{kfig(None, title="처음 상태", note="처음: 노드 1개짜리 트리 9개 (MST = { })")}</div>
    {table(['추가한 엣지 수 |MST|', '트리 개수'], [['0', '9'], ['1', '8'], ['k', '9 − k (일반: n − k)'], ['8 (= n − 1)', '1 → 끝']])}'''
S4 = f'''
    <p>정렬한 순서대로 엣지를 하나씩 봄. <b>같은 색 범위 = 하나의 트리</b>, 초록 = 이번에 추가, 빨간 점선 = skip.</p>
    {table(['순서', '엣지', '비용', '판정', '|MST|', '트리 수', '트리 (2개 이상 묶인 것 · 혼자인 노드)'], ROWS)}
    <p>11번째 d − e 에서 |MST| = 8 = n − 1 → <b>break</b>. 남은 e − f (10), b − h (11), d − f (14) 는 보지 않음.</p>
    <p><b>MST</b> = {{{", ".join(SAY[e] for e in ST[-1]["mst"])}}}, 비용 합 = {" + ".join(str(GW[e]) for e in ST[-1]["mst"])} = <b>37</b> (14-1 Prim 결과와 같은 값).</p>
    {FIGS}
    {table(['skip 한 엣지', '추가했다면 생기는 사이클', '그 사이클의 최대 비용'], [[SAY[e], CYC[e], f'{GW[e]} (= {SAY[e]} 자신)'] for e in CYC])}
    {call("warn", "필기 확인 — 질문하신 것", "<b>같은 비용 2 인데 c − i 를 g − f 보다 먼저 본 기준</b>: 정해진 기준은 없습니다. 동점은 정렬 결과에 놓인 순서대로 볼 뿐이고 (수업에서도 '뭘 먼저 추가할지는 상관없다'), 어느 쪽을 먼저 봐도 <b>MST 의 비용 합은 같습니다</b>. 다만 동점이 있으면 고르는 간선 자체는 달라질 수 있습니다 (예: 8 에서 b − c 대신 a − h 를 먼저 보면 a − h 가 들어가고 b − c 가 skip — 14-1 의 Prim 동점과 같은 갈림).")}'''
assert ek('a', 'h') in GW
S5 = f'''
    <p>|V| = n, |E| = m 일 때 의사코드의 번호별 수행시간.</p>
    {table(['단계', '하는 일', '수행시간'], [
        ['1', 'MST = { }', 'O(1)'],
        ['2', '엣지 m 개를 오름차순 정렬 (heap sort · merge sort)', '<b>O(m log m)</b>'],
        ['3', 'for 문 m 번 × 사이클 검사 한 번에 c', '<b>O(m · c)</b>'],
        ['전체', '', '<b>O(m log m + m · c)</b>'],
    ])}
    <p>정렬 대상이 노드 n 개가 아니라 <b>엣지 m 개</b>이므로 O(n log n) 이 아니라 O(m log m). c (= "MST ∪ {{e}} 에 사이클이 있는가" 를 한 번 확인하는 시간) 가 얼마인지는 <b>뒤에서 확인할 예정</b>.</p>
    {call("warn", "필기 확인 — 질문하신 것", "<b>'전에 더 줄일 수 있다고 하지 않았나?'</b> — 정렬 자체는 비교 정렬로 O(m log m) 보다 줄일 수 없습니다. 기억하시는 것은 (추측) 14-1 의 <b>heap 을 한 번에 만드는 make heap 이 O(n)</b> 이라는 내용일 가능성이 큽니다. heap 을 만드는 것만 O(n) 이고, 거기서 최솟값을 차례로 다 꺼내 정렬하면 다시 O(n log n) 입니다.")}
    {call("extra", "보충 — O(m log m) = O(m log n)", "단순 그래프에서 m ≤ n(n − 1) / 2 &lt; n<sup>2</sup> 이므로 log m &lt; 2 log n. 상수 2 는 O 에서 무시 → O(m log m) 과 O(m log n) 은 같은 뜻입니다. Prim 의 O((m + n) log n) 과 비교할 때 씁니다.")}'''

RAW6 = """수도코드 적어보면
MST 합집합 {e} has no cycle은
우리 자료구조에서 union-find를 사용할건데

union find가 뭐냐면 어떤 요소가 집합 안에 포함되는지안되는지 쉽게 알려주는(또는 어떤 두 집합을 하나로 합칠 때 유용하게 사용할 수 있는 알고리즘) 알고리즘이었음
아무튼 자세히 몰라도 되지만 이 union find를 사용하면 최적화해서 cycle인지 아닌지 파악할 수 있음
union find를 이용은 하지만 자세히 다루진 않음 이미 배운거라. 알 필요도 없고

다시 그래프 예제 가져와서
코드 적어보면
def Kruskal(V, E):      #V랑 E는 주어짐
    T = [ ]    #MST의 엣지 집합을 하나씩 찾아서 트리에다가(T에다가) 넣을 거임
    for each v 집합기호 V:
        make-set(v)      # v라는 노드로 집합을 하나 만듦(Union find자료구조를 이용했을 때 나오는 함수임)
### 그러면 초기 상태 : {a} {b} {c} {d} {e} {f} {g} {h} {i} 로 됨
    sort E in non-decreasing order of weights      #엣지를 weight로 오름차순 정렬
    for each e = (u, v) in E:       #여기서 E는 이미 정렬된 작은 순서로 돌리는거임
        if find(u) != find(v):     #여기서 find(x)는 x 노드가 속한 집합(트리)를 반환해주는 함수임
        #즉 u가 속한 집합과 v가 속한 집합이 같은지를 보는거임. 같은 집합이면 추가했을 때 사이클이 생기고 같은 집합이 아니면 추가해도 사이클이 생기지 않음
            T.append(e)
             union(find(u), find(v))        # 두 집합(트리)를 union(합집합) 한다. (find가 노드가 포함된 집합을 찾아 반환하고 그 집합 두개를 union하면 합쳐짐)
        if {T} == n-1:
            break                         ## 이거 넣어주면 더 빨리 돌릴 수 있음(모든 for문을 다 돌지 않아도 되기 때문에 있어도 되고 없어도 되지만 더 효율적인 코드가 될 수 있음)
    return T"""
CODE6 = codebox('Kruskal 수도코드 (union-find 사용)', r"""
# V (노드), E (엣지) 는 주어짐
def Kruskal(V, E):
    # MST 의 엣지를 하나씩 찾아 넣을 리스트
    T = [ ]
    # 노드 v 하나로 된 집합을 만듦 (union-find 의 함수)
    for each v ∈ V:
        make-set(v)
    # 엣지를 weight 의 오름차순으로 정렬
    sort E in non-decreasing order of weights
    # 정렬된 순서 (작은 것부터) 로 엣지를 봄
    for each e = (u, v) in E:
        # u 가 속한 집합과 v 가 속한 집합이 다르면 (사이클 안 생김)
        if find(u) != find(v):
            T.append(e)
            # 두 집합 (트리) 을 하나로 합침
            union(find(u), find(v))
        # 엣지 n − 1 개면 끝 (없어도 되지만 더 빨리 끝남)
        if |T| == n - 1:
            break
    return T
""")
def setof(s_prev, x):
    comp = s_prev['comp'] if s_prev else {v: v for v in GP}
    return '{' + ', '.join(y for y in sorted(GP) if comp[y] == comp[x]) + '}'
ROWS6 = []
for i, st in enumerate(ST):
    u, v = SAY[st['e']].split(' − '); prev = ST[i - 1] if i else None
    ROWS6.append([str(i + 1), f'({u}, {v})', setof(prev, u), setof(prev, v), '다름' if st['add'] else '<b style="color:#DC2626">같음</b>',
                  f'T.append, union → {setof(st, u)}' if st['add'] else 'skip (사이클)'])
WARN6 = ("<ul>"
 "<li><b>if {T} == n-1</b> → <b>|T| == n − 1</b> (T 의 원소 개수) 입니다. 파이썬으로는 len(T) == n - 1.</li>"
 "<li><b>union-find 를 '알고리즘'</b> 이라고 적으셨는데, 정확히는 서로 겹치지 않는 집합들을 관리하는 <b>자료구조</b> (disjoint set) 입니다. make-set · find · union 이 그 자료구조의 연산입니다.</li>"
 "<li><b>find(x) 는 '집합을 반환'</b> — 수업 설명대로 이해하면 충분합니다. 실제 구현에서는 집합 전체가 아니라 그 집합의 <b>대표 원소 (루트)</b> 하나를 반환하고, 대표가 같으면 같은 집합입니다.</li>"
 "<li><b>non-decreasing</b> = 감소하지 않는 순서 = 같은 값을 허용하는 오름차순. 이 예제처럼 비용이 같은 엣지가 있어서 이렇게 씁니다.</li>"
 "</ul>")
S6 = f"""
    <p>의사코드의 <b>MST ∪ {{e}} has no cycle</b> 을 실제로 확인하는 방법 — 자료구조에서 배운 <b>union-find</b> 를 사용.</p>
    <dl class="def"><dt>union-find</dt><dd>어떤 원소가 어느 집합에 속하는지 알려 주고, 두 집합을 하나로 합치는 데 쓰는 자료구조. 수업에서는 <b>이용만 하고 자세히 다루지 않음</b> (이미 배운 내용)</dd></dl>
    {table(['함수', '하는 일', '예제에서'], [
        ['make-set(v)', '노드 v 하나로 된 집합을 만듦', '{a} {b} {c} {d} {e} {f} {g} {h} {i} (집합 9개 = 트리 9개)'],
        ['find(x)', 'x 가 속한 집합 (트리) 을 반환', '처음: find(g) = {g}'],
        ['union(A, B)', '두 집합 (트리) 을 하나로 합침', 'union({g}, {h}) → {g, h}'],
    ])}
    {CODE6}
    <p><b>find(u) != find(v)</b> 의 뜻: u 와 v 가 <b>다른 트리</b>에 있음 → e 를 추가해도 사이클이 생기지 않음. 같은 집합이면 이미 u 와 v 사이에 경로가 있으므로 e 를 추가하면 사이클.</p>
    <p>예제에 적용한 과정은 08 에서.</p>
    {table(['03 의사코드', '이 코드'], [['MST = { }', 'T = [ ]'], ['(처음에 노드마다 트리 1개)', 'for each v ∈ V: make-set(v)'], ['E 를 비용 오름차순 정렬', 'sort E in non-decreasing order of weights'],
        ['if MST ∪ {e} has no cycle', 'if find(u) != find(v)'], ['MST = MST ∪ {e}', 'T.append(e) + union(find(u), find(v))'], ['if |MST| == n − 1: break', 'if |T| == n − 1: break']])}
    {call("warn", "필기 확인", WARN6)}
    {call("extra", "보충 — c 의 값", "find · union 한 번의 시간이 05 의 c 에 해당합니다. 값은 09 수행시간에서 O(log n) 으로 정리됩니다.")}"""

RAW7 = """이제 이 코드를 기준으로 예제 그래프로 예시를 보면
초기상태 : {a} {b} {c} {d} {e} {f} {g} {h} {i}

각 노드를 포함하는 집합을 만들었고
u는 h
v는 g가 되고
각각 {h} {g}에 속하기 때문에
두 집합을 union 해서 {g, h}가 됨(당연히 T.append)

계속 for문을 돌면
i g가 u v 가 되는데 이것도 마찬가지로 각 다른 집합이기 때문에 union하고 T.append
이걸 계속 반복해서 완성할 수 있음(너가 채워줘)
하다보면 i-g를 할 때가 되는데 두 개가 같은 집합에 속해잇으면 이미 트리를 구성하고 있기 때문에 이 i-g(6)은 넣지 않음(사이클이만들어진다는 뜻)
(계속 이어서 작성)

결국 e까지 추가돼서 {a~i}가 하나밖에 없는 포레스트가 됨
여기서 아까 추가한 break를 하면 끝나고 break가 없더라도 더 돌다가 아무런 변화 없이 동일하게 됨
마지막으로 return T 하면 최종 답이 나옴"""
RAW8 = """수행시간 다시 보면 코드에서
(나머지는 O(1)

첫 for문은 n번 반복(노드의 개수만큼 makeset해주는거)
노드의 개수가 n이고 makeset은 O(1)
sort E in ~ 이건 O(m log m)     정렬

union이랑 find는 O(log n(노드개수))임    #이미 알려져있다고 하면 됨. union에 나오는 개념이기 때문
모든 엣지에 대해서 O(log n)을 5번 하는데
모든 엣지는 m이기 때무문에
두 번째 for문은 O(m log n)이 됨

이 3개를 다 더해주면 최종 수행시간은
O(n) + O(m log m) + O(m log n)
근데 우리는 그래프고 MST를 구하기에 충분한 일반적인 그래프라고 가정하면
즉 일반적인 그래프는(노드보다는 엣지가 더많은)
n <<< m 가정(엣지가 훨씬 많다)
그러면 수행시간 식 중 차수가 가장 높은건 O(m log m)이 높고
최종적으로는 크루스칼 알고리즘은 O(m log m)이 됨"""
RAW9 = """여기까지 해서 최소신장트리 프림알고리즘 크루스칼 알고리즘(각가이 어디 특성에서 비롯됬는지, 그 특성도 귀류법으로 증명했었고)
여기까지가 기말고사 범위로 마무리

기말고사 수업 때 한 내용으로만 준비하면 됨
그래프가 주어졌을 때 적용할 수 있는지 등(따라가거나 채우거나도 나올거같음)

족보 내가 말한거 잘 염두에 두고
예시들에 알고리즘을 적용할 수 있는지 등 준비"""
def forest(st):
    comp = st['comp'] if st else {v: v for v in GP}; seen = []; out = []
    for x in sorted(GP):
        if comp[x] not in seen:
            seen.append(comp[x]); out.append('{' + ', '.join(y for y in sorted(GP) if comp[y] == comp[x]) + '}')
    return ' '.join(out)
assert forest(None) == '{a} {b} {c} {d} {e} {f} {g} {h} {i}' and forest(ST[-1]) == '{a, b, c, d, e, f, g, h, i}'
ROWS7 = [['처음', 'make-set', '', '', '', forest(None), '0']]
for i, st in enumerate(ST):
    u, v = SAY[st['e']].split(' − '); prev = ST[i - 1] if i else None
    ROWS7.append([str(i + 1), f'({u}, {v}) · {GW[st["e"]]}', setof(prev, u), setof(prev, v),
                  'T.append, union' if st['add'] else '<b style="color:#DC2626">같음 → skip</b>', forest(st), str(len(st['mst']))])
# break 가 없을 때 남은 엣지 3개도 모두 같은 집합인지 확인
assert len(ORDER) - len(ST) == 3
S7 = f"""
    <p>07 의 코드를 예제 그래프에 그대로 적용. make-set 을 9번 한 뒤의 초기 상태에서 시작.</p>
    {table(['순서', 'e = (u, v) · weight', 'find(u)', 'find(v)', '실행', '실행 뒤의 집합들 (forest)', '|T|'], ROWS7)}
    <ul>
    <li>1번째: u = h, v = g. 각각 {{h}}, {{g}} 에 속해 다름 → T.append, union → {{g, h}}.</li>
    <li>6번째 (i, g): 둘 다 {{c, f, g, h, i}} 에 속함 = 이미 같은 트리를 구성 → 넣으면 사이클 → 넣지 않음. (h, i), (a, h) 도 같은 이유.</li>
    <li>11번째 (d, e) 를 넣으면 집합이 {{a ~ i}} <b>하나뿐인 forest</b> 가 되고 |T| = 8 = n − 1 → break → <b>return T</b>.</li>
    <li>break 가 없어도 결과는 같음: 남은 (e, f), (b, h), (d, f) 는 모두 find 가 같아 아무 변화 없이 for 문이 끝남.</li>
    </ul>
    <p><b>T</b> = [{", ".join("(" + SAY[e].replace(" − ", ", ") + ")" for e in ST[-1]["mst"])}], weight 합 = <b>37</b>.</p>
    {call("warn", "필기 확인 — 두 번째 엣지", "<b>'i g 가 u v 가 되는데 … 다른 집합이기 때문에 union'</b> 은 <b>c, i</b> 로 고쳐야 합니다. 두 번째로 보는 엣지는 weight 2 인 (c, i) 이고, (i, g) 는 weight 6 이라 6번째에 보며 그때는 같은 집합이라 skip 입니다 (바로 다음 줄 필기와도 맞지 않았습니다).")}"""
S8 = f"""
    <p>07 의 코드에서 줄별 수행시간 (|V| = n, |E| = m). 표에 없는 줄은 O(1).</p>
    {table(['코드', '반복 · 한 번의 시간', '수행시간'], [
        ['for each v ∈ V: make-set(v)', 'n 번 × make-set O(1)', 'O(n)'],
        ['sort E in non-decreasing order of weights', '엣지 m 개 정렬', '<b>O(m log m)</b>'],
        ['for each e in E: find · union', 'm 번 × (O(log n) 짜리 연산 5번)', 'O(m log n)'],
        ['전체', 'O(n) + O(m log m) + O(m log n)', '<b>O(m log m)</b>'],
    ])}
    <ul>
    <li><b>find · union 은 O(log n)</b> (n = 노드 개수) — union-find 에서 이미 알려진 결과로 두고 사용.</li>
    <li>엣지 하나마다 O(log n) 을 5번: if 의 find(u), find(v) + union 안의 find(u), find(v) + union 1번. 5 는 상수라 O(log n).</li>
    <li>일반적인 그래프는 노드보다 엣지가 훨씬 많다고 가정 (<b>n ≪ m</b>) → 세 항 중 가장 큰 것은 O(m log m) → <b>Kruskal 은 O(m log m)</b>.</li>
    </ul>
    {call("extra", "보충 — 05 의 c 와 연결", "05 에서 O(m log m + m · c) 로 두었던 c 가 <b>O(log n)</b> 으로 정해진 것입니다 → O(m log m + m log n). n ≪ m 이면 log n ≤ log m 이므로 m log n ≤ m log m 이고, O(n) 도 m 보다 작아 O(m log m) 만 남습니다.")}
    {call("extra", "보충 — Prim 과 비교", "14-1 의 Prim 은 O((m + n) log n). m &lt; n<sup>2</sup> 이라 log m &lt; 2 log n → O(m log m) = O(m log n) 이므로, n ≪ m 일 때 두 알고리즘의 수행시간은 같은 차수입니다 (수업에서 직접 비교하신 내용은 아닙니다).")}"""
S9 = f"""
    <p>최소 신장 트리 (MST) — <b>Prim 알고리즘, Kruskal 알고리즘</b>까지가 <b>기말고사 범위의 끝</b>.</p>
    {table(['알고리즘', '비롯된 성질', '방식', '수행시간'], [
        ['Prim (14-1)', '컷 성질 — 컷의 최소 엣지는 MST 에 포함', 'F 와 V − F 를 잇는 최소 엣지를 추가하며 트리 하나를 키움', 'O((m + n) log n)'],
        ['Kruskal (오늘)', '사이클 성질 — 사이클의 최대 엣지는 MST 에 포함되지 않음', '엣지를 작은 것부터 보며 사이클이면 skip, 여러 트리를 합침', 'O(m log m)'],
    ])}
    <p>각 성질은 <b>귀류법</b>으로 증명했음 (이전 수업).</p>
    {call("key", "교수님 시험 안내", "<ul><li>기말고사는 <b>수업 때 한 내용으로만</b> 준비하면 됨.</li><li><b>그래프가 주어졌을 때 알고리즘을 적용할 수 있는지</b> — 과정을 따라가거나 빈칸을 채우는 형태도 나올 것 같음 (필기자의 예상).</li><li>수업 예시들에 알고리즘을 직접 적용해 보는 연습.</li></ul>")}"""

M = dict(week=14, ses=2, date='2026.12.07', dow='월', h1='Kruskal 알고리즘',
         sub='MST 의 마지막 알고리즘 — 사이클 성질, 엣지를 싼 것부터 보며 사이클이면 skip · 기말 범위 끝',
         KEYS=['<b>기말 범위는 오늘 Kruskal 까지</b>. 12/17 기말, 12/10 · 14 · 21 은 영상 3개로 출석 대체.',
               '<b>사이클 성질</b>: 임의의 사이클에서 최대 비용 엣지는 MST 에 포함되지 않음.',
               '<b>Kruskal</b>: 엣지를 비용 오름차순으로 정렬 → 사이클이 안 생기면 추가, 생기면 skip → |MST| = n − 1 이면 끝.',
               '처음에는 노드마다 트리 1개 (forest, 9개) → 엣지 하나 추가할 때마다 트리 1개 감소 → 1개가 되면 끝.',
               '수행시간: make-set O(n) + 정렬 O(m log m) + find · union O(m log n) → n ≪ m 가정에서 <b>O(m log m)</b>.',
               '사이클 검사는 <b>union-find</b>: find(u) != find(v) 이면 다른 트리 → T.append(e), union(find(u), find(v)).'],
         CHECKS=['시험 일정 · 범위', '사이클 성질', 'Kruskal 의사코드 1 ~ 4', 'forest · 트리 개수 변화', '예제 추적 (추가 8개, skip 3개, 비용 37)', 'Kruskal 코드 (make-set · find · union)', '코드로 예제 추적 (집합 변화)', '수행시간 O(n) + O(m log m) + O(m log n) = O(m log m)', 'Prim · Kruskal 이 비롯된 성질'],
         TERMS=[('사이클 성질', 'cycle property', '임의의 사이클에서 최대 비용 엣지는 MST 에 포함되지 않음.'),
                ('Kruskal 알고리즘', 'Kruskal algorithm', '엣지를 비용 오름차순으로 보며 사이클을 만들지 않는 엣지만 추가하는 MST 알고리즘.'),
                ('forest', 'forest', '트리들의 집합. Kruskal 은 노드 1개짜리 트리 n 개에서 시작.'),
                ('오름차순', 'ascending order', '작은 값부터 큰 값 순서.'),
                ('union-find', 'union-find (disjoint set)', '원소가 속한 집합을 찾고 (find) 두 집합을 합치는 (union) 자료구조. Kruskal 의 사이클 검사에 사용.'),
                ('make-set · find · union', '—', 'make-set(v): v 하나짜리 집합 생성 / find(x): x 가 속한 집합 반환 / union(A, B): 두 집합을 합침.'),
                ('non-decreasing', 'non-decreasing order', '감소하지 않는 순서 (같은 값 허용 오름차순).'),
                ('c', '—', '엣지 하나에 대해 사이클 여부를 확인하는 시간. union-find 를 쓰면 O(log n).')],
         VOCAB=[('cycle', '/ˈsaɪkl/', 'n.', '사이클 (출발한 노드로 되돌아오는 경로)', 'Adding this edge creates a <b>cycle</b>.', '이 엣지를 추가하면 사이클이 생긴다.'),
                ('forest', '/ˈfɔːrɪst/', 'n.', '포레스트 (트리들의 집합)', 'Initially the <b>forest</b> has n trees.', '처음에 포레스트에는 트리가 n 개 있다.'),
                ('ascending', '/əˈsendɪŋ/', 'adj.', '오름차순의', 'Sort the edges in <b>ascending</b> order of cost.', '엣지를 비용의 오름차순으로 정렬한다.'),
                ('union', '/ˈjuːniən/', 'n.', '합집합', 'MST <b>union</b> {e} has no cycle.', 'MST 와 {e} 의 합집합에 사이클이 없다.'),
                ('non-decreasing', '/ˌnɒn dɪˈkriːsɪŋ/', 'adj.', '감소하지 않는 (같은 값 허용 오름차순)', 'Sort E in <b>non-decreasing</b> order of weights.', 'E 를 weight 의 감소하지 않는 순서로 정렬한다.'),
                ('weight', '/weɪt/', 'n.', '가중치 (엣지의 비용)', 'The <b>weight</b> of edge (g, h) is 1.', '엣지 (g, h) 의 가중치는 1 이다.'),
                ('skip', '/skɪp/', 'v.', '건너뛰다', '<b>Skip</b> the edge if it creates a cycle.', '사이클을 만들면 그 엣지를 건너뛴다.')],
         SQ='''<ul>
<li>find · union 이 O(log n) 인 이유 — 수업에서는 '이미 알려진 결과' 로 두고 넘어감 (시험 범위는 결과를 쓰는 것까지로 보임, 추측).</li>
<li>사이클 성질에서 <b>엣지 비용이 모두 다르다</b>는 조건을 말씀하셨는지 (필기에 없음).</li>
<li>영상 3개 중 어느 것이 범위 안 (복습 · 심화) 이고 어느 것이 범위 밖인지 — 영상이 올라오면 확인.</li>
</ul>''',
         SECTIONS=[('s0', '공지 — 기말 범위와 일정', '', S0, RAW0),
                   ('s1', '사이클 성질과 Kruskal', '★★★', S1, RAW1),
                   ('s2', 'Kruskal 의사코드', '★★★', S2, RAW2),
                   ('s3', 'forest — 트리 9개에서 1개로', '★★', S3, RAW3),
                   ('s4', '예제 추적 (a ~ i)', '★★★', S4, RAW4),
                   ('s5', '수행시간', '★★★', S5, RAW5),
                   ('s6', 'Kruskal 코드 — union-find', '★★★', S6, RAW6),
                   ('s7', '코드로 예제 추적', '★★★', S7, RAW7),
                   ('s8', '수행시간 (최종) — O(m log m)', '★★★', S8, RAW8),
                   ('s9', '마무리 — 기말 범위 끝', '★★', S9, RAW9)])
M['Q'] = [
    ('개념', 'b', '사이클 성질 (cycle property) 을 쓰시오.', '답', '임의의 사이클에서 최대 비용 엣지는 MST 에 포함되지 않는다.'),
    ('코드', 'b', 'Kruskal 의사코드의 1 ~ 4 단계를 쓰시오.', '답', '1. MST = { } &nbsp; 2. E 의 엣지를 비용 오름차순 정렬 &nbsp; 3. 그 순서대로 각 엣지 e 에 대해 MST ∪ {e} 에 사이클이 없으면 MST = MST ∪ {e}, |MST| == n − 1 이면 break &nbsp; 4. return MST.'),
    ('코드', 'm', '사이클을 만드는 엣지 e 를 버려도 되는 이유는?', '답', '그 사이클의 나머지 엣지는 모두 e 보다 먼저 본 (비용이 같거나 작은) 엣지 → e 가 그 사이클의 최대 비용 엣지 → 사이클 성질에 따라 MST 에 포함되지 않음.'),
    ('개념', 'b', '노드가 9개일 때 처음 트리 개수, 엣지를 3개 추가한 뒤의 트리 개수, 끝날 때의 |MST| 는?', '답', '9개, 6개, 8 (= n − 1).'),
    ('추적', 'b', 'a ~ i 예제에서 Kruskal 이 추가하는 엣지를 순서대로 쓰고 비용 합을 구하시오.', '답', ', '.join(SAY[e] for e in ST[-1]['mst']) + ' → 37.'),
    ('추적', 'm', '같은 예제에서 skip 하는 엣지 3개와 각각 생기는 사이클은?', '답', ' / '.join(f'{SAY[e]} ({GW[e]}): {CYC[e]}' for e in CYC) + '.'),
    ('추적', 'm', '예제에서 보지 않고 끝나는 엣지와 그 이유는?', '답', 'e − f (10), b − h (11), d − f (14). d − e 를 추가한 순간 |MST| = 8 = n − 1 이라 break.'),
    ('시간', 'b', 'Kruskal 코드의 수행시간을 줄별로 쓰고 최종 수행시간을 구하시오.', '답', 'make-set n 번 O(n), 정렬 O(m log m), for 문 m 번 × find · union O(log n) = O(m log n) → O(n) + O(m log m) + O(m log n). n ≪ m 가정에서 O(m log m).'),
    ('시간', 'm', 'for 문 한 바퀴에서 O(log n) 연산은 몇 번이며 무엇인가?', '답', '5번 — if 의 find(u), find(v), union 인자의 find(u), find(v), union 1번. 상수 번이라 한 바퀴 O(log n).'),
    ('추적', 'm', '예제에서 (c, f) 를 처리한 직후의 집합들을 모두 쓰시오.', '답', forest(ST[3]) + '.'),
    ('추적', 'h', '같은 그래프에서 weight 8 인 두 엣지를 (a, h) → (b, c) 순서로 보면 T 와 weight 합은?', '답', '(a, h) 가 추가되고 (b, c) 는 같은 집합이라 skip. T 의 엣지 하나만 바뀌고 합은 그대로 37.'),
    ('시간', 'm', '2 단계가 O(n log n) 이 아니라 O(m log m) 인 이유는?', '답', '정렬하는 대상이 노드 n 개가 아니라 엣지 m 개이기 때문.'),
    ('코드', 'b', 'Kruskal 코드의 빈칸: if (가) != (나): T.append(e); (다)', '답', '(가) find(u), (나) find(v), (다) union(find(u), find(v)).'),
    ('코드', 'm', 'find(u) == find(v) 이면 e 를 넣지 않는 이유는?', '답', 'u 와 v 가 이미 같은 트리 (집합) 에 있음 → 둘 사이에 경로가 있으므로 e 를 추가하면 사이클이 생김.'),
    ('추적', 'm', '예제에서 (g, i) 를 볼 때 find(g), find(i) 는? 그 결과는?', '답', f'둘 다 {setof(ST[4], "g")} → 같음 → skip.'),
    ('코드', 'm', 'if |T| == n − 1: break 를 빼면 결과와 수행시간은?', '답', '결과 T 는 같음 (남은 엣지는 모두 find 가 같아 skip). 다만 남은 엣지까지 for 문을 끝까지 돌게 됨 → 있으면 더 효율적.'),
    ('개념', 'h', 'Prim 과 Kruskal 의 차이를 근거가 되는 성질과 함께 쓰시오.', '답', 'Prim: 컷 성질 — F 와 V − F 를 잇는 최소 엣지를 추가하며 트리 하나를 키움. Kruskal: 사이클 성질 — 전체 엣지를 싼 것부터 보며 사이클을 만들면 버림, 여러 트리 (forest) 가 합쳐짐. 결과 비용은 같음 (예제 37).'),
]
out = os.path.join(os.path.dirname(__file__), '..', 'week14', '14-2.html')
open(out, 'w').write(build(M)); print(out, os.path.getsize(out))
