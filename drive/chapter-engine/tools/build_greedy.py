# 그리디 개념노트 — A4 인쇄판 (규칙 확정판)
# 규칙: 장은 새 쪽 / 소제목 단위(unit)는 안 자름, 안 들어가면 다음 쪽 / 한 쪽보다 길면 블록 경계에서 나누고 "앞 쪽에서 이어짐"
#       글자 15·11·9.5·8.5·7.5pt / 표 전체 폭 / 본문 = 필기, 보충·정정은 각주 / 분수는 위아래
import html as H, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapgen import *
from itertools import combinations
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'algorithm/lecture/chapter/greedy.html')

# ═════════ 검증 ═════════
S = [1, 3, 0, 5, 3, 5, 6, 8, 8, 2, 12]; F = [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]; n = len(S)
L = [0]; k = 0; TRACE = []
for i in range(1, n):
    ok = F[k] <= S[i]; TRACE.append((i, S[i], k, F[k], ok))
    if ok: L.append(i); k = i
assert L == [0, 3, 7, 10]
def compat(c):
    c = sorted(c, key=lambda i: F[i]); return all(F[c[j]] <= S[c[j + 1]] for j in range(len(c) - 1))
assert max(r for r in range(1, n + 1) for c in combinations(range(n), r) if compat(c)) == 4
FREQ = dict(a=43, b=13, c=12, d=16, e=9, f=7)
CODE = dict(a='0', b='101', c='100', d='111', e='1101', f='1100')
assert sum(FREQ[x] * len(CODE[x]) for x in FREQ) == 230 and sum(FREQ.values()) == 100
codes = list(CODE.values()); assert not any(p != q and q.startswith(p) for p in codes for q in codes)
import heapq
def merges(fr):
    # 동점이면 새로 만든 node 를 먼저 꺼냄 (판서 tree 와 같은 모양) — key: (frequency, -만든 순서)
    h = [(f, 0, x) for x, f in fr.items()]; heapq.heapify(h); out = []; t = 0
    while len(h) > 1:
        a = heapq.heappop(h); b = heapq.heappop(h); t += 1
        out.append(((a[0], a[2]), (b[0], b[2]), a[0] + b[0], a[2] + b[2])); heapq.heappush(h, (a[0] + b[0], -t, a[2] + b[2]))
    return out
M1 = merges(FREQ); assert [m[2] for m in M1] == [16, 25, 32, 57, 100]
M2 = merges(dict(a=3, b=7, c=15, d=20, e=40, f=60)); assert [m[2] for m in M2] == [10, 25, 45, 85, 145]

def fig_jobs():
    U = 54; X0 = 20; o = ['<svg viewBox="0 0 680 104" role="img"><title>짧은 일부터 1, 2, 3 = 6, 4 를 더하면 10 &gt; 9</title>']
    x = X0
    for t in (1, 2, 3):
        o.append(f'<rect x="{x}" y="28" width="{t * U}" height="32" fill="{YEL}" stroke="#000" stroke-width="1.6"/><text x="{x + t * U / 2}" y="50" font-size="15" font-weight="800" text-anchor="middle">{t}</text>'); x += t * U
    o.append(f'<rect x="{x}" y="28" width="{4 * U}" height="32" fill="#fff" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 4"/><text x="{x + 2 * U}" y="50" font-size="14" font-weight="800" text-anchor="middle" fill="{RED}">4</text>')
    tx = X0 + 9 * U
    o.append(f'<line x1="{tx}" y1="14" x2="{tx}" y2="74" stroke="#000" stroke-width="2.6"/><text x="{tx}" y="10" font-size="13" font-weight="800" text-anchor="middle">T = 9</text>')
    o.append(f'<line x1="{X0}" y1="60" x2="{X0 + 11.5 * U}" y2="60" stroke="#000" stroke-width="1.4"/>')
    for t in (0, 1, 3, 6, 9, 10):
        o.append(f'<text x="{X0 + t * U}" y="78" font-size="13" font-weight="600" text-anchor="middle">{t}</text>')
    o.append('</svg>'); return ''.join(o)

HT_N = {'r': (330, 22, '100', 0), 'a': (170, 82, 'a 43', 1), 'n57': (490, 82, '57', 0),
        'n25': (390, 142, '25', 0), 'n32': (590, 142, '32', 0), 'c': (340, 202, 'c 12', 1), 'b': (440, 202, 'b 13', 1),
        'n16': (540, 202, '16', 0), 'd': (640, 202, 'd 16', 1), 'f': (490, 262, 'f 7', 1), 'e': (590, 262, 'e 9', 1)}
HT_E = [('r', 'a', '0'), ('r', 'n57', '1'), ('n57', 'n25', '0'), ('n57', 'n32', '1'), ('n25', 'c', '0'), ('n25', 'b', '1'),
        ('n32', 'n16', '0'), ('n32', 'd', '1'), ('n16', 'f', '0'), ('n16', 'e', '1')]
FIG_HT = fig_tree(HT_N, HT_E, W=690, Hh=285, title='Huffman tree: 왼쪽 0, 오른쪽 1, 네모 = 문자(leaf)')

# 가장 깊지 않은 leaf (x, y) 는 삼각형 안 중간 어딘가에
FIG_L1 = fig_pair(('T (가정한 optimal tree)', deep_pair(200, 10, 180, 'a', 'b') + [('leaf', 130, 105, 'x'), ('leaf', 192, 78, 'y')]),
                  ('T′ (x ↔ a 교환)', deep_pair(540, 10, 180, 'x', 'b') + [('leaf', 470, 105, 'a'), ('leaf', 532, 78, 'y')]), 'x ↔ a', '보조 명제 1: x 와 a 의 자리 교환')
