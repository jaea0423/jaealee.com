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
    h = [(f, x) for x, f in fr.items()]; heapq.heapify(h); out = []
    while len(h) > 1:
        a = heapq.heappop(h); b = heapq.heappop(h); out.append((a, b, a[0] + b[0])); heapq.heappush(h, (a[0] + b[0], a[1] + b[1]))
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

FIG_L1 = fig_pair(('T (가정한 optimal tree)', deep_pair(200, 10, 180, 'a', 'b', 'x') + [('note', 170, 92, '…'), ('leaf', 120, 125, 'y')]),
                  ('T′ (x ↔ a 교환)', deep_pair(540, 10, 180, 'x', 'b', 'a') + [('leaf', 460, 125, 'y')]), 'x ↔ a', '보조 명제 1: x 와 a 의 자리 교환')
FIG_L2 = fig_pair(('B (문자 n 개)', deep_pair(170, 10, 180, 'u', 'v')),
                  ('B′ (문자 n − 1 개)', [('leaf', 510, 150, 'w')]), 'u, v → w', '보조 명제 2: sibling u, v 를 w 하나로')
FIG_T = fig_pair(('T (Huffman tree)', deep_pair(170, 10, 180, 'x', 'y')),
                 ('T′ = T − {x, y}', [('leaf', 510, 150, 'z')]), 'x, y → z', 'Huffman tree T 와 T′')

X, Y, T = v('X'), v('Y'), v('T')
a = lambda i: sb('a', i); b = lambda i: sb('b', i)
def f_(x): return f'{v("f")}({v(x)})'
def d_(t, x): return f'{v("d")}<sub>{t}</sub>({v(x)})'
def cost(t): return f'cost({t})'

# ═════════ 장 ═════════
CH = []

# 1 ──────────────────────────────
CH.append(('1', 'Greedy Method 와 귀류법', '9주차 2차시', [
 unit('', f'''<dl class="def"><dt>greedy method (그리디 방법)</dt><dd>현재 상태에서 {hl('가장 좋은(탐욕스러운) choice')}(= greedy strategy, 전략)를 {hl('반복')}해서 solution(해, 답)을 구성하는 method(방법)</dd>
 <dt>greedy</dt><dd>탐욕스러운</dd></dl>'''),
 unit('지금까지 배운 method 와 비교', table(['method', '방식', '특징'], [
   ['Divide and Conquer (분할 정복)', '큰 problem → 작은 problem 으로 나눠 recursive call', 'call 때 같은 것을 다시 계산 → 비효율'],
   ['Dynamic Programming (동적 계획법)', '큰 → 작은 problem 은 같음, 작은 problem 의 답을 DP table 에 저장 후 다시 사용', '다시 계산하지 않음 → 비효율 줄임'],
   ['Greedy Method (그리디 방법)', '현재 상태에서 가장 좋은 choice 를 반복', 'choice 를 되돌리지 않음 → optimal 이라는 증명 필요']], ['30%', '40%', '30%'])),
 unit('greedy 로 푸는 순서', f'''<ol class="num">
   <li>greedy strategy 를 먼저 유추한다: 어떤 choice 가 optimal 일까?{fn('주의', '시험에는 greedy strategy 를 찾아내라는 problem 이 나오지 않는다. strategy 가 주어졌다고 가정하고, 그 동작을 이해하고 귀류법으로 참임을 증명하는 과정을 알면 된다. (교수님, 11/5)')}</li>
   <li>그 strategy 로 답을 구한다.</li>
   <li>선택한 strategy 가 {hl('항상 optimal solution 을 보장')}한다는 것을 증명해야 그 method 가 optimal 이라고 말할 수 있다. 증명에는 {hl('귀류법')}을 쓴다.</li></ol>'''),
 unit('', f'''<div class="pre"><div class="pre-h">선수 지식: 귀류법 <span>시험 범위가 아니라 greedy 증명을 이해하기 위한 도구</span></div>
   <p><b>귀류법</b>(proof by contradiction): 어떤 명제가 참임을 증명하고 싶을 때, 결론을 부정해서 모순이 발생함을 보임으로써 간접적으로 그 결론이 성립함을 보이는 method</p>
   <p>결론 부정 (가정) → 전개 → 모순 → 가정이 틀림 → 결론 참</p>
   <p>greedy 증명에서 가정은 "greedy strategy 로 구한 해는 optimal 이 아니다".{fn('보충', '"P 이면 Q" 를 증명할 때 P(이 strategy 로 답을 구했다)는 그대로 두고 Q(optimal 이다)만 부정한다 (P ∧ ¬Q). strategy 까지 부정하면 다른 명제가 된다.')}</p>
   <p><b>유리수</b>: 분수 {frac(v('n'), v('m'))} 로 나타낼 수 있는 수 ({v('n')}, {v('m')} 은 자연수, 서로소) &nbsp; <b>무리수</b>: 분수로 나타낼 수 없는 수 &nbsp; <b>서로소</b>: 약분이 안 되는 수 (최대공약수 1)</p>
   {proof('예: √2 는 무리수이다', [
     ('as', '가정', f'√2 는 유리수이다 → √2 = {frac(v("n"), v("m"))} ({v("n")}, {v("m")} 은 자연수, 최대공약수 1)', '결론을 부정'),
     ('', '전개', f'2{v("m")}<sup>2</sup> = {v("n")}<sup>2</sup> → {v("n")}<sup>2</sup> 은 2의 배수 → {v("n")} 도 2의 배수', f'자연수를 제곱한 것이 2의 배수면 그 수도 2의 배수 ({v("n")} 은 자연수)'),
     ('', '', f'{v("n")} = 2{v("k")} 대입 → 2{v("m")}<sup>2</sup> = 4{v("k")}<sup>2</sup> → {v("m")}<sup>2</sup> = 2{v("k")}<sup>2</sup> → {v("m")}<sup>2</sup> 은 2의 배수 → {v("m")} 도 2의 배수', ''),
     ('x', '모순', f'{v("n")}, {v("m")} 둘 다 2의 배수 ↔ 서로소 (최대공약수 1)', ''),
     ('ok', '결론', '가정이 잘못되었다 → √2 는 무리수이다', '')])}
 </div>'''),
]))

