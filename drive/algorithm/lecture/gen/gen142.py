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

M = dict(week=14, ses=2, date='2026.12.07', dow='월', h1='Kruskal 알고리즘',
         sub='MST 의 마지막 알고리즘 — 사이클 성질, 엣지를 싼 것부터 보며 사이클이면 skip · 기말 범위 끝',
         KEYS=['<b>기말 범위는 오늘 Kruskal 까지</b>. 12/17 기말, 12/10 · 14 · 21 은 영상 3개로 출석 대체.',
               '<b>사이클 성질</b>: 임의의 사이클에서 최대 비용 엣지는 MST 에 포함되지 않음.',
               '<b>Kruskal</b>: 엣지를 비용 오름차순으로 정렬 → 사이클이 안 생기면 추가, 생기면 skip → |MST| = n − 1 이면 끝.',
               '처음에는 노드마다 트리 1개 (forest, 9개) → 엣지 하나 추가할 때마다 트리 1개 감소 → 1개가 되면 끝.',
               '수행시간 <b>O(m log m + m · c)</b> — 정렬 + (엣지 m 개 × 사이클 검사 c).'],
         CHECKS=['시험 일정 · 범위', '사이클 성질', 'Kruskal 의사코드 1 ~ 4', 'forest · 트리 개수 변화', '예제 추적 (추가 8개, skip 3개, 비용 37)', '수행시간 O(m log m + m · c)'],
         TERMS=[('사이클 성질', 'cycle property', '임의의 사이클에서 최대 비용 엣지는 MST 에 포함되지 않음.'),
                ('Kruskal 알고리즘', 'Kruskal algorithm', '엣지를 비용 오름차순으로 보며 사이클을 만들지 않는 엣지만 추가하는 MST 알고리즘.'),
                ('forest', 'forest', '트리들의 집합. Kruskal 은 노드 1개짜리 트리 n 개에서 시작.'),
                ('오름차순', 'ascending order', '작은 값부터 큰 값 순서.'),
                ('c', '—', '엣지 하나에 대해 사이클 여부를 확인하는 시간 (값은 뒤에서 확인 예정).')],
         VOCAB=[('cycle', '/ˈsaɪkl/', 'n.', '사이클 (출발한 노드로 되돌아오는 경로)', 'Adding this edge creates a <b>cycle</b>.', '이 엣지를 추가하면 사이클이 생긴다.'),
                ('forest', '/ˈfɔːrɪst/', 'n.', '포레스트 (트리들의 집합)', 'Initially the <b>forest</b> has n trees.', '처음에 포레스트에는 트리가 n 개 있다.'),
                ('ascending', '/əˈsendɪŋ/', 'adj.', '오름차순의', 'Sort the edges in <b>ascending</b> order of cost.', '엣지를 비용의 오름차순으로 정렬한다.'),
                ('union', '/ˈjuːniən/', 'n.', '합집합', 'MST <b>union</b> {e} has no cycle.', 'MST 와 {e} 의 합집합에 사이클이 없다.'),
                ('skip', '/skɪp/', 'v.', '건너뛰다', '<b>Skip</b> the edge if it creates a cycle.', '사이클을 만들면 그 엣지를 건너뛴다.')],
         SQ='''<ul>
<li>사이클 검사 시간 <b>c</b> 의 값 — "뒤에서 확인할 예정" 이라고 하셨으므로 이어지는 필기에서 채움.</li>
<li>사이클 성질에서 <b>엣지 비용이 모두 다르다</b>는 조건을 말씀하셨는지 (필기에 없음).</li>
<li>영상 3개 중 어느 것이 범위 안 (복습 · 심화) 이고 어느 것이 범위 밖인지 — 영상이 올라오면 확인.</li>
</ul>''',
         SECTIONS=[('s0', '공지 — 기말 범위와 일정', '', S0, RAW0),
                   ('s1', '사이클 성질과 Kruskal', '★★★', S1, RAW1),
                   ('s2', 'Kruskal 의사코드', '★★★', S2, RAW2),
                   ('s3', 'forest — 트리 9개에서 1개로', '★★', S3, RAW3),
                   ('s4', '예제 추적 (a ~ i)', '★★★', S4, RAW4),
                   ('s5', '수행시간', '★★★', S5, RAW5)])
M['Q'] = [
    ('개념', 'b', '사이클 성질 (cycle property) 을 쓰시오.', '답', '임의의 사이클에서 최대 비용 엣지는 MST 에 포함되지 않는다.'),
    ('코드', 'b', 'Kruskal 의사코드의 1 ~ 4 단계를 쓰시오.', '답', '1. MST = { } &nbsp; 2. E 의 엣지를 비용 오름차순 정렬 &nbsp; 3. 그 순서대로 각 엣지 e 에 대해 MST ∪ {e} 에 사이클이 없으면 MST = MST ∪ {e}, |MST| == n − 1 이면 break &nbsp; 4. return MST.'),
    ('코드', 'm', '사이클을 만드는 엣지 e 를 버려도 되는 이유는?', '답', '그 사이클의 나머지 엣지는 모두 e 보다 먼저 본 (비용이 같거나 작은) 엣지 → e 가 그 사이클의 최대 비용 엣지 → 사이클 성질에 따라 MST 에 포함되지 않음.'),
    ('개념', 'b', '노드가 9개일 때 처음 트리 개수, 엣지를 3개 추가한 뒤의 트리 개수, 끝날 때의 |MST| 는?', '답', '9개, 6개, 8 (= n − 1).'),
    ('추적', 'b', 'a ~ i 예제에서 Kruskal 이 추가하는 엣지를 순서대로 쓰고 비용 합을 구하시오.', '답', ', '.join(SAY[e] for e in ST[-1]['mst']) + ' → 37.'),
    ('추적', 'm', '같은 예제에서 skip 하는 엣지 3개와 각각 생기는 사이클은?', '답', ' / '.join(f'{SAY[e]} ({GW[e]}): {CYC[e]}' for e in CYC) + '.'),
    ('추적', 'm', '예제에서 보지 않고 끝나는 엣지와 그 이유는?', '답', 'e − f (10), b − h (11), d − f (14). d − e 를 추가한 순간 |MST| = 8 = n − 1 이라 break.'),
    ('시간', 'b', 'Kruskal 의 수행시간을 단계별로 쓰시오 (사이클 검사 한 번 = c).', '답', '1: O(1), 2: O(m log m), 3: O(m · c) → 전체 O(m log m + m · c).'),
    ('시간', 'm', '2 단계가 O(n log n) 이 아니라 O(m log m) 인 이유는?', '답', '정렬하는 대상이 노드 n 개가 아니라 엣지 m 개이기 때문.'),
    ('개념', 'h', 'Prim 과 Kruskal 의 차이를 근거가 되는 성질과 함께 쓰시오.', '답', 'Prim: 컷 성질 — F 와 V − F 를 잇는 최소 엣지를 추가하며 트리 하나를 키움. Kruskal: 사이클 성질 — 전체 엣지를 싼 것부터 보며 사이클을 만들면 버림, 여러 트리 (forest) 가 합쳐짐. 결과 비용은 같음 (예제 37).'),
]
out = os.path.join(os.path.dirname(__file__), '..', 'week14', '14-2.html')
open(out, 'w').write(build(M)); print(out, os.path.getsize(out))