FIG_L2 = fig_pair(('B (character n 개)', deep_pair(170, 10, 180, 'u', 'v')),
                  ('B′ (character n − 1 개)', [('leaf', 510, 190, 'w')]), 'u, v 를 w 로 합침', '보조 명제 2: sibling u, v 를 w 하나로')
FIG_T = fig_pair(('T (Huffman tree)', deep_pair(170, 10, 180, 'x', 'y')),
                 ('T′ = T − {x, y}', [('leaf', 510, 190, 'z')]), 'x, y 를 z 로 합침', 'Huffman tree T 와 T′')

X, Y, T = v('X'), v('Y'), v('T')
a = lambda i: sb('a', i); b = lambda i: sb('b', i)
def f_(x): return f'{v("f")}({v(x)})'
def d_(t, x): return f'{v("d")}<sub>{t}</sub>({v(x)})'
def cost(t): return f'cost({t})'
def mk(t, c): return f'<span class="mk mk-{c}">{t}</span>'   # 식 구분 표시 (b 파랑, o 주황, p 보라, g 초록)
def b_(t): return f'<b>{t}</b>'

# ═════════ 장 ═════════
CH = []

# 1 ──────────────────────────────
CH.append(('1', 'Greedy Method 와 귀류법', '9주차 2차시', [
 unit('', f'''<dl class="def"><dt>greedy method</dt><dd>현재 상태에서 {hl('가장 좋은(greedy) choice')}(= greedy strategy)를 {hl('반복')}해서 solution 을 구성하는 method</dd></dl>'''),
 unit('지금까지 배운 method 와 비교', table(['method', 'approach', 'feature'], [
   ['Divide and Conquer', '큰 problem → 작은 problem 으로 나눠 recursive call', 'call 때 같은 것을 다시 계산 → 비효율'],
   ['Dynamic Programming', 'DC + 작은 problem 의 답을 DP table 에 저장 후 다시 사용', '다시 계산하지 않음 → 비효율 줄임'],
   ['Greedy Method', '현재 상태에서 가장 좋은 choice 를 반복', 'choice 를 되돌리지 않음<br>→ optimal 이라는 증명 필요']], ['30%', '40%', '30%'])),
 unit('greedy 로 푸는 순서', f'''<ol class="num">
   <li>greedy strategy 를 먼저 유추한다{fn('주의', '시험에는 greedy strategy 를 찾아내라는 problem 이 나오지 않는다. strategy 가 주어졌다고 가정하고, 그 동작을 이해하고 귀류법으로 참임을 증명하는 과정을 알면 된다. (교수님, 11/5)')}</li>
   <li>그 strategy 로 solution 을 구한다.</li>
   <li>선택한 strategy 가 {hl('항상 optimal solution 을 보장')}한다는 것을 증명해야 그 method 가 optimal 이라고 말할 수 있다.<br>증명에는 주로 {hl('귀류법')}을 쓴다 (Huffman coding 은 귀납법 안에서 귀류법).</li></ol>'''),
 unit('', f'''<div class="pre"><div class="pre-h">선수 지식: 귀류법</div>
   <p><b>귀류법</b>(proof by contradiction): 어떤 명제가 참임을 증명하고 싶을 때, 결론을 부정해서 모순이 발생함을 보임으로써 간접적으로 그 결론이 성립함을 보이는 method</p>
   <p>결론 부정 (가정) → 전개 → 모순 → 가정이 틀림 → 결론 참</p>
   <p>greedy 증명에서의 가정 : "greedy strategy 로 구한 solution 은 optimal 이 아니다"{fn('보충', '"P 이면 Q" 를 증명할 때 P(이 strategy 로 답을 구했다)는 그대로 두고 Q(optimal 이다)만 부정한다 (P ∧ ¬Q). strategy 까지 부정하면 다른 명제가 된다.')}</p>
   {proof('예: √2 는 무리수이다', [
     ('as', '가정', f'√2 는 유리수이다 → √2 = {frac(v("n"), v("m"))} ({v("n")}, {v("m")} 은 자연수, 최대공약수 1)', '결론을 부정'),
     ('', '전개', f'2{v("m")}<sup>2</sup> = {v("n")}<sup>2</sup> → {v("n")}<sup>2</sup> 은 2의 배수 → {v("n")} 도 2의 배수', f'자연수를 제곱한 것이 2의 배수면 그 수도 2의 배수 ({v("n")} 은 자연수)'),
     ('', '', f'{v("n")} = 2{v("k")} 대입 → 2{v("m")}<sup>2</sup> = 4{v("k")}<sup>2</sup> → {v("m")}<sup>2</sup> = 2{v("k")}<sup>2</sup> → {v("m")}<sup>2</sup> 은 2의 배수 → {v("m")} 도 2의 배수', ''),
     ('x', '모순', f'{v("n")}, {v("m")} 둘 다 2의 배수 ↔ 서로소 (최대공약수 1)', ''),
     ('ok', '결론', '가정이 잘못되었다 → √2 는 무리수이다', '')])}
 </div>'''),
]))