# 2 ──────────────────────────────
CH.append(('2', '거스름돈', '9주차 2차시, example 1', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>거스름돈을 동전으로 거슬러 줄 때 {hl('동전의 개수를 최소화')}</dd>
 <dt>input</dt><dd>동전 단위들, 거슬러 줄 금액</dd>
 <dt>output</dt><dd>동전의 최소 개수 (단위별로 몇 개씩 주는지)</dd>
 <dt>example</dt><dd>동전 1원, 10원, 50원, 100원 / 금액 368원</dd>
 <dt>strategy</dt><dd>{hl('가장 큰 단위 동전부터')} 거슬러 주기 (단위가 가장 큰 것부터 생각해서 남은 것으로 동전을 만들어 줌)</dd></dl>'''),
 unit('동작', table(['동전', '^개수', '^남은 금액'], [['100원', '3', '368 → 68'], ['50원', '1', '68 → 18'], ['10원', '1', '18 → 8'], ['1원', '8', '8 → 0'], ('tot', ['합계', hl('13개'), ''])], ['40%', '30%', '30%'])),
 unit('optimal 인 이유', f'''<p>진짜 답이려면 이 greedy strategy 가 항상 optimal solution 을 보장한다는 증명이 필요하다.</p>
 <ul class="dot"><li>100원은 100원 동전 1개로 표현 가능 → 더 작은 1원, 10원, 50원으로 1개보다 적게 100원을 만들 수 있을까? → No</li>
 <li>50원은 50원 동전 1개로 표현 가능 → 더 작은 1원, 10원으로 1개보다 적게 50원을 만들 수 있을까? → No</li>
 <li>이유: {hl('1, 10, 50 이 100 의 약수')}이고, {hl('1, 10 이 50 의 약수')}이기 때문 (50 은 1, 10 의 배수, 10 은 1 의 배수){fn('보충', '수업에서는 당연하다고 보고 증명을 생략했다.')}</li></ul>'''),
 unit('greedy 가 틀리는 예', f'''<p>동전 단위가 1원, 5원, 7원이고 금액이 10원일 때</p>
 {table(['method', '동전', '^개수'], [('bad', ['greedy (큰 것부터)', '7원 1개 + 1원 3개', '4']), ['optimal', '5원 2개', '2']], ['40%', '40%', '20%'])}
 <p>1원, 5원이 7원의 {hl('약수가 아니기 때문')}에 큰 것부터 고르는 strategy 가 틀린다.</p>'''),
]))

# 3 ──────────────────────────────
CH.append(('3', '하루에 할 수 있는 일의 개수', '9주차 2차시, example 2', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>하루에 할 수 있는 {hl('일의 개수를 최대')}로</dd>
 <dt>input</dt><dd>일들의 소요시간 list {v('A')}, 하루에 일하는 시간 {T}</dd>
 <dt>output</dt><dd>하루에 할 수 있는 일의 최대 개수</dd>
 <dt>example</dt><dd>일 5개의 소요시간 {v('A')} = [2, 1, 4, 6, 3] (시간 단위, 주어짐), 하루에 일하는 시간 {T} = 9</dd>
 <dt>strategy</dt><dd>{hl('소요시간이 적은 일부터')} 하기 (최대한 많은 개수를 해야 하므로)</dd></dl>'''),
 unit('동작', f'''<figure>{fig_jobs()}</figure>
 <ul class="dot"><li>1 + 2 + 3 + 4 에서 4 는 불가능 (하루 9시간을 넘어감) → 1 + 2 + 3 만 가능 → {hl('optimal solution 은 3개')}</li>
 <li>다른 것도 가능: 1 + 3 + 4 = 8시간, 1 + 2 + 4 = 7시간 → 그래도 일의 개수는 3개</li>
 <li>일의 시간이 아니라 일의 최대 개수가 중요</li></ul>'''),
 unit('optimality 증명 (귀류법)', f'''<p>strategy: 적게 걸리는 일부터 센다. greedy 로 가능한 일 3개를 {a(1)}, {a(2)}, {a(3)}, 그다음으로 짧은 일을 {a(4)} 라고 하자.</p>
 {proof('적게 걸리는 일부터 하는 strategy 는 optimal 이다', [
   ('as', '가정', f'greedy strategy 로 나온 답이 optimal solution 이 아니다 → optimal solution 을 {b(1)}, {b(2)}, {b(3)}, {b(4)} 라고 하자 (3개보다 더 있음, ascending order){fn("보충", "optimal 이 아니다 = 3개보다 많다 = 4개 이상. 5개 이상이어도 그중 4개만 떼어 내면 여전히 T 안에 들어가므로, 4개로 모순을 보이면 그 이상도 모두 불가능하다.")}', f'{a(1)}, {a(2)}, {a(3)} 이 {b(1)} ~ {b(4)} 가 아니다'),
   ('', '정의', f'{X} = {a(1)} + {a(2)} + {a(3)} (전체 소요시간), &nbsp; {Y} = {b(1)} + {b(2)} + {b(3)}', ''),
   ('', '(1)', f'{X} + {a(4)} &gt; {T}', '그래서 greedy strategy 로 4번째를 넣지 못함'),
   ('', '(2)', f'{Y} + {b(4)} ≤ {T}', f'{b(1)} ~ {b(4)} 가 optimal solution 이라고 했으므로 성립해야 함'),
   ('', '(3)', f'{X} ≤ {Y}', f'{a(1)}, {a(2)}, {a(3)} 은 시간이 가장 적게 걸리는 3개를 모아 놓은 것'),
   ('', '(4)', f'{a(4)} ≤ {b(4)}', f'greedy strategy 는 최소로 걸리는 것부터 고름 → {a(4)} 는 4번째로 작은 값'),
   ('', '(3) + (4)', f'{X} + {a(4)} ≤ {Y} + {b(4)}', ''),
   ('x', '모순', f'{T} &lt; {X} + {a(4)} ≤ {T}', f'(1) 에서 {T} &lt; {X} + {a(4)}, &nbsp;(3) + (4) 와 (2) 에서 {X} + {a(4)} ≤ {Y} + {b(4)} ≤ {T} → {T} &lt; {T}'),
   ('ok', '결론', '이 모순 때문에 가정이 틀렸다 → greedy solution 이 optimal solution 이다', '')])}'''),
]))