# 2 ──────────────────────────────
CH.append(('2', 'example 1 : 거스름돈', '9주차 2차시', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>거스름돈을 동전 1원, 10원, 50원, 100원으로 거슬러 줄 때 {hl('동전의 개수를 minimize')}</dd>
 <dt>input</dt><dd>거슬러 줄 금액</dd>
 <dt>output</dt><dd>동전의 minimum 개수</dd>
 <dt>example</dt><dd>input: 368원</dd>
 <dt>strategy</dt><dd>{hl('가장 큰 단위 동전부터')} 거슬러 주기</dd></dl>'''),
 unit('동작', table(['동전', '^개수', '^남은 금액'], [['100원', '3', '368원 → 68원'], ['50원', '1', '68원 → 18원'], ['10원', '1', '18원 → 8원'], ['1원', '8', '8원 → 0원'], ('tot', ['total', hl('13개'), ''])], ['40%', '30%', '30%'])),
 unit('optimal 인 이유', f'''<ul class="dot"><li>100원은 100원 동전 1개로 표현 가능 → 더 작은 1원, 10원, 50원으로 1개보다 적게 100원을 만들 수 있을까? → No</li>
 <li>50원은 50원 동전 1개로 표현 가능 → 더 작은 1원, 10원으로 1개보다 적게 50원을 만들 수 있을까? → No</li>
 <li>이유: {hl('1, 10, 50 이 100 의 약수')}이고, {hl('1, 10 이 50 의 약수')}이기 때문 (50 은 1, 10 의 배수, 10 은 1 의 배수){fn('보충', '수업에서는 당연하다고 보고 증명을 생략했다.')}</li></ul>'''),
 unit('greedy 가 틀리는 예', f'''<p>동전 단위가 1원, 5원, 7원이고 금액이 10원일 때</p>
 {table(['method', '동전', '^개수'], [('bad', ['greedy', '7원 1개 + 1원 3개', '4']), ['optimal', '5원 2개', '2']], ['40%', '40%', '20%'])}
 <p>1원, 5원이 7원의 {hl('약수가 아니기 때문')}에 큰 것부터 고르는 strategy 가 틀린다.</p>'''),
]))

# 3 ──────────────────────────────
CH.append(('3', 'example 2 : 하루에 할 수 있는 일의 개수', '9주차 2차시', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>하루에 할 수 있는 {hl('일의 개수를 maximize')}</dd>
 <dt>input</dt><dd>일들의 소요시간 list {v('A')}<br>하루에 일하는 시간 {T}</dd>
 <dt>output</dt><dd>하루에 할 수 있는 일의 maximum 개수</dd>
 <dt>example</dt><dd>input: <span style="display:inline-block;vertical-align:top">일 5개의 소요시간 {v('A')} = [2, 1, 4, 6, 3]<br>하루에 일하는 시간 {T} = 9</span></dd>
 <dt>strategy</dt><dd>{hl('소요시간이 적은 일부터')} 하기</dd></dl>'''),
 unit('동작', f'''<figure>{fig_jobs()}</figure>
 <ul class="dot"><li>{hl('optimal solution = 3개')}</li>
 <li>다른 것도 가능: 1 + 3 + 4 등 (일의 시간이 아니라 일의 maximum 개수가 중요)</li></ul>'''),
 unit('optimality 증명 (귀류법)', f'''<p>strategy: 소요시간이 적은 일부터 하기<br>greedy 로 가능한 일 3개를 {a(1)}, {a(2)}, {a(3)}, 그다음으로 짧은 일을 {a(4)} 라고 하자.</p>
 {proof('소요시간이 적은 일부터 하는 strategy 는 optimal 이다', [
   ('as', '가정', f'greedy strategy 로 나온 solution 이 optimal solution 이 아니다<br>→ optimal solution 을 {b(1)}, {b(2)}, {b(3)}, {b(4)} 라고 하자 (3개보다 더 있음, ascending order){fn("보충", "optimal 이 아니다 = 3개보다 많다 = 4개 이상. 5개 이상이어도 그중 4개만 떼어 내면 여전히 T 안에 들어가므로, 4개로 모순을 보이면 그 이상도 모두 불가능하다.")}', ''),
   ('', '정의', f'{X} = {a(1)} + {a(2)} + {a(3)} (전체 소요시간)<br>{Y} = {b(1)} + {b(2)} + {b(3)}', ''),
   ('', '(1)', f'{X} + {a(4)} &gt; {T}', '그래서 greedy strategy 로 4번째를 넣지 못함'),
   ('', '(2)', f'{Y} + {b(4)} ≤ {T}', f'{b(1)} ~ {b(4)} 가 optimal solution 이라고 했으므로 성립해야 함'),
   ('', '(3)', f'{X} ≤ {Y}', f'{a(1)}, {a(2)}, {a(3)} 은 시간이 가장 적게 걸리는 3개를 모아 놓은 것'),
   ('', '(4)', f'{a(4)} ≤ {b(4)}', f'greedy strategy 는 가장 적게 걸리는 것부터 고름 → {a(4)} 는 4번째로 작은 값'),
   ('', '(3) + (4)', f'{X} + {a(4)} ≤ {Y} + {b(4)}', ''),
   ('x', '모순', f'{T} &lt; {X} + {a(4)} ≤ {T}', f'(1) 에서 {T} &lt; {X} + {a(4)}, &nbsp;(3) + (4) 와 (2) 에서 {X} + {a(4)} ≤ {Y} + {b(4)} ≤ {T} → {T} &lt; {T}'),
   ('ok', '결론', 'greedy solution 이 optimal solution 이다', '')])}'''),
]))