# 4 ──────────────────────────────
trace = [(('sel' if ok else ''), [str(i), str(s), f'{k_}번, {fk}', '≤ → 배정' if ok else '&gt; → 넘어감']) for (i, s, k_, fk, ok) in TRACE]
trace = [(c, r) if c else r for c, r in trace]
CH.append(('4', '강의실 배정', '10주차 1차시, example 3', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>되도록 많은 강의를 한 강의실에 배정 ({hl('강의의 개수를 최대')}로)</dd>
 <dt>input</dt><dd>시작 시간 S 와 끝 시간 F 가 list 로 주어짐 (i 번째 강의 = S[i] ~ F[i])</dd>
 <dt>output</dt><dd>서로 겹치지 않게 배정한 강의 번호 list L (최대 개수 = len(L))</dd>
 <dt>example</dt><dd>강의 11개 (아래 표)</dd>
 <dt>strategy</dt><dd>{hl('빨리 끝나는 강의부터')} 배정 (아래 strategy 후보 중 4번)</dd></dl>
 {table(['i'] + [f'^{i}' for i in range(n)], [['S'] + [str(x) for x in S], ['F'] + [str(x) for x in F]], ['8%'] + ['8.36%'] * n)}'''),
 unit('수평선 위에 그리기', f'''<p>0 ~ 14 의 수평선 위에 강의를 선으로 나타낸다. 겹치는 강의만 층을 다르게 하고, 아래부터 채운다 (0번이 가장 아래, 3번은 자리가 있으므로 0번과 같은 층).</p>
 <figure>{fig_iv(list(zip(S, F)), [str(i) for i in range(n)], title='강의 11개')}<figcaption>막대 안의 숫자 = 강의 번호</figcaption></figure>
 <p>optimal solution 은 0, 3, 7, 10 강의를 하는 {hl('4개')}가 최대이다. 1, 3, 7, 10 등 다른 경우도 있지만, 어떤 강의인지보다 개수가 중요하다.</p>'''),
 unit('greedy strategy 후보 (정답이 아니라 가능한 것을 생각)', f'''{table(['^번호', 'strategy', '판단'], [
   ['1', '소요시간이 적은 강의부터 배정', 'a 와, 붙어 있는 b, c 가 있을 때 겹치는 2개(b, c)를 고르는 것이 더 이득이어도 a 를 먼저 골라 b, c 를 못 고름 → 별로'],
   ['2', '빨리 시작하는 강의부터 배정', 'b, c, d 를 고를 수 있는데 먼저 오는 a 를 골라 버림 → 별로'],
   ['3', '가장 적게 겹치는 강의부터 배정', f'강의별로 몇 개가 겹치는지 세서 배정 → 겹침이 가장 적은 강의가 답이 될 두 강의를 막는 counterexample 가 있음 → 별로{fn("보충", "판서에 없던 내용 (아래 3번 그림).")}'],
   ('sel', ['4', '빨리 끝나는 강의부터 배정', '남아 있는 시간이 많게 → 이 problem 의 답 (optimal 인 strategy)'])], ['10%', '34%', '56%'])}
 <p>1, 2, 3번 strategy 는 counterexample 가 있기 때문에 별로이다.</p>
 <div class="figrow"><figure>{fig_iv([(0, 5), (5, 10), (4, 6)], ['b', 'c', 'a'], bad=(2,), hi=10, W=330, title='1번 counterexample')}<figcaption>1번: a 를 고르면 1개, b, c 를 고르면 2개</figcaption></figure>
 <figure>{fig_iv([(0, 10), (1, 3), (4, 6), (7, 9)], ['a', 'b', 'c', 'd'], bad=(0,), hi=10, W=330, title='2번 counterexample')}<figcaption>2번: a 를 고르면 1개, b, c, d 를 고르면 3개</figcaption></figure></div>
 <figure>{fig_iv([(0, 4), (4, 8), (8, 12), (12, 16), (7, 9), (3, 5), (3, 5), (3, 5), (11, 13), (11, 13), (11, 13)], ['b', 'c', 'd', 'e', 'a', 'f', 'g', 'h', 'i', 'j', 'k'], bad=(4,), hi=16, W=680, title='3번 반례')}<figcaption>3번: 겹침이 가장 적은 a 를 먼저 고르면 c, d 를 못 써서 3개, b, c, d, e 를 고르면 4개</figcaption></figure>'''),
 unit('4번 strategy 의 algorithm', f'''{code('pseudocode', '빨리 끝나는 강의부터 배정', """
1. F 값의 ascending order 로 sort    # O(n log n)
2. L = [0], k = 0                        # L: 선택한 강의의 set
                                         # k: 가장 최근에 배정을 마친 강의 index
3. for i in range(1, n):
       if F[k] <= S[i]:
           L.append(i), k = i
4. return L / len(L)                     # 정하기 나름""")}
 <ul class="dot"><li>1번 sort: O({v('n')} log {v('n')}) (sort 는 이것이 optimal, 이보다 좋을 수 없음)</li>
 <li>3번 for 문: O({v('n')})</li>
 <li>따라서 소요시간은 {hl(f'O({v("n")} log {v("n")})')}</li></ul>'''),
 unit('example 에 적용', f'''<p>0번부터 보면서, 마지막으로 배정한 강의가 끝나는 시간보다 뒤에 시작하는 강의를 고른다. 0번(끝 4) → 3번(시작 5, 끝 7) → 7번(시작 8, 끝 11) → 10번(시작 12).</p>
 {table(['^i', '^S[i]', '^k 번, F[k]', '^F[k] ≤ S[i] ?'], trace, ['25%'] * 4)}
 <figure>{fig_iv(list(zip(S, F)), [str(i) for i in range(n)], sel=set(L), title='고른 강의')}<figcaption>노랑 = 고른 강의 → L = [0, 3, 7, 10], len(L) = 4</figcaption></figure>'''),
 unit('optimality 증명 (귀류법)', f'''<p>greedy strategy 로 구한 solution: (0, 3, 7, 10). 강의는 끝나는 시간 순으로 정렬되어 있다.</p>
 {proof('빨리 끝나는 강의부터 배정하는 strategy 는 optimal 이다', [
   ('as', '가정', f'(0, 3, 7, 10) 은 optimal solution 이 아니다 → 4개가 optimal solution 이 아니라는 것은 최소 5개가 있다는 것 → optimal solution 을 {a(1)}, {a(2)}, {a(3)}, {a(4)}, {a(5)} 라고 하자 (서로 겹치지 않음)', '귀류법으로 증명하기 위해 부정으로 가정'),
   ('', f'{a(1)} → 0', f'전체 중 가장 빨리 끝나는 강의는 0번 → 0번이 {a(1)} 보다 먼저 끝남{fn("보충", "같이 끝나도 된다 (F[0] ≤ F[a₁]). 끝나는 시간이 같아도 바꿔치기는 그대로 성립한다.")} → {a(1)} 을 0 으로 대체 가능 → (0, {a(2)}, {a(3)}, {a(4)}, {a(5)})', 'greedy strategy 가 가장 빨리 끝나는 강의를 골랐으므로 (정렬되어 있음)'),
   ('', 'set', f'{sb("G", 1)}: 0번 강의와 겹치지 않는 강의들의 set, &nbsp;{sb("A", 1)}: {a(1)} 강의와 겹치지 않는 강의들의 set → {hl(sb("A", 1) + " ⊂ " + sb("G", 1))}{fn("판서 정정", "처음 필기는 G₁ ⊂ A₁ 이었으나 방향이 반대 — A₁ 이 G₁ 에 포함된다. 등호 없는 포함 기호.")}', f'{a(1)} 보다 앞에서 끝나는 강의는 있을 수 없음 (greedy strategy 가 가장 먼저 끝나는 0번을 골랐으므로) → {a(1)} 과 겹치지 않는 강의는 0번과도 겹치지 않음'),
   ('', f'{a(2)} → 3', f'3번 = {sb("G", 1)} 중 가장 빨리 끝나는 강의 (greedy strategy) → {sb("G", 1)} 이 {sb("A", 1)} 을 포함하므로 {sb("A", 1)} 중에 3번보다 빨리 끝나는 강의는 없음 → {a(2)} 를 3 으로 바꿔도 됨', ''),
   ('', '연쇄', f'이것을 연쇄적으로 하면 {a(3)} → 7, {a(4)} → 10 → (0, 3, 7, 10, {a(5)})', ''),
   ('x', '모순', f'가정대로라면 10번보다 뒤에 시작하는 {a(5)} 가 존재 → for i in range(1, n) 은 모든 index 를 훑으므로 greedy strategy 가 {a(5)} 를 안 골랐을 수가 없음 → 그런데 구한 해에 {a(5)} 가 없음', ''),
   ('ok', '결론', '가정은 모순 → 빨리 끝나는 강의 순서로 가능하게 넣는 strategy = optimal', '')])}'''),
]))

# 5 ──────────────────────────────
crow = [[x, str(FREQ[x]), {'a': '000', 'b': '001', 'c': '010', 'd': '011', 'e': '100', 'f': '101'}[x], CODE[x], str(len(CODE[x])), str(FREQ[x] * len(CODE[x]))] for x in 'abcdef']
CH.append(('5', 'Huffman coding', '10주차 1, 2차시, example 4', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>문자를 bit 로 표현하는 {hl('variable-length code')} 만들기 — 전체 사용 bit 수를 줄이기</dd>
 <dt>input</dt><dd>문자들과 각 문자의 frequency (나오는 횟수)</dd>
 <dt>output</dt><dd>cost 가 최소인 binary tree (= 각 문자의 prefix-free code)</dd>
 <dt>example</dt><dd>a 43, b 13, c 12, d 16, e 9, f 7 (합 100)</dd>
 <dt>strategy</dt><dd>{hl('frequency 가 가장 적은 두 개씩 묶기')} (Huffman coding)</dd></dl>'''),
 unit('fixed-length code (고정 길이 코드)', f'''<ul class="dot"><li>ASCII code: 키보드(영문 기준)의 문자를 컴퓨터는 2진수로 변환해야 함 — 'A' = 65, 'B' = 66, '+' = 43, 2진수로 8 bit ('A' = 01000001){fn("보충", "2진수로 바꾸는 method 를 알아야 하는 것이 아니라 그냥 알려 주신 것.")}</li>
 <li>하나의 문자를 무조건 8 bit 로 나타내므로 {hl('fixed-length code')} → 영문 100자를 쓰면 800 bit</li>
 <li>한글은 8 bit 로 부족해 16 bit(2 bytes)를 씀 (Unicode)</li></ul>'''),
 unit('variable-length code (가변 길이 코드)', f'''<ul class="dot"><li>영어 100자를 쓰면 모음 a, e, i, o, u 는 많이 나오고, 잘 안 쓰는 알파벳(y, x, z, q 등)은 적게 나옴 → fixed-length code 로 다 똑같이 8 bit 를 쓰면 비효율</li>
 <li>{hl('많이 나오는 문자에는 적은 bit, 적게 나오는 문자에는 많은 bit')} → variable-length code</li></ul>
 <p>문자가 a ~ f 만 있고, frequency(빈도수, 나오는 횟수)를 세어 봤다고 하자. frequency 를 다 더하면 100.</p>
 {table(['문자', '^frequency', '^fixed-length (3 bit)', '^variable-length', '^bit 수', '^frequency × bit'], crow + [('tot', ['합계', '100', '300 bit', '', '', hl('230 bit')])], ['14%', '14%', '20%', '18%', '14%', '20%'])}
 <ul class="dot"><li>문자 6개 → 3 bit 필요 (2<sup>3</sup> 개를 표현하는 것이 3 bit) → fixed-length: 100 × 3 = 300 bit</li>
 <li>variable-length: 1 bit 43번, 3 bit 41번 (13 + 12 + 16), 4 bit 16번 (9 + 7) → 43 + 123 + 64 = 230 bit → fixed-length 보다 유용{fn("판서 정정", "f 의 code 는 1100 (처음 판서 1110 은 오류, 뒤에서 1100 으로 다시 씀). 1110 이면 d(111) 가 앞부분이 되어 prefix-free 가 깨진다.")}</li></ul>'''),
 unit('prefix-free code', f'''<p>더 줄이려고 0, 1, 00, 01, 10, 11 로 배정하면 안 된다. 예를 들어 00101100 이 입력되면 앞의 00 을 aa 로 읽을지 c 로 읽을지 컴퓨터가 구분할 수 없다.</p>
 <dl class="def"><dt>prefix-free</dt><dd>어떤 문자의 code 가 {hl('다른 문자 code 의 prefix(앞부분)가 아닌')} code</dd></dl>
 <p>problem 은 prefix-free code 를 찾으면서 전체 사용 bit 수를 어떻게 줄일지이다.</p>'''),
 unit('binary tree 로 나타내기', f'''<figure>{FIG_HT}<figcaption>왼쪽 가지 0, 오른쪽 가지 1 — 네모(leaf) = 문자, 동그라미 = internal node</figcaption></figure>
 <ul class="dot"><li>root 에서 문자까지 온 길을 따라가면 code (예: e = 1101)</li>
 <li>{hl('leaf node 만 문자')}와 1 : 1 로 대응시키므로, 그 과정의 internal node 는 문자가 아님 → 어떤 code 도 다른 code 의 prefix 가 될 수 없음 → binary tree 를 만족하면 prefix-free 가 자동으로 만족{fn("판서 정정", "판서 tree 는 d 가 한 단계 깊게, d 의 frequency 가 15 로 적혀 있었다. d = 111 (depth 3), frequency 16.")}</li></ul>'''),
 unit('cost(T) — 비용', f'''<p>문자 {v('x')}, frequency {f_('x')}, bit 수 {d_('T', 'x')} (= tree {T} 에서 {v('x')} 의 depth)</p>
 <div class="eq">{cost(T)} = <span class="sum">Σ<sub>{v('x')}</sub></span> {f_('x')} · {d_('T', 'x')}</div>
 <p>이 값을 {hl('최소화하는 tree T')}가 우리가 찾는 variable-length code 이다. example tree 의 cost = 230.</p>'''),
 unit('greedy strategy: frequency 가 가장 적은 두 개씩 묶기', f'''<ul class="dot"><li>frequency 의 ascending order 로 sort: f 7, e 9, c 12, b 13, d 16, a 43{fn("보충", "sort 는 안 해도 되지만 보기 쉽게 하기 위해서라고 하셨다.")}</li>
 <li>{hl('frequency 가 가장 적은 2개를 묶어')} tree 를 만들고, 묶은 것은 두 frequency 의 합으로 대표</li></ul>
 {table(['^step', '묶는 두 개', '^대표 frequency'], [[str(i + 1), f'{x[1]} ({x[0]}) + {y[1]} ({y[0]})', str(s)] for i, (x, y, s) in enumerate(M1)], ['15%', '55%', '30%'])}
 <ul class="dot"><li>묶은 순서대로 tree 를 만들면 앞 쪽의 tree (왼쪽 0, 오른쪽 1) → cost 가 최소인 binary tree {T} = 1 : 1 로 대응하는 code</li>
 <li>optimal tree 는 {hl('하나만 있는 것이 아님')} — 230 bit 가 optimal 인 것은 맞지만, 가지를 어디로 뻗느냐에 따라 tree 가 달라질 수 있음</li></ul>'''),
 unit('Huffman coding (허프만 코딩)', f'''<p>위의 method 를 {hl('Huffman Coding')}이라고 한다. frequency 가 가장 많은 문자는 depth 를 가장 얕게 해서 사용하는 bit 수를 줄인다 → 전체 bit 수를 줄이는 것이 목표.</p>
 <p>복습 example (10-2): a 3, b 7, c 15, d 20, e 40, f 60</p>
 {table(['^step', '묶는 두 개', '^대표 frequency'], [[str(i + 1), f'{x[1]} ({x[0]}) + {y[1]} ({y[0]})', str(s)] for i, (x, y, s) in enumerate(M2)], ['15%', '55%', '30%'])}'''),
 unit('pseudocode', f'''{code('pseudocode', 'Huffman', """
def Huffman(T):                 # T: binary tree (decode tree)
    while len(T) > 1:
        x = extract_min(T)      # T 에서 frequency 가 가장 적은 node 를 뺌
        y = extract_min(T)
        z = Node(left = x, right = y)
        f(z) = f(x) + f(y)      # f(): frequency
        insert(T, z)            # 새로 만든 node 를 tree 에 넣음
    return T""")}
 {table(['함수', '동작 (T 를 min heap 으로 생각)', '^시간'], [
   ['extract_min(T)', 'root(가장 작은 node)를 꺼내고, 마지막 node 를 root 로 옮겨 root 부터 heapify_down', f'O({v("h")}) = O(log {v("n")})'],
   ['insert(T, z)', 'z 를 T 의 마지막 node 자리에 두고 heapify_up', f'O({v("h")}) = O(log {v("n")})']], ['20%', '58%', '22%'])}
 <ul class="dot"><li>min heap: parent node 가 child 보다 작은 binary tree → root 가 가장 작음</li>
 <li>while 을 {v('n')} 번 수행{fn("보충", "정확히는 묶을 때마다 node 가 1개씩 줄어 n − 1 번 반복한다. Big-O 는 같다.")} × 한 번에 O(log {v('n')}) → 전체 {hl(f'O({v("n")} log {v("n")})')}</li></ul>'''),
 unit('증명하려는 것', f'''<p>Huffman coding 의 greedy strategy 가 optimal 인가: Huffman coding 의 결과 {T} 가 {hl('optimal decode tree 를 무조건 찾는다')} (정확히는 optimal decode tree 중 하나 — 여러 개일 수 있음).</p>
 <p>증명은 보조 명제 2개를 먼저 보이고, 귀납법 안에서 귀류법을 쓴다.</p>'''),
 unit('보조 명제 1', f'''<dl class="def"><dt>명제</dt><dd>frequency 가 가장 작은 두 문자 {v('x')}, {v('y')} 를 {hl('가장 깊은 곳에 sibling node 로 갖는 optimal decode tree 가 항상 존재')}한다.</dd></dl>
 <figure>{FIG_L1}<figcaption>가장 깊은 sibling a, b 는 x, y 가 아님 → x 와 a 의 자리를 바꾼 tree T′</figcaption></figure>
 {proof('보조 명제 1의 증명 (귀류법)', [
   ('as', '가정', f'명제의 부정: 그런 optimal tree 가 하나도 존재하지 않는다 → optimal tree {T} 에서 가장 깊은 sibling {v("a")}, {v("b")} 는 {v("x")}, {v("y")} 가 아니고, {v("x")} 는 중간 어딘가에 있음', ''),
   ('', '교환', f'{T} 에서 {v("x")} 와 {v("a")} 의 위치를 바꾼 tree 를 {T}′ 이라 하자', f'달라진 것은 {v("x")} 와 {v("a")} 뿐 → 나머지 leaf 의 cost 는 같으므로 {v("x")}, {v("a")} 만 비교'),
   ('', 'cost 차', f'{cost(T)} − {cost(T + "′")} = {f_("x")}{d_("T", "x")} + {f_("a")}{d_("T", "a")} − {f_("x")}{d_("T′", "x")} − {f_("a")}{d_("T′", "a")}{fn("판서 정정", "판서는 cost(T′) = f(a)·d<sub>T′</sub>(a) + f(a)·d<sub>T′</sub>(a) — 앞 항은 f(x)·d<sub>T′</sub>(x).")}', f'교환했으므로 {d_("T′", "x")} = {d_("T", "a")}, {d_("T′", "a")} = {d_("T", "x")}'),
   ('', '', f'= ({f_("x")} − {f_("a")}) · ({d_("T", "x")} − {d_("T", "a")}){fn("판서 정정", "판서의 (d<sub>T</sub>(x) = d<sub>T</sub>(a)) 는 빼기: (d<sub>T</sub>(x) − d<sub>T</sub>(a)).")}', ''),
   ('', '부호', f'{f_("x")} − {f_("a")} ≤ 0, &nbsp;{d_("T", "x")} − {d_("T", "a")} ≤ 0 → 곱 ≥ 0 → {cost(T)} ≥ {cost(T + "′")}', f'{v("x")} 는 frequency 가 가장 작고, {v("a")} 는 가장 깊은 곳에 있음'),
   ('', '의미', f'tree 의 cost 를 증가시키지 않고 {v("x")} 와 {v("a")} 를 바꿔 {v("x")} 를 가장 깊은 곳에 둘 수 있다 → {T}′ 도 optimal{fn("판서 정정", "판서는 \"T′ 은 optimal 이 아님\" — cost 가 늘지 않으므로 T′ 도 optimal 이다.")} → 같은 method 로 {v("y")} 와 {v("b")} 를 바꾼 {T}″ 도 optimal', ''),
   ('x', '모순', f'{T}″ 은 {v("x")}, {v("y")} 를 가장 깊은 sibling 으로 갖는 optimal tree ↔ 그런 tree 가 하나도 없다는 가정', ''),
   ('ok', '결론', '가정이 틀렸다 → 명제가 참', '')])}'''),
 unit('귀납법의 틀', f'''<p>증명할 것: Huffman tree {T} 는 optimal decode tree 를 보장한다 (문자 개수 {v('n')} 에 대한 귀납법).</p>
 {table(['단계', '내용'], [['1. 바닥 조건', f'{v("n")} = 2: Huffman tree 는 optimal 이다 (자명)'], ['2. 귀납 가정', f'{v("n")} &lt; {v("k")} 일 때 Huffman tree {T} 는 optimal 이라고 가정 (증명할 필요 없음, 증명을 위한 가정)'], ['3. 귀납 단계', f'{v("n")} = {v("k")} 일 때 Huffman tree {T} 가 optimal 임을 증명 → 증명 끝']], ['22%', '78%'])}
 <p>2 일 때 성립 → 3 일 때 성립 → 4 일 때 성립 → … 모든 {v('n')} 에서 성립. 바닥 조건은 자명하므로 3단계를 보이면 된다.</p>'''),
 unit('보조 명제 2', f'''<dl class="def"><dt>명제</dt><dd>문자 {v('n')} 개에 대한 decode tree {v('B')} 에서 가장 깊은 두 sibling node {v('u')}, {v('v')} (frequency 상관없음)를 parent {v('w')} 하나로 합친 tree 를 {v('B')}′ ({v('n')} − 1 개, {f_('w')} = {f_('u')} + {f_('v')}) 이라 하면 {hl(f'{cost(v("B"))} − {cost(v("B") + "′")} = {f_("u")} + {f_("v")}')}</dd></dl>
 <figure>{FIG_L2}<figcaption>u, v 를 빼고 그 parent w 를 leaf 로 둔 tree B′</figcaption></figure>
 {proof('보조 명제 2의 증명', [
   ('', '차이', f'{cost(v("B"))} − {cost(v("B") + "′")} = {f_("u")}{d_("B", "u")} + {f_("v")}{d_("B", "v")} − {f_("w")}{d_("B′", "w")}', '달라진 것은 u, v 가 w 가 된 것뿐 → 나머지는 같아서 빠짐'),
   ('', '대입', f'= {f_("u")}{d_("B", "u")} + {f_("v")}{d_("B", "u")} − ({f_("u")} + {f_("v")})({d_("B", "u")} − 1){fn("판서 정정", "판서의 d<sub>B′</sub>(u) − 1 은 d<sub>B</sub>(u) − 1 (w 는 u 보다 한 칸 위).")}', f'sibling 이므로 {d_("B", "v")} = {d_("B", "u")}, parent 이므로 {d_("B′", "w")} = {d_("B", "u")} − 1, {f_("w")} = {f_("u")} + {f_("v")}'),
   ('', '전개', f'= ({f_("u")} + {f_("v")}){d_("B", "u")} − ({f_("u")} + {f_("v")}){d_("B", "u")} + ({f_("u")} + {f_("v")})', ''),
   ('ok', '결과', f'= {f_("u")} + {f_("v")}', 'sibling 두 leaf 를 합치면 cost 가 두 frequency 의 합만큼 줄어든다')])}'''),
 unit('귀납 3단계: n = k 일 때 Huffman tree T 는 optimal', f'''<figure>{FIG_T}<figcaption>T 의 가장 깊은 곳의 x, y 를 빼고 parent z 를 leaf 로 둔 tree T′ (문자 k − 1 개)</figcaption></figure>
 <p>보조 명제 2 를 적용하면 {cost(T)} − {cost(T + "′")} = {f_("x")} + {f_("y")}, 즉 {hl(f'{cost(T + "′")} = {cost(T)} − {f_("x")} − {f_("y")}')}</p>
 {proof('귀류법', [
   ('as', '가정', f'{T} 가 optimal 이 아니다 → 다른 optimal tree {T}″ 이 있다: {cost(T + "″")} &lt; {cost(T)}', ''),
   ('', '고르기', f'보조 명제 1 에 의해 {T}″ 으로 {v("x")}, {v("y")} 가 가장 깊은 곳에 sibling 으로 있는 optimal tree 를 고를 수 있다{fn("확인 필요", "필기에는 \"임의의 x, y\" 로 적혀 있지만, 여기서 x, y 는 frequency 가 가장 작은 두 문자여야 한다. 교수님이 이 자리에서 보조 명제 1 을 썼다고 하셨다 (말하는 것을 깜빡하셨다고 함).")}', '처음에 먼저 증명한 명제를 여기서 씀'),
   ('', '합치기', f'{T}″ 의 {v("x")}, {v("y")} 를 parent {v("z")} 로 합친 tree 를 {T}″ − {{{v("x")}, {v("y")}}} 라 하면 (문자 {v("k")} − 1 개, 보조 명제 2): {cost(T + "″ − {x, y}")} = {cost(T + "″")} − {f_("x")} − {f_("y")}', "T‴ 은 ′ 이 너무 많아 헷갈려서 이렇게 이름 지었다고 하심"),
   ('', '비교', f'{cost(T + "″")} &lt; {cost(T)} 이므로 {cost(T + "″ − {x, y}")} &lt; {cost(T)} − {f_("x")} − {f_("y")} = {hl(cost(T + "′"))}', ''),
   ('', '귀납 가정', f'{T}′ 은 {v("k")} − 1 개의 문자를 Huffman algorithm 으로 찾은 결과 → 귀납 가정 ({v("n")} &lt; {v("k")}) 에 의해 {T}′ 은 optimal', ''),
   ('x', '모순', f'{v("k")} − 1 개 문자의 optimal tree {T}′ 보다 cost 가 더 작은 tree {T}″ − {{{v("x")}, {v("y")}}} 가 존재 (작거나 같은 것도 아니고 작다) → 모순', ''),
   ('ok', '결론', f'{T} 는 optimal 이다 → 귀납법 3단계 증명 → Huffman coding 은 항상 optimal decode tree 를 찾는다', '')])}'''),
]))