# 4 ──────────────────────────────
trace = [('sel', ['0', str(S[0]), '—', '—', '—', 'assign (k = 0)'])] + [(('sel' if ok else ''), [str(i), str(s), str(k_), str(fk), 'True' if ok else 'False', f'assign (k = {i})' if ok else 'skip']) for (i, s, k_, fk, ok) in TRACE]
trace = [(c, r) if c else r for c, r in trace]
CH.append(('4', 'example 3 : 강의실 배정', '10주차 1차시', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>한 강의실에 배정할 수 있는 {hl('강의의 개수를 maximize')}</dd>
 <dt>input</dt><dd>강의별 시작 시간 list S<br>끝 시간 list F<br>(i 번째 강의 = S[i] ~ F[i])</dd>
 <dt>output</dt><dd>겹치지 않게 배정할 수 있는 강의의 maximum 개수</dd>
 <dt>example</dt><dd>input: <span style="display:inline-block;vertical-align:top">S = [{', '.join(map(str, S))}]<br>F = [{', '.join(map(str, F))}]</span></dd>
 <dt>strategy</dt><dd>{hl('빨리 끝나는 강의부터')} 배정</dd></dl>
 {table(['i'] + [f'^{i}' for i in range(n)], [['S'] + [str(x) for x in S], ['F'] + [str(x) for x in F]], ['8%'] + ['8.36%'] * n)}'''),
 unit('수평선 위에 그리기', f'''<p>0 ~ 14 의 수평선 위에 강의를 선으로 나타낸다. 겹치는 강의만 층을 다르게 하고, 아래부터 채운다.</p>
 <figure>{fig_iv(list(zip(S, F)), [str(i) for i in range(n)], sel=set(L), title='강의 11개')}<figcaption>막대 안의 숫자 = 강의 번호</figcaption></figure>
 <ul class="dot"><li>{hl('optimal solution = 4개')} (0, 3, 7, 10)</li>
 <li>다른 것도 가능: 1, 3, 7, 10 등 (어떤 강의인지가 아니라 강의의 maximum 개수가 중요)</li></ul>'''),
 unit('greedy strategy 후보', f'''{table(['^No.', 'strategy', 'judgment'], [
   ['1', '소요시간이 적은 강의부터 배정', 'counterexample 존재'],
   ['2', '빨리 시작하는 강의부터 배정', 'counterexample 존재'],
   ['3', '가장 적게 겹치는 강의부터 배정', f'counterexample 존재{fn("보충", "판서에 없던 내용.")}'],
   ('sel', ['4', '빨리 끝나는 강의부터 배정', 'optimal strategy'])], ['10%', '34%', '56%'])}
 <div class="figrow"><figure>{fig_iv([(0, 5), (5, 10), (4, 6)], ['b', 'c', 'a'], sel=(0, 1), bad=(2,), hi=10, W=330, title='1번 counterexample')}<figcaption>counterexample 1 (소요시간이 적은 강의부터)</figcaption></figure>
 <figure>{fig_iv([(0, 10), (1, 3), (4, 6), (7, 9)], ['a', 'b', 'c', 'd'], sel=(1, 2, 3), bad=(0,), hi=10, W=330, title='2번 counterexample')}<figcaption>counterexample 2 (빨리 시작하는 강의부터)</figcaption></figure></div>
 <figure>{fig_iv([(0, 4), (4, 8), (8, 12), (12, 16), (7, 9), (3, 5), (3, 5), (3, 5), (11, 13), (11, 13), (11, 13)], ['b', 'c', 'd', 'e', 'a', 'f', 'g', 'h', 'i', 'j', 'k'], sel=(0, 1, 2, 3), bad=(4, 5, 8), hi=16, W=680, title='3번 반례')}<figcaption>counterexample 3 (가장 적게 겹치는 강의부터)</figcaption></figure>'''),
 unit('optimal strategy algorithm', f'''{code('pseudocode', '빨리 끝나는 강의부터 배정', """
1. F 값의 ascending order 로 sort       # 빨리 끝나는 강의가 앞 번호로 → O(n log n)
2. L = [0]                            # 가장 빨리 끝나는 0번은 무조건 배정
                                      # L: 배정한 강의 list
   k = 0                              # k: 마지막으로 배정한 강의 번호
3. for i in range(1, n):              # 전체 강의를 차례로 확인 → O(n)
       if F[k] <= S[i]:               # 마지막 강의가 끝난 뒤에 i 가 시작하면 (안 겹침)
           L.append(i)                # i 를 배정
           k = i                      # 마지막 강의를 i 로 바꿈
4. return len(L)                      # 강의 list 를 출력하고 싶다면 return L""")}
 <ul class="dot"><li>sort (optimal): O({v('n')} log {v('n')})</li>
 <li>∴ {hl(f'{v("T")}({v("n")}) = O({v("n")} log {v("n")})')}</li></ul>'''),
 unit('동작', f'''<p>0번 강의부터 보면서, 마지막으로 배정한 강의가 끝나는 시간보다 뒤에 시작하는 강의를 고른다.</p>
 {table(['^i', '^S[i]', '^k', '^F[k]', '^F[k] ≤ S[i]', '^result'], trace, ['12%', '12%', '12%', '12%', '24%', '28%'])}'''),
 unit('optimality 증명 (귀류법)', f'''<p>greedy strategy 로 구한 solution: (0, 3, 7, 10)<br>강의는 끝나는 시간 순으로 정렬되어 있다 (ascending order 로 sort).</p>
 {proof('빨리 끝나는 강의부터 배정하는 strategy 는 optimal 이다', [
   ('as', '가정', f'(0, 3, 7, 10) 은 optimal solution 이 아니다<br>→ 5개 이상이 있다<br>→ optimal solution 을 {a(1)}, {a(2)}, {a(3)}, {a(4)}, {a(5)} 라고 하자 (서로 겹치지 않음)', ''),
   ('', '(1)', f'0번 강의 = 전체 중 가장 빨리 끝나는 강의 (greedy strategy)<br>→ 0번 강의는 {a(1)} 보다 늦게 끝나지 않음<br>→ {a(1)} 을 0 으로 대체 가능<br>→ (0, {a(2)}, {a(3)}, {a(4)}, {a(5)})', ''),
   ('', '(2)', f'{sb("G", 1)}: 0번 강의와 겹치지 않는 강의들의 set<br>&nbsp;&nbsp;(= 0번 강의가 끝난 뒤에 시작하는 강의들)<br>{sb("A", 1)}: {a(1)} 강의와 겹치지 않는 강의들의 set<br>&nbsp;&nbsp;(= {a(1)} 이 끝난 뒤에 시작하는 강의들)<br>→ {hl(sb("A", 1) + " ⊂ " + sb("G", 1))}{fn("판서 정정", "처음 필기는 G₁ ⊂ A₁ 이었으나 방향이 반대 — A₁ 이 G₁ 에 포함된다. 등호 없는 포함 기호.")}', f'0번 강의는 {a(1)} 보다 늦게 끝나지 않으므로, {a(1)} 이 끝난 뒤에 시작하는 강의는 0번 강의가 끝난 뒤에도 시작함'),
   ('', '(3)', f'3번 강의 = {sb("G", 1)} 중 가장 빨리 끝나는 강의 (greedy strategy)<br>→ {sb("A", 1)} ⊂ {sb("G", 1)} 이므로 {sb("A", 1)} 중에 3번 강의보다 빨리 끝나는 강의는 없음<br>→ {a(2)} 를 3 으로 대체 가능', ''),
   ('', '(4)', f'이것을 연쇄적으로 하면<br>→ {a(3)} 을 7 로, {a(4)} 를 10 으로 대체 가능<br>→ (0, 3, 7, 10, {a(5)})', ''),
   ('x', '모순', f'가정대로라면 10번 강의가 끝난 뒤에 시작하는 {a(5)} 가 존재<br>→ for 문에서 모든 index 를 훑으므로 greedy strategy 가 {a(5)} 를 안 골랐을 수가 없음<br>→ 그런데 구한 solution 에 {a(5)} 가 없음', ''),
   ('ok', '결론', 'greedy solution 이 optimal solution 이다', '')])}'''),
]))

# 5 ──────────────────────────────
crow = [[x, str(FREQ[x]), {'a': '000', 'b': '001', 'c': '010', 'd': '011', 'e': '100', 'f': '101'}[x], CODE[x], str(len(CODE[x])), str(FREQ[x] * len(CODE[x]))] for x in 'abcdef']
CH.append(('5', 'example 4 : Huffman coding', '10주차 1, 2차시', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>전체 사용 bit 수가 minimum 인 {hl('variable-length code')} 만들기</dd>
 <dt>input</dt><dd>character 들과 각 character 의 frequency</dd>
 <dt>output</dt><dd>cost 가 minimum 인 binary tree (= 각 character 의 code)</dd>
 <dt>example</dt><dd>input: a 43, b 13, c 12, d 16, e 9, f 7</dd>
 <dt>strategy</dt><dd>{hl('frequency 가 가장 적은 두 개씩 묶기')}</dd></dl>'''),
 unit('fixed-length code', f'''<ul class="dot"><li>ASCII code: 키보드(영문 기준)의 character 를 컴퓨터는 2진수로 변환해야 함<br>ex) 'A' = 65, 2진수로 8 bit ('A' = 01000001){fn("보충", "2진수로 바꾸는 method 를 알아야 하는 것이 아니라 그냥 알려 주신 것.")}</li>
 <li>하나의 character 를 무조건 8 bit 로 나타냄<br>→ {hl('fixed-length code')} → 영문 100자를 쓰면 800 bit</li>
 <li>한글은 8 bit 로 부족해 16 bit(2 bytes)를 씀 (Unicode)</li></ul>'''),
 unit('variable-length code', f'''<ul class="dot"><li>영어 100자를 쓰면 모음 a, e, i, o, u 는 많이 나오고, 잘 안 쓰는 알파벳(y, x, z, q 등)은 적게 나옴<br>→ fixed-length code 로 다 똑같이 8 bit 를 쓰면 비효율</li>
 <li>{hl('많이 나오는 character 에는 적은 bit, 적게 나오는 character 에는 많은 bit')} → variable-length code</li></ul>
 <p>character 가 a ~ f 만 있다고 하자.</p>
 {table(['character', '^frequency', '^fixed-length (3 bit)', '^variable-length', '^bit 수', '^frequency × bit'], crow + [('tot', ['total', '100', '300 bit', '', '', hl('230 bit')])], ['14%', '14%', '20%', '18%', '14%', '20%'])}
 <ul class="dot"><li>character 6개 → 3 bit 필요 (~2<sup>3</sup> 개를 표현하는 것이 3 bit) → fixed-length: 100 × 3 = 300 bit</li>
 <li>variable-length: 1 bit 43번, 3 bit 41번 (13 + 12 + 16), 4 bit 16번 (9 + 7) → 43 + 123 + 64 = 230 bit<br>→ fixed-length 보다 유용{fn("판서 정정", "f 의 code 는 1100 (처음 판서 1110 은 오류, 뒤에서 1100 으로 다시 씀). 1110 이면 d(111) 가 앞부분이 되어 prefix-free 가 깨진다.")}</li></ul>'''),
 unit('prefix-free code', f'''<dl class="def"><dt>prefix-free</dt><dd>어떤 character 의 code 가 {hl('다른 character code 의 prefix(앞부분)가 아닌')} code</dd></dl>
 <p>problem 은 prefix-free code 를 찾으면서 전체 사용 bit 수를 어떻게 줄일지이다.</p>'''),
 unit('binary tree 로 나타내기', f'''<figure>{FIG_HT}<figcaption>frequency 가 가장 적은 두 개씩 묶는 strategy (다음 쪽) 로 만든 tree</figcaption></figure>
 <ul class="dot"><li>root 에서 character 까지 온 길을 따라가면 code (예: e = 1101)</li>
 <li>{hl('leaf node 만 character')}와 1 : 1 로 대응<br>→ binary tree 를 만족하면 prefix-free 가 자동으로 만족{fn("판서 정정", "판서 tree 는 d 가 depth 1 만큼 더 깊게, d 의 frequency 가 15 로 적혀 있었다. d = 111 (depth 3), frequency 16.")}</li></ul>'''),
 unit('cost(T)', f'''<p>tree {T}, character {v('x')}, frequency {f_('x')}, bit 수 {d_('T', 'x')}<br>({d_('T', 'x')} = tree {T} 에서 {v('x')} 의 depth)</p>
 <div class="eq">{cost(T)} = <span class="sumb"><span>Σ</span><span>{v('x')}</span></span> {f_('x')} · {d_('T', 'x')}</div>
 <p>이 값을 {hl('minimize 하는 tree T')}에 대응하는 code 가 우리가 찾는 variable-length code 이다.<br>example tree 의 cost = 230.</p>'''),
 unit('greedy strategy: frequency 가 가장 적은 두 개씩 묶기', f'''<p>frequency 의 ascending order 로 sort{fn("보충", "sort 는 안 해도 되지만 보기 쉽게 하기 위해서라고 하셨다.")}</p>
 {table(['character'] + ['^' + x for x in sorted(FREQ, key=FREQ.get)], [['frequency'] + [str(FREQ[x]) for x in sorted(FREQ, key=FREQ.get)]], ['22%'] + ['13%'] * 6)}
 <ul class="dot"><li>{hl('frequency 가 가장 적은 2개를 묶어')} tree 를 만들고, 묶은 것은 두 frequency 의 합으로 대표</li></ul>
 {table(['^step', '묶는 두 개', '^대표 frequency'], [[str(i + 1), f'{x[1]}({x[0]}) + {y[1]}({y[0]})', f'{nm}({s})'] for i, (x, y, s, nm) in enumerate(M1)], ['15%', '55%', '30%'])}
 <ul class="dot"><li>optimal tree 는 {hl('하나만 있는 것이 아님')} — 가지를 어디로 뻗느냐에 따라 tree 가 달라질 수 있음 (230 bit 가 optimal 인 것은 맞음)</li></ul>'''),
 unit('Huffman coding', f'''<p>위의 method 를 {hl('Huffman coding')}이라고 한다.<br>frequency 가 가장 많은 character 는 depth 를 가장 얕게 해서 사용하는 bit 수를 줄인다<br>→ 전체 bit 수를 줄이는 것이 목표.</p>
 <p>example: a(3), b(7), c(15), d(20), e(40), f(60)</p>
 {table(['^step', '묶는 두 개', '^대표 frequency'], [[str(i + 1), f'{x[1]}({x[0]}) + {y[1]}({y[0]})', f'{nm}({s})'] for i, (x, y, s, nm) in enumerate(M2)], ['15%', '55%', '30%'])}'''),
 unit('pseudocode', f'''{code('pseudocode', 'Huffman', """
def Huffman(T):                 # tree T 는 min heap tree 로 가정
    while len(T) > 1:           # node 가 1개 남을 때까지 반복 (n 번 반복)
        x = extract_min(T)      # frequency 가 가장 적은 node 를 꺼냄
        y = extract_min(T)      # 그다음으로 적은 node 를 꺼냄
        z = Node(left = x,      # x, y 를 자식으로 하는 새 node z
                 right = y)
        f(z) = f(x) + f(y)      # z 의 frequency = 두 frequency 의 합
        insert(T, z)            # z 를 다시 heap 에 넣음 (heapify_up)
    return T""")}
 {table(['함수', '동작 (tree T 를 min heap 으로 생각)', '^T(n)'], [
   ['extract_min(T)', 'root(가장 작은 node)를 꺼내고, 마지막 node 를 root 로 옮겨 root 부터 heapify_down', f'O(log {v("n")})'],
   ['insert(T, z)', 'z(새로 만든 node) 를 tree T 의 마지막 node 자리에 두고 heapify_up', f'O(log {v("n")})']], ['20%', '58%', '22%'])}
 <ul class="dot"><li>min heap: parent node 가 child 보다 작은 binary tree (root 가 가장 작음)</li>
 <li>while 문 {v('n')} 번 반복{fn("보충", "정확히는 묶을 때마다 node 가 1개씩 줄어 n − 1 번 반복한다. Big-O 는 같다.")} × O(log {v('n')})</li>
 <li>∴ {hl(f'{v("T")}({v("n")}) = O({v("n")} log {v("n")})')}</li></ul>'''),
 unit('증명하려는 것', f'''<p>Huffman coding 의 greedy strategy 가 optimal 인가<br>→ Huffman coding 의 결과 {T} (Huffman tree) 는 {hl('항상 optimal decode tree 이다')}<br>(정확히는 optimal decode tree 중 하나 — 여러 개일 수 있음)</p>'''),
 unit('귀납법의 틀', f'''<p>증명할 것: Huffman tree {T} 는 항상 optimal decode tree 이다 (character 개수 {v('n')} 에 대한 귀납법).</p>
 {table(['step', '내용'], [['1. 바닥 조건', f'{v("n")} = 2: Huffman tree 는 optimal 이다 (자명)'], ['2. 귀납 가정', f'{v("n")} &lt; {v("k")} 일 때 Huffman tree {T} 는 optimal 이라고 가정'], ['3. 귀납 step', f'{v("n")} = {v("k")} 일 때 Huffman tree {T} 가 optimal 임을 증명 → 증명 완료']], ['22%', '78%'])}'''),
 unit('보조 명제 1', f'''<dl class="def"><dt>명제</dt><dd>frequency 가 가장 작은 두 character {v('x')}, {v('y')} 를 {hl('가장 깊은 곳에 sibling node 로 갖는 optimal decode tree 가 항상 존재')}한다.</dd></dl>
 <figure>{FIG_L1}</figure>
 {proof('보조 명제 1의 증명 (귀류법)', [
   ('as', '가정', f'그런 optimal tree 가 하나도 존재하지 않는다<br>→ optimal tree {T} 에서 가장 깊은 sibling {v("a")}, {v("b")} 는 {v("x")}, {v("y")} 가 아니고, {v("x")} 는 중간 어딘가에 있음', ''),
   ('', '(1)', f'{T} 에서 {v("x")} 와 {v("a")} 의 위치를 바꾼 tree 를 {T}′ 이라 하자', f'달라진 것은 {v("x")} 와 {v("a")} 뿐 → 나머지 leaf 의 cost 는 같으므로 {v("x")}, {v("a")} 만 비교'),
   ('', '(2)', f'{cost(T)} − {cost(T + "′")} = ({f_("x")}{d_("T", "x")} + {f_("a")}{d_("T", "a")}) − ({f_("x")}{mk(d_("T′", "x"), "g")} + {f_("a")}{mk(d_("T′", "a"), "g")}){fn("판서 정정", "판서는 cost(T′) = f(a)·d<sub>T′</sub>(a) + f(a)·d<sub>T′</sub>(a) — 앞 항은 f(x)·d<sub>T′</sub>(x).")}', ''),
   ('', '', f'= ({f_("x")}{d_("T", "x")} + {f_("a")}{d_("T", "a")}) − ({f_("x")}{mk(d_("T", "a"), "g")} + {f_("a")}{mk(d_("T", "x"), "g")})', f'{T}′ 에서 {v("x")} 는 {v("a")} 자리, {v("a")} 는 {v("x")} 자리 → {d_("T′", "x")} = {d_("T", "a")}, {d_("T′", "a")} = {d_("T", "x")}'),
   ('', '', f'= {mk(f_("x") + d_("T", "x") + " − " + f_("x") + d_("T", "a"), "b")} {mk("− " + f_("a") + d_("T", "x") + " + " + f_("a") + d_("T", "a"), "o")}', ''),
   ('', '', f'= {mk(f_("x"), "b")}{mk("(" + d_("T", "x") + " − " + d_("T", "a") + ")", "p")} − {mk(f_("a"), "o")}{mk("(" + d_("T", "x") + " − " + d_("T", "a") + ")", "p")}', ''),
   ('', '', f'= ({mk(f_("x"), "b")} − {mk(f_("a"), "o")}) · {mk("(" + d_("T", "x") + " − " + d_("T", "a") + ")", "p")}{fn("판서 정정", "판서의 (d<sub>T</sub>(x) = d<sub>T</sub>(a)) 는 빼기: (d<sub>T</sub>(x) − d<sub>T</sub>(a)).")}', ''),
   ('', '(3)', f'{f_("x")} − {f_("a")} ≤ 0', f'{v("x")} 는 frequency 가 가장 작은 character 이므로 {f_("x")} ≤ {f_("a")}'),
   ('', '', f'{d_("T", "x")} − {d_("T", "a")} ≤ 0', f'{v("a")} 는 가장 깊은 곳에 있으므로 {d_("T", "x")} ≤ {d_("T", "a")}'),
   ('', '', f'({mk(f_("x"), "b")} − {mk(f_("a"), "o")}) · {mk("(" + d_("T", "x") + " − " + d_("T", "a") + ")", "p")} ≥ 0<br>→ {cost(T)} − {cost(T + "′")} ≥ 0<br>→ {b_(cost(T + "′") + " ≤ " + cost(T))}', ''),
   ('', '(4)', f'tree 의 cost 를 증가시키지 않고 {v("x")} 와 {v("a")} 를 바꿔 {v("x")} 를 가장 깊은 곳에 둘 수 있다<br>→ {T}′ 도 optimal{fn("판서 정정", "판서는 \"T′ 은 optimal 이 아님\" — cost 가 늘지 않으므로 T′ 도 optimal 이다.")}<br>→ 같은 method 로 {v("y")} 와 {v("b")} 를 바꾼 {T}″ 도 optimal ({cost(T + "″")} ≤ {cost(T + "′")})', ''),
   ('x', '모순', f'{T}″ 은 {v("x")}, {v("y")} 를 가장 깊은 sibling 으로 갖는 optimal tree ↔ 그런 tree 가 하나도 없다는 가정', ''),
   ('ok', '결론', '명제가 참', '')])}'''),
 unit('보조 명제 2', f'''<dl class="def"><dt>명제</dt><dd>character {v('n')} 개에 대한 decode tree {v('B')} 에서 가장 깊은 두 sibling node {v('u')}, {v('v')} (frequency 상관없음)를 parent {v('w')} 하나로 합친 tree 를 {v('B')}′ ({v('n')} − 1 개, {f_('w')} = {f_('u')} + {f_('v')}) 이라 하면 {hl(f'{cost(v("B"))} − {cost(v("B") + "′")} = {f_("u")} + {f_("v")}')}</dd></dl>
 <figure>{FIG_L2}</figure>
 {proof('보조 명제 2의 증명', [
   ('', '(1)', f'{cost(v("B"))} − {cost(v("B") + "′")} = {f_("u")}{d_("B", "u")} + {f_("v")}{mk(d_("B", "v"), "g")} − {mk(f_("w"), "g")}{mk(d_("B′", "w"), "g")}', '달라진 것은 u, v 가 w 가 된 것뿐'),
   ('', '(2)', f'= {f_("u")}{d_("B", "u")} + {f_("v")}{mk(d_("B", "u"), "g")} − {mk("(" + f_("u") + " + " + f_("v") + ")", "g")}{mk("(" + d_("B", "u") + " − 1)", "g")}{fn("판서 정정", "판서의 d<sub>B′</sub>(u) − 1 은 d<sub>B</sub>(u) − 1 (w 는 u 보다 한 칸 위).")}', f'sibling 이므로 {d_("B", "v")} = {d_("B", "u")}, parent 이므로 {d_("B′", "w")} = {d_("B", "u")} − 1, {f_("w")} = {f_("u")} + {f_("v")}'),
   ('', '(3)', f'= {mk("(" + f_("u") + " + " + f_("v") + ")" + d_("B", "u"), "p")} − {mk("(" + f_("u") + " + " + f_("v") + ")" + d_("B", "u"), "p")} + {mk("(" + f_("u") + " + " + f_("v") + ")", "b")}', '보라끼리 지워짐'),
   ('ok', '결과', f'= {f_("u")} + {f_("v")}', 'sibling 두 leaf 를 합치면 cost 가 두 frequency 의 합만큼 줄어든다')])}'''),
 unit('3. 귀납 step: n = k 일 때 Huffman tree T 는 optimal', f'''<figure>{FIG_T}</figure>
 <p style="font-size:8.5pt;color:var(--ink2)">※ 보조 명제의 T, T′, T″ 과는 별개 — 기호는 증명마다 새로 정함</p>
 <p>보조 명제 2 를 적용하면 {cost(T)} − {cost(T + "′")} = {f_("x")} + {f_("y")}, 즉 {hl(f'{cost(T + "′")} = {cost(T)} − {f_("x")} − {f_("y")}')}</p>
 {proof('귀류법', [
   ('as', '가정', f'{T} 가 optimal 이 아니다 → 다른 optimal tree {T}″ 이 있다 ({cost(T + "″")} &lt; {cost(T)})', ''),
   ('', '(1)', f'보조 명제 1 에 의해 {T}″ 으로 {v("x")}, {v("y")} 가 가장 깊은 곳에 sibling 으로 있는 optimal tree 를 고를 수 있다{fn("판서 정정", "필기에는 \"임의의 x, y\" 로 적혀 있지만, 여기서 x, y 는 frequency 가 가장 작은 두 character 여야 한다. 교수님이 이 자리에서 보조 명제 1 을 썼다고 하셨다 (말하는 것을 깜빡하셨다고 함).")}', ''),
   ('', '(2)', f'{T}″ 에서 {v("x")}, {v("y")} 를 {v("z")} 로 합친 tree 를 {T}″ − {{{v("x")}, {v("y")}}} 라 하자 (character {v("k")} − 1 개){fn("보충", "T‴ 은 ′ 이 너무 많아 헷갈려서 T″ − {x, y} 로 이름 지었다고 하셨다.")}<br>→ 보조 명제 2: 합치면 cost 가 {f_("x")} + {f_("y")} 만큼 줄어듦<br>→ {cost(T + "″ − {x, y}")} = {cost(T + "″")} − {f_("x")} − {f_("y")}', f'{v("x")}, {v("y")} 가 가장 깊은 sibling 이므로 보조 명제 2 를 쓸 수 있음'),
   ('', '(3)', f'{cost(T + "″")} &lt; {cost(T)} 이므로 {cost(T + "″ − {x, y}")} &lt; {cost(T)} − {f_("x")} − {f_("y")} = {hl(cost(T + "′"))}', ''),
   ('', '(4)', f'{T}′ 은 {v("k")} − 1 개의 character 를 Huffman algorithm 으로 찾은 결과<br>→ 귀납 가정 ({v("n")} &lt; {v("k")}) 에 의해 {T}′ 은 optimal', f'Huffman 은 첫 step 에서 가장 작은 {v("x")}, {v("y")} 를 {v("z")} 로 묶음 → 그 뒤는 {v("k")} − 1 개 (나머지 + {v("z")}) 에 Huffman 을 돌리는 것과 같음'),
   ('x', '모순', f'{T}′ 은 {v("k")} − 1 개 character 의 optimal tree<br>↔ 똑같이 {v("k")} − 1 개인 {T}″ − {{{v("x")}, {v("y")}}} 가 {T}′ 보다 cost 가 더 작음 (더 optimal 한 tree 가 있음)', '(4) 와 (3)'),
   ('ok', '결론', f'{T} 는 optimal 이다<br>→ Huffman coding 의 결과는 항상 optimal decode tree 이다', '')])}'''),
]))