build(OUT, title='Greedy 개념노트', run='알고리즘 - 개념노트 - Greedy',
      kick='알고리즘 · 윤지현 교수님 · 9주차 2차시 ~ 10주차 2차시', h1='Greedy Method', h1_en='그리디 방법',
      chapters=CH, pdf='greedy.pdf', pre_page=('용어 표기', glossary([
        ('기본', [('greedy method', '그리디 방법'), ('strategy', '전략'), ('choice', '선택'), ('method', '방법'), ('algorithm', '알고리즘')]),
        ('문제 · 답', [('problem', '문제'), ('example', '예시 · 예제'), ('input', '입력'), ('solution', '해'), ('optimal', '최적'), ('optimal solution', '최적해'), ('optimality', '최적성'), ('counterexample', '반례')]),
        ('진행', [('sort', '정렬'), ('ascending order', '오름차순'), ('recursive call', '재귀 호출'), ('step', '단계'), ('cost', '비용'), ('index', '인덱스')]),
        ('자료구조', [('tree', '트리'), ('binary tree', '이진 트리'), ('node', '노드'), ('root', '루트'), ('leaf', '리프'), ('internal node', '중간 노드'), ('parent · child', '부모 · 자식'), ('sibling', '형제'), ('depth', '깊이'), ('set', '집합'), ('list', '리스트')]),
        ('Huffman', [('Huffman coding', '허프만 코딩'), ('bit', '비트'), ('code', '코드'), ('fixed-length · variable-length', '고정 길이 · 가변 길이'), ('frequency', '빈도수'), ('pseudocode', '의사코드')]),
        ('다른 기법', [('Divide and Conquer', '분할 정복'), ('Dynamic Programming (DP)', '동적 계획법')])],
        note='한글 그대로: 문제 상황 단어 (거스름돈 · 동전 · 강의 · 강의실 · 일 · 소요시간 · 배정), 수학 용어 (자연수 · 유리수 · 무리수 · 약수 · 배수 · 최대공약수 · 서로소), 증명 용어 (명제 · 가정 · 결론 · 모순 · 귀류법 · 귀납법 · 교환 · 보조 명제).')))
print('ok', OUT, len(FN), 'notes')