build(OUT, title='Greedy 개념노트', run='알고리즘 - 개념노트 - Greedy',
      kick='알고리즘 · 윤지현 교수님 · 9주차 2차시 ~ 10주차 2차시', h1='Greedy Method', h1_en='그리디 방법',
      chapters=CH, pdf='greedy.pdf', pre_page=('용어 표기', glossary([
        ('기본', [('greedy method', '그리디 방법'), ('strategy', '전략'), ('choice', '선택'), ('method', '방법'), ('algorithm', '알고리즘'), ('character', '문자'), ('total', '합계')]),
        ('문제 · 답', [('problem', '문제'), ('example', '예시 · 예제'), ('input', '입력'), ('solution', '해'), ('optimal', '최적'), ('optimal solution', '최적해'), ('optimality', '최적성'), ('counterexample', '반례'), ('minimum · maximum', '최소 · 최대'), ('minimize · maximize', '최소화 · 최대화')]),
        ('진행', [('sort', '정렬'), ('ascending order', '오름차순'), ('recursive call', '재귀 호출'), ('step', '단계'), ('cost', '비용'), ('index', '인덱스'), ('assign · skip', '배정 · 넘어감'), ('approach · feature · judgment', '방식 · 특징 · 판단')]),
        ('자료구조', [('tree', '트리'), ('binary tree', '이진 트리'), ('node', '노드'), ('root', '루트'), ('leaf', '리프'), ('internal node', '중간 노드'), ('parent · child', '부모 · 자식'), ('sibling', '형제'), ('depth', '깊이'), ('set', '집합'), ('list', '리스트'), ('min heap', '최소 힙'), ('decode tree', '복호 트리 (code 를 나타내는 binary tree)')]),
        ('Huffman', [('Huffman coding', '허프만 코딩'), ('bit', '비트'), ('code', '코드'), ('fixed-length · variable-length', '고정 길이 · 가변 길이'), ('frequency', '빈도수'), ('prefix-free', '접두어 없는 (어떤 code 도 다른 code 의 앞부분이 아님)'), ('pseudocode', '의사코드')]),
        ('다른 기법', [('Divide and Conquer (DC)', '분할 정복'), ('Dynamic Programming (DP)', '동적 계획법')])])))
print('ok', OUT, len(FN), 'notes')
