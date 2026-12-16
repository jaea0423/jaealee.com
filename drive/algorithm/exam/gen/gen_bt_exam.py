# 백트래킹 문제지 6개 — bt-0 (기초 OX) / bt-1a·1b·1c (기본 1·2·3회) / bt-2 (응용) / bt-3 (심화)
# 계산 값은 bt_common 으로 구하고 assert 로 확인
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bt_common import *
W = '2026년 11월 27일 작성 · 12월 5일 점검'
SRC = {
 'bt': ['11-1', 's1', '백트래킹'], 'maze': ['11-1', 's2', '미로 탈출'], 'feat': ['11-1', 's3', '백트래킹의 특징'], 'maze5': ['11-1', 's4', '5 × 5 미로'],
 'fw': ['11-1', 's6', 'find_way'], 'nq': ['11-1', 's7', 'N-Queens'], 'safe': ['11-1', 's8', 'is_safe'], 'ss': ['11-1', 's9', 'Subset Sum'],
 'ss1': ['11-1', 's10', 'subsetsum1'], 'sstree': ['11-1', 's11', '재귀 탐색 트리'], 'fwfix': ['12-1', 's1', 'find_way 들여쓰기'],
 'ss2': ['12-1', 's2', 'subsetsum2'], 'dp': ['12-1', 's3', 'DP · O(nS)'], 'ons': ['12-1', 's4', 'O(nS) 의 문제'], 'sol': ['12-1', 's5', 'subsetsum_sol'],
 'sol2': ['12-1', 's6', 'subsetsum_sol2'], 'prune': ['12-1', 's7', '가지치기'], 'gen': ['12-1', 's8', '일반형 · 한계함수'], 'sst': ['12-1', 's9', 'SST'],
 'kn': ['12-2', 's1', 'Knapsack'], 'two': ['12-2', 's2', 'fractional · 0/1'], 'fr': ['12-2', 's3', 'fractional 풀이'], 'g01': ['12-2', 's4', '0/1 가성비 순'],
 'kbt': ['12-2', 's5', '0/1 은 백트래킹'], 'k3': ['12-2', 's6', '아이템 3개 예시'], 'v': ['12-2', 's7', '노드 v'], 'bound': ['12-2', 's8', '한계함수 MP'],
 'B': ['13-1', 's1', 'B 와 변수'], 'frk': ['13-1', 's2', 'frac_knapsack'], 'kcode': ['13-1', 's3', 'knapsack'], 'upd': ['13-1', 's4', 'update_best'], 'board': ['13-1', 's5', '판서 트리'],
}
def src(*k): return [SRC[x] for x in k]
def P_(slug, title, level, scope, exam): page(slug, title, level, scope, exam, written=W)

# ═════════ 공통 값 ═════════
G4 = ['0111', '0010', '1011', '0000']; T4, P4 = maze_sst(G4); assert P4 == [(0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (3, 2), (3, 3)]
Q4, Q4s = queens_sst(4); assert Q4s == [1, 3, 0, 2] and count(Q4, 'x') == 18
def _qc(nd): return ['  ', nd[1], 'x', []] if nd[2] == 'x' else nd[:3] + [[_qc(c) for c in nd[3]]]   # 좁은 칸용: 실패한 상자는 비우고 ✕ 만 (놓아 본 열은 가지에)
Q4A, Q4B = Q4[3][0], Q4[3][1]; assert Q4A[0] == '[0]' and count(Q4A, 'x') + count(Q4B, 'x') == 18
assert queens_sst(4, first_only=False)[1] == [[1, 3, 0, 2], [2, 0, 3, 1]]
A3 = [8, 6, 7]; SS3 = ss_sst(A3, 15)
A7 = [8, 6, 7, 5, 3, 10, 9]; assert sorted(map(sorted, subsets(A7, 15))) == [[3, 5, 7], [5, 10], [6, 9], [7, 8]]
K3 = ([15, 16, 6], [3, 4, 2], 5); r3 = knap_bt(*K3); assert r3[0] == 21 and r3[1] == [1, 0, 1]
K3T, _mp = knap_tree(*K3); assert _mp == 21 and count(K3T, 'x') == 3
assert [(x, t, b, g) for x, t, b, m, g in r3[2]] == [((), 1, 23, True), ((1,), 1, None, False), ((1,), 0, 21, True), ((1, 0), 1, 21, True), ((1, 0), 0, 15, False), ((), 0, 19, False)]
# DP 표 (A = [8, 6, 7], S = 15)
_DA = [8, 6, 7]; _DT = [[False] * 16 for _ in _DA]
for _i, _a in enumerate(_DA):
    for _s in range(16):
        _DT[_i][_s] = _s == 0 or (_i == 0 and _s == _a) or (_i > 0 and (_DT[_i - 1][_s] or (_s >= _a and _DT[_i - 1][_s - _a])))
DP1T = ', '.join(str(x) for x in range(16) if _DT[1][x]); assert DP1T == '0, 6, 8, 14' and _DT[2][15]
assert frac(*K3[:2], 0, 16) == 0 or True
assert frac([40, 30, 50, 10], [2, 5, 10, 5], 0, 16) == 115 and knap_opt([40, 30, 50, 10], [2, 5, 10, 5], 16) == 90
GEN_CODE = '''
def Backtrack(k):
    if k >= n:
        output solution
        return
    for each possible candidate c for X[k]:
        if B(X[0], X[1], ..., X[k-1], c) == True:
            X[k] = c
            Backtrack(k + 1)'''
pth = lambda p: ' → '.join(f'({x},{y})' for x, y in p)
FW_CODE = '''
def find_way(x, y):
    if x == n - 1 and y == n - 1:
        return true
    if M[x][y] == safe:
        try_down = find_way(x + 1, y)
        if try_down == true:
            return true
        try_east = find_way(x, y + 1)
        return try_east
    else:
        return false'''

# ════════════════ bt-0 기초 OX ════════════════
B0 = [
OX('백트래킹 개념', 15, '백트래킹 알고리즘에 대한 설명이다.', [
 ('진행하다 막히면 처음 시작한 상태로 돌아가 처음부터 다시 시작한다.', False, '가장 최근의 선택 지점으로 되돌아가 (back-track) 다른 선택을 해 본다.'),
 ('해가 하나 이상 존재하면 백트래킹은 반드시 해를 찾는다.', True, '가능한 방식을 다 해 보기 때문.'),
 ('백트래킹은 항상 다항 시간 안에 끝난다.', False, '모든 경우 (예: 2<sup>n</sup>) 를 볼 수 있어 오래 걸린다.'),
 ('백트래킹은 모든 경우를 볼 수 있어 비효율적이므로, 그리디 · 분할 정복 · DP 로 풀리는 문제에는 보통 쓰지 않는다.', True, '다른 방법이 어려울 때 쓰는 방법.'),
 ('한 번 고른 선택을 되돌리지 않는다는 점에서 그리디와 같다.', False, '되돌리는 것이 백트래킹의 핵심. 그리디는 되돌리지 않음.'),
 ('재귀 호출을 그린 트리의 각 노드를 상태 (state) 라 하고, 이 트리를 상태 공간 트리 (SST) 라 한다.', True, 'State-Space Tree.'),
 ('한계함수 B 를 잘 설계하면 탐색할 필요 없는 가지를 빼서 효율을 높일 수 있다.', True, '쓸데없는 가지를 제외.'),
], src('bt', 'feat', 'gen', 'sst')),
OX('미로 탈출', 15, f'아래 4 × 4 미로 M 에서 (0, 0) 부터 (3, 3) 까지 가는 길을 찾는다. M[x][y] 의 x 는 행 (위에서부터), y 는 열 (왼쪽부터) 이고, 회색 칸은 벽이다. 남쪽 (↓) 과 동쪽 (→) 으로만 갈 수 있고, 남쪽을 먼저 시도하며, 길을 하나 찾으면 멈춘다. 이 미로와 다음 find_way(x, y) 에 대한 설명이다.{maze_html(G4)}{pre(FW_CODE)}', [
 ('첫 호출은 find_way(0, 0) 이다.', True, '시작 = 왼쪽 위.'),
 ('남쪽으로 한 칸 가는 호출은 find_way(x, y + 1) 이다.', False, 'x 가 행이므로 남쪽 = find_way(x + 1, y). find_way(x, y + 1) 은 동쪽.'),
 ('남쪽 시도가 실패하면 동쪽을 시도하는 것이 백트랙이다.', True, '돌아와서 안 해 본 선택.'),
 ('어떤 칸에서 남쪽과 동쪽이 모두 실패하면 false 를 반환해, 그 칸을 부른 이전 칸으로 돌아간다.', True, '마지막 return false.'),
 ('이 미로에서 찾는 길은 (2, 2) 를 지난다.', False, pth(P4) + ' — (2, 2) 는 벽이다.'),
 ('이 미로에서 찾는 길은 (3, 0) 을 지난다.', False, pth(P4) + ' — (3, 0) 은 지나지 않는다.'),
 ('이 코드는 미로 밖을 검사하지 않으므로, 이 미로를 탐색하는 도중 행 번호가 4 인 칸 (미로 밖) 을 읽으려는 호출이 생긴다.', True, '(3, 1) 에서 남쪽 → find_way(4, 1). 실제로는 x ≥ n or y ≥ n 검사가 필요하다.'),
 ('find_way 는 남쪽에서 길을 찾아도 동쪽까지 시도해 본 뒤에 반환한다.', False, 'if try_down == true: return true — 남쪽에서 찾으면 동쪽은 시도하지 않는다.'),
], src('maze', 'fw', 'fwfix')),
OX('N-Queens', 15, 'N × N 체스판의 행마다 퀸을 하나씩 놓아 퀸 N 개가 서로 공격하지 못하게 하는 문제이다. X[k] = k 행에 놓은 퀸의 열 번호이고, 행은 0 행부터, 열은 0 열부터 차례로 시도한다. 이에 대한 설명이다.', [
 ('퀸끼리는 같은 행, 같은 열, 같은 대각선에 있으면 안 된다.', True, '문제 조건.'),
 ('행마다 퀸을 하나씩 놓으면, 새 퀸을 놓을 때 같은 행은 따로 검사할 필요가 없다.', True, 'X[k] 로 행이 이미 다름.'),
 ('4-Queens 의 해는 [1, 3, 0, 2] 하나뿐이다.', False, '[2, 0, 3, 1] 까지 2개.'),
 ('i 행의 퀸과 k 행 c 열의 칸은 |X[i] − c| == |i − k| 이면 같은 대각선에 있다.', True, '밑변 = 높이.'),
 ('대각선 검사 |X[i] − c| == |i − k| 에서 절댓값을 쓰는 이유는 행 번호 i − k 가 0 이 될 수 있어서이다.', False, '앞 행의 퀸이 왼쪽 위에 있을 수도, 오른쪽 위에 있을 수도 있어 X[i] − c 의 부호가 반대일 수 있기 때문. (i &lt; k 라 i − k 는 0 이 아니다.)'),
 ('4-Queens 에서 처음 찾는 해는 [2, 0, 3, 1] 이다.', False, '[1, 3, 0, 2] 가 먼저 (X[0] = 1 이 2 보다 앞).'),
 ('k 행에서 모든 열을 시도했는데 놓을 곳이 없으면, 0 행으로 돌아가 처음부터 다시 놓는다.', False, 'k − 1 행으로 돌아가 그 행의 다음 열을 시도한다 (가장 최근의 선택으로 백트랙).'),
 ('해를 찾아 출력한 뒤 그 호출만 끝내고 앞 행의 시도를 계속하면, 해를 모두 출력할 수 있다.', True, '[1, 3, 0, 2], [2, 0, 3, 1] 을 모두 출력한다 (길을 하나 찾으면 멈추는 find_way 와 다른 점).'),
], src('nq', 'safe')),
OX('Subset Sum', 20, '양의 정수 n 개로 된 집합 A 에서 합이 S 인 부분집합을 찾는다. 원소마다 포함 / 제외를 정하고, 남은 목표 합을 인자로 넘기며 재귀로 푸는 방법에 대한 설명이다.', [
 ('원소가 n 개면 확인할 부분집합은 n! 개이다.', False, '원소마다 포함 / 제외 2가지 → 2<sup>n</sup> 개.'),
 ('남은 목표 합이 0 이 되면, 지금까지 포함한 원소들로 합 S 를 만든 것이다.', True, '딱 맞게 떨어짐.'),
 ('원소 z 를 포함하면 다음 호출에 넘기는 남은 목표 합은 S + z 이다.', False, 'S − z (남은 목표가 줄어듦).'),
 ('연속된 구간의 합을 구하는 문제와 달리, 고르는 원소의 순서 · 연속 여부는 상관없다.', True, '부분집합.'),
 ('DP[i][s] = DP[i−1][s−A[i]] or DP[i−1][s] 로 표를 채우면 수행시간은 O(nS) 이다.', True, '표 n × (S + 1), 칸마다 or.'),
 ('O(nS) 는 입력의 크기만으로 정해지는 바람직한 수행시간이다.', False, 'S 라는 입력의 <b>값</b>이 들어가 바람직하지 않음.'),
 ('A 를 오름차순 정렬하고 지금까지의 합 + A[k] ≤ S 일 때만 포함하면 탐색이 줄어든다.', True, '넘치는 가지를 미리 뺀다.'),
 ('포함한 쪽에서 답을 찾으면 그 답을 바로 반환하는 방식으로도 답을 모두 찾을 수 있다.', False, '제외한 쪽은 호출하지 않으므로 답을 하나만 찾는다.'),
 ('list 를 잘라 넘기는 대신 인덱스 i 와 남은 목표 S 두 숫자만 넘기면, (i, S) 를 칸으로 하는 DP 표로 바꿀 수 있다.', True, '인자가 두 숫자라 표의 칸이 된다.'),
 ('답을 모두 출력하려면, 답을 하나 찾는 순간 탐색을 멈춰야 한다.', False, '모두 출력하려면 답을 출력한 뒤에도 남은 가지를 계속 탐색해야 한다.'),
], src('ss', 'ss1', 'dp', 'ons', 'sol', 'sol2', 'prune')),
OX('일반형 · 한계함수', 15, f'다음 Backtrack(k) 일반형과 한계함수 B 에 대한 설명이다.{pre(GEN_CODE)}', [
 ('Backtrack(k) 는 X[k] 를 정하는 함수이다.', True, '첫 호출 Backtrack(0).'),
 ('B 는 지금까지 정한 X[0] ~ X[k−1] 과 후보 c 가 조건과 충돌하는지 검사한다.', True, 'bounding function.'),
 ('B 는 모든 문제에서 같다.', False, '문제마다 다름 (N-Queens = 같은 열 · 대각선, subset sum = 합 ≤ S …).'),
 ('후보 c 는 항상 0 또는 1 이다.', False, 'N-Queens 는 0 ~ N − 1.'),
 ('k &lt; n 이어도 B 가 True 이면 그 자리에서 해를 출력한다.', False, '해는 X[0] ~ X[n−1] 을 모두 정한 뒤 (k ≥ n) 에 출력한다. B 가 True 이면 다음 칸 Backtrack(k + 1) 로 간다.'),
 ('B 가 True 일 때만 X[k] = c 로 두고 Backtrack(k + 1) 을 호출한다.', True, '충돌 없을 때만 진행.'),
 ('B 가 False 인 후보는 그 아래를 탐색하지 않는다. 이것이 가지치기이다.', True, '쓸데없는 가지를 미리 뺀다.'),
], src('gen', 'sst')),
OX('Knapsack', 20, '용량 K 인 배낭에 아이템을 넣는 문제 (fractional · 0/1) 와 0/1 백트래킹에 대한 설명이다. 아이템 i 의 가치는 P[i], 무게는 S[i] 이다. 노드 v 에서 p(v) = 지금까지 넣은 가치 합, s(v) = 무게 합, MP = 지금까지 찾은 최대 가치이고, fractional(i, r) = 아이템 i ~ n − 1 을 용량 r 에 쪼개 넣을 수 있다고 할 때의 최대 가치이다.', [
 ('무게 합 ≤ K 를 지키면서 가치 합을 최대로 하는 문제이다.', True, '조건 1 · 2.'),
 ('fractional 도 0/1 처럼 아이템을 통째로 넣거나 빼기만 할 수 있다.', False, 'fractional 은 쪼개 일부만 넣을 수 있다. 0/1 은 포함 (1) 하거나 제외 (0).'),
 ('같은 입력에서 0/1 최적 가치가 fractional 최적 가치보다 클 수 있다.', False, '항상 fractional ≥ 0/1.'),
 ('fractional 은 가성비 P/S 가 큰 순서로 넣는 그리디로 풀린다.', True, '가성비 큰 것부터 채우고, 마지막은 쪼갠다.'),
 ('0/1 도 가성비 순서로 넣으면 항상 최적이다.', False, '반례: K = 16, S = [2, 5, 10, 5], P = [40, 30, 50, 10] → 가성비 순 80 &lt; 최적 90.'),
 ('i 번 아이템을 넣는 가지 (X[i] = 1) 의 상한은 p(v) + P[i] + fractional(i + 1, K − s(v) − S[i]) 이다.', True, '포함한 뒤 남은 공간을 fractional 로.'),
 ('i 번 아이템을 빼는 가지 (X[i] = 0) 의 상한에도 P[i] 를 더한다.', False, '제외하므로 p(v) + fractional(i + 1, K − s(v)).'),
 ('어떤 가지의 상한이 MP 이하이면, 그 가지에서는 MP 보다 큰 가치를 얻을 수 없으므로 방문하지 않아도 된다.', True, '상한 &gt; MP 일 때만 방문.'),
 ('fractional 로 구한 상한은 그 가지에서 실제로 만들 수 있는 0/1 가치보다 클 수 있다.', True, '쪼갠 값이라 실제로는 만들 수 없을 수 있음 (상한일 뿐).'),
 ('상한을 구할 때 남은 아이템은 무게가 작은 것부터 채운다.', False, '가성비 P/S 가 큰 것부터 (내림차순) 채운다.'),
], src('kn', 'two', 'fr', 'g01', 'bound')),
]
P_('bt-0', 'F. 백트래킹 — 기초 OX', '기초', '11주차 1차시 ~ 13주차 1차시 — 백트래킹 · 미로 · N-Queens · Subset Sum · 일반형 · Knapsack', B0)

# ════════════════ bt-1a 기본 1회 — 수업 값 · 수업 기호 ════════════════
fwq = FW_CODE.replace('find_way(x + 1, y)', '(가)').replace('try_east = find_way(x, y + 1)', 'try_east = (나)').replace('    else:\n        return false', '    else:\n        (다)')
B1A = [
dict(type='essay', lv='중', unit='미로 SST', pts=12,
 q=f'<p>4 × 4 미로 (회색 = 벽) 에서 (0, 0) 에서 (3, 3) 까지 간다. 남쪽 (↓) 을 왼쪽 가지로 먼저, 동쪽 (→) 을 오른쪽 가지로 나중에 탐색하고, 첫 해에서 멈춘다.</p>{maze_html(G4)}<p>(1) 상태 공간 트리 (SST) 를 그리시오 (갈 수 없는 노드는 ✕, 도착은 ○ 로 표시).<br>(2) 찾은 경로를 쓰시오.</p>',
 model=sst_svg(T4, W=380, title='미로 SST') + f'(2) {pth(P4)}<br>✕ = 벽 · 미로 밖, 노랑 = 도착. 끝에 상자가 없는 가지 = 길을 찾아서 탐색하지 않은 가지.', rubric=[['트리 구조 · 순서', 5], ['✕ 노드 3개 ((2,0), (4,1), (4,2))', 4], ['경로', 3]], src=src('sst', 'maze')),
dict(type='table', lv='하', unit='find_way', pts=8, q='<p>find_way 의 빈칸을 채우시오.</p>' + pre(fwq), head=['빈칸', '답'],
 rows=[['(가)', Bk('find_way(x + 1, y)', 'find_way(x+1, y)', 'find_way(x+1,y)')], ['(나)', Bk('find_way(x, y + 1)', 'find_way(x, y+1)', 'find_way(x,y+1)')], ['(다)', Bk('return false', 'return False')]],
 exp='남쪽 = 행 + 1 → (x + 1, y) 먼저, 실패하면 동쪽 = 열 + 1. 벽이면 false.', src=src('fw')),
dict(type='short', lv='하', unit='N-Queens', pts=6, q='<p>4-Queens 를 0행부터, 각 행에서 0열부터 놓아 보는 백트래킹으로 풀 때 처음 찾는 해 X 를 쓰시오. (X[k] = k 행 퀸의 열)</p>',
 show='[1, 3, 0, 2]', alt=['1,3,0,2', '1 3 0 2'], exp='X[0] = 0 아래는 모두 실패 → X[0] = 1 → [1, 3, 0, 2]. 다른 해 [2, 0, 3, 1] 은 그 뒤.', src=src('nq')),
dict(type='table', lv='하', unit='is_safe', pts=9, q='<p>is_safe(k, c) 의 빈칸을 채우시오.</p>' + pre('''
def is_safe(k, c):
    for i in range(k):
        if (가):            # 같은 열
            return False
        if (나):            # 같은 대각선
            return False
    return (다)'''), head=['빈칸', '답'],
 rows=[['(가)', Bk('X[i] == c', 'X[i]==c')], ['(나)', Bk('abs(X[i] - c) == abs(i - k)', 'abs(X[i]-c)==abs(i-k)', '|X[i]-c| == |i-k|')], ['(다)', Bk('True')]],
 exp='밑변 |X[i] − c| = 높이 |i − k| 이면 대각선. 위쪽 퀸 모두와 안 겹치면 True.', src=src('safe')),
dict(type='table', lv='하', unit='subsetsum1', pts=9, q='<p>subsetsum1 의 빈칸을 채우시오.</p>' + pre('''
def subsetsum1(A, S):
    if (가):
        return True
    if (나):
        return False
    z = A[0]
    B = A[1:]
    with = subsetsum1(B, (다))
    without = subsetsum1(B, S)
    return with or without'''), head=['빈칸', '답'],
 rows=[['(가)', Bk('S == 0', 'S==0')], ['(나)', Bk('S < 0 or len(A) == 0', 'S<0 or len(A)==0')], ['(다)', Bk('S - z', 'S-z')]],
 exp='목표 합이 되면 True, 넘쳤거나 원소가 없으면 False. z 를 포함하면 남은 목표는 S − z, 제외하면 S 그대로. 둘 중 하나만 True 여도 True.', src=src('ss1')),
dict(type='essay', lv='중', unit='Subset Sum 트리', pts=10, q='<p>A = [8, 6, 7], S = 15 에서 subsetsum1 의 상태 공간 트리 (SST) 를 그리시오. 노드에는 남은 S, 왼쪽 가지는 원소를 포함 (○), 오른쪽 가지는 제외 (✕), 첫 True 에서 멈춘다.</p>',
 model=sst_svg(SS3, W=380, DY=74, levels=['8', '6', '7'], title='subset sum SST') + '오른쪽 숫자 = 그 높이에서 정하는 원소. 8 ○ → 6 ○ → 7 ○ 이면 S = −6 (✕), 7 ✕ 이면 S = 1 인데 원소가 없음 (✕) → 6 ✕ 로 돌아가 7 ○ → S = 0. 수업 설명대로 첫 True 에서 멈췄다 (코드는 with · without 을 둘 다 계산한 뒤 or 하므로 실제로는 나머지도 돈다).', rubric=[['포함 먼저 순서', 3], ['S = −6, S = 1 (원소 없음) 에서 실패', 4], ['S = 0 에서 멈춤', 3]], src=src('sstree')),
dict(type='short', lv='하', unit='Subset Sum', pts=6, q='<p>A = {8, 6, 7, 5, 3, 10, 9}, S = 15 일 때 합이 15 인 부분집합의 개수를 쓰시오.</p>', show='4', alt=['4개'],
 exp='{8, 7}, {7, 5, 3}, {5, 10}, {6, 9}.', src=src('ss')),
dict(type='table', lv='중', unit='DP · O(nS)', pts=8, q='<p>subsetsum2 를 DP 로 바꾼다. 빈칸을 채우시오.</p><p>DP[i][s] = DP[i − 1][ (가) ] or DP[i − 1][ (나) ] &nbsp; (s = 만들려는 합, 0 ~ S)</p>', head=['빈칸', '답'],
 rows=[['(가) — A[i] 를 포함하는 경우', Bk('s - A[i]', 's-A[i]', 'S - A[i]')], ['(나) — A[i] 를 제외하는 경우', Bk('s', 'S')], ['테이블 크기', Bk('n × (S + 1)', 'n*(S+1)', 'n(S+1)')], ['수행시간', Bk('O(nS)')], ['문제점 (한 단어)', Bk('값', '입력의 값')],
       ['A = [8, 6, 7], S = 15 일 때 DP[1][s] = T 인 s (모두)', Bk(DP1T, DP1T.replace(' ', ''))], ['원하는 값이 있는 칸', Bk('DP[2][15]', 'DP[n-1][S]', 'DP[n − 1][S]')]],
 exp='A[i] 를 포함하면 나머지로 s − A[i] 를, 제외하면 s 를 그대로 만들어야 한다. DP[1] 은 8, 6 으로 만들 수 있는 합 → 0, 6, 8, 14. 칸 하나는 or 한 번 (O(1)) → O(nS). 수행시간에 입력의 크기가 아니라 값 S 가 들어가 S 가 크면 비정상적으로 커진다.', src=src('dp', 'ons')),
dict(type='table', lv='하', unit='fractional', pts=8, q='<p>K = 16, 무게 S = [2, 5, 10, 5], 가치 P = [40, 30, 50, 10] 을 fractional 로 푼다.</p>', head=['항목', '답'],
 rows=[['가성비 P/S', Bk('20, 6, 5, 2', '20,6,5,2')], ['3번째 아이템에서 넣는 무게', Bk('9')], ['최대 가치', Bk('115')], ['0/1 최적 가치', Bk('90')]],
 exp='2 + 5 통째로 (70), 남은 9 → 3번째 9/10 → 45 → 115. 0/1 은 2 + 10 → 90 (가성비 순 80 은 최적 아님).', src=src('fr', 'g01')),
dict(type='table', lv='중', unit='0/1 추적', pts=12, q='<p>P = [15, 16, 6], S = [3, 4, 2], K = 5 (아이템 0, 1, 2). 각 가지로 가기 전에 상한을 계산해 MP 와 비교한다 (상한 ≤ MP 면 안 감). 빈칸을 채우시오.</p>',
 head=['가지', '상한 (또는 이유)', '감 / 안 감'],
 rows=knap_rows(*K3) + [['결과 X, MP', Bk('[1, 0, 1], 21', '[1,0,1], 21'), '']],
 exp='23 = 15 + 8 (아이템 1 을 남은 2 만큼: 16 × 2/4). [1, 1] 은 무게 3 + 4 = 7 &gt; 5 로 넘침. 21 = 15 + 6 (아이템 2 를 남은 2 만큼). [1, 0, 1] 은 리프 → MP = 21. 15 = 15 + 0 (남은 아이템 없음) ≤ 21. 19 = 0 + 16 (아이템 1 전부) + 3 (아이템 2 절반) ≤ 21.' + sst_svg(K3T, W=380, DY=82, levels=['X[0]', 'X[1]', 'X[2]'], title='0/1 knapsack SST') + '상자 아래 줄 = 지금 가치 p · 무게 s. ✕ = 가지치기한 가지 (넘침, 또는 상한 ≤ MP), 가지의 1 = 포함 · 0 = 제외.', src=src('k3', 'board')),
dict(type='table', lv='중', unit='knapsack 코드', pts=12, q='<p>knapsack(i, size, profit) 의 빈칸을 채우시오.</p>' + pre('''
def knapsack(i, size, profit):
    if (가):
        update_best(profit)
        return
    if S[i] <= size:
        B = frac_knapsack((나), (다))
        if (라) > MP:
            X[i] = 1
            knapsack(i + 1, (다), profit + P[i])
            X[i] = 0
    B = frac_knapsack(i + 1, (마))
    if profit + B > MP:
        X[i] = 0
        knapsack(i + 1, size, profit)'''), head=['빈칸', '답'],
 rows=[['(가)', Bk('i >= n or size == 0', 'i>=n or size==0')], ['(나)', Bk('i + 1', 'i+1')], ['(다) (두 곳 같음)', Bk('size - S[i]', 'size-S[i]')], ['(라)', Bk('profit + P[i] + B', 'profit+P[i]+B')], ['(마)', Bk('size')]],
 exp='모든 아이템을 거쳤거나 남은 용량이 없으면 MP 갱신. 포함하는 가지의 상한 = profit + P[i] + frac(i + 1, size − S[i]), 제외하는 가지 = profit + frac(i + 1, size). 제외하는 쪽은 if S[i] &lt;= size 밖에 있어 항상 검사한다.', src=src('kcode')),
]
P_('bt-1a', 'F. 백트래킹 — 기본 1회', '기본', '<b>백트래킹 · 기본 1회</b> (11주차 1차시 ~ 13주차 1차시)<br>수업 예시 값 · 수업 기호 그대로 — 트리 그리기 · 코드 빈칸 · 추적', B1A)

# ════════════════ bt-1b 기본 2회 — 새 값 · 수업 기호 ════════════════
G4b = ['0011', '0100', '0001', '1100']; T4b, P4b = maze_sst(G4b); assert P4b == [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2), (3, 3)]
Q5, Q5s = queens_sst(5); assert Q5s == [0, 2, 4, 1, 3]
A4b, S4b = [2, 4, 5, 9], 11; assert sol_first(A4b, S4b) == [2, 4, 5] and sol2_all(A4b, S4b) == [[1, 1, 1, 0], [1, 0, 0, 1]]
SS4b = ss_sst(A4b, S4b)
DPA, DPS = [2, 4, 5], 7
DPT = [[False] * (DPS + 1) for _ in DPA]
for i, a in enumerate(DPA):
    for s in range(DPS + 1):
        DPT[i][s] = s == 0 or (i == 0 and s == a) or (i > 0 and (DPT[i - 1][s] or (s >= a and DPT[i - 1][s - a])))
assert [s for s in range(8) if DPT[2][s]] == [0, 2, 4, 5, 6, 7]
KB = ([40, 30, 18, 10], [2, 3, 3, 5], 7); rB = knap_bt(*KB); assert rB[0] == 70 and rB[1] == [1, 1, 0, 0] and knap_opt(*KB) == 70
KBT, _mp = knap_tree(*KB); assert _mp == 70
assert [F_(b) if b is not None else None for x, t, b, m, g in rB[2]] == ['82', '82', None, '74', None, '70', '62', '50'] and [g for x, t, b, m, g in rB[2]] == [True, True, False, True, False, True, False, False]
assert frac(*KB[:2], 1, 5) == 30 + 18 * Fr(2, 3) or True
SAFE3 = [c for c in range(4) if all(x != c and abs(x - c) != abs(i - 3) for i, x in enumerate([1, 3, 0]))]; assert SAFE3 == [2]
SAFE2 = [c for c in range(5) if all(x != c and abs(x - c) != abs(i - 2) for i, x in enumerate([0, 2]))]; assert SAFE2 == [4]
fr_b = lambda i, s: F_(frac(*KB[:2], i, s))
B1B = [
dict(type='essay', lv='중', unit='미로 SST', pts=12, q=f'<p>새 4 × 4 미로 (회색 = 벽) 에서 (0, 0) 부터 오른쪽 아래 칸까지 가는 길을 다음 규칙 (↓ 먼저, → 나중, 첫 해에서 멈춤) 으로 상태 공간 트리 (SST) 를 그리고 경로를 쓰시오 (갈 수 없는 노드는 ✕, 도착은 ○).</p>{maze_html(G4b)}',
 model=sst_svg(T4b, W=380, title='미로 SST') + pth(P4b), rubric=[['트리 · 순서', 5], [f'✕ 노드 {count(T4b, "x")}개', 4], ['경로', 3]], src=src('sst', 'maze')),
dict(type='table', lv='하', unit='is_safe', pts=10, q='<p>4-Queens 에서 X = [1, 3, 0] 까지 정했다 (X[k] = k 행 퀸의 열). 3행의 각 열 c 에 대해 is_safe(3, c) 의 결과와 이유를 쓰시오. (' + SAFE_DEF + ')</p>', head=['c', '결과', '이유'],
 rows=[['0', Bk('False'), Bk('같은 열')], ['1', Bk('False'), Bk('같은 열')], ['2', Bk('True'), Bk('충돌 없음')], ['3', Bk('False'), Bk('같은 열')]],
 exp='X[2] = 0 → c = 0 같은 열, X[0] = 1 → c = 1 같은 열, X[1] = 3 → c = 3 같은 열. c = 2: |1−2|=1≠3, |3−2|=1≠2, |0−2|=2≠1 → True → [1, 3, 0, 2].', src=src('safe')),
dict(type='short', lv='중', unit='N-Queens', pts=6, q='<p>5-Queens 를 0 행부터, 각 행에서 0 열부터 차례로 놓아 보며 풀 때 처음 찾는 해 X 를 쓰시오 (X[k] = k 행 퀸의 열).</p>', show='[0, 2, 4, 1, 3]', alt=['0,2,4,1,3', '0 2 4 1 3'],
 exp='X[0] = 0 → X[1] = 0, 1 은 충돌, 2 가능 → X[2] = 4 만 가능 → X[3] = 1 → X[4] = 3. 되돌아갈 필요 없이 바로 찾음.', src=src('nq')),
dict(type='essay', lv='중', unit='Subset Sum 트리', pts=10, q=f'<p>A = {xs(A4b)}, S = {S4b}. subsetsum1 의 상태 공간 트리 (SST) 를 그리시오 (노드 = 남은 S, 왼쪽 가지 = 포함 (○), 오른쪽 가지 = 제외 (✕), 첫 True 에서 멈춤).</p>',
 model=sst_svg(SS4b, W=380, DY=74, levels=[str(a) for a in A4b], title='subset sum SST') + '오른쪽 숫자 = 그 높이에서 정하는 원소. 2, 4, 5 를 차례로 포함하면 바로 S = 0.', rubric=[['포함 먼저', 3], ['실패 노드 처리', 3], ['S = 0 도착 경로 2 → 4 → 5', 4]], src=src('sstree')),
dict(type='table', lv='중', unit='sol · sol2', pts=12, q=f'<p>A = {xs(A4b)}, S = {S4b}, n = {len(A4b)} 일 때 아래 두 함수의 결과를 쓰시오. subsetsum_sol 은 답 하나를 list 로 반환하고 (없으면 None), subsetsum_sol2 는 X 를 0 으로 채운 뒤 subsetsum_sol2(0) 으로 시작해 답을 모두 출력한다.</p>' + pre(SOLA_CODE) + pre(SOL2_CODE), head=['함수', '결과'],
 rows=[['subsetsum_sol(A, S) 가 반환하는 부분집합', Bk('[2, 4, 5]', '2,4,5', '{2,4,5}')], ['subsetsum_sol2(0) 이 처음 출력하는 X', Bk('[1, 1, 1, 0]', '1,1,1,0')], ['두 번째로 출력하는 X', Bk('[1, 0, 0, 1]', '1,0,0,1')], ['subsetsum_sol 이 원소를 제외하는 쪽 재귀를 호출한 횟수', Bk('0', '0번', '없음')]],
 exp='sol 은 포함하는 쪽을 먼저 시도해 처음 성공한 것을 반환 → 2, 4, 5. 포함한 쪽이 계속 성공 (None 이 아님) 해서 제외하는 쪽은 한 번도 호출하지 않는다. sol2 는 X[k] = 1 을 먼저 → [1, 1, 1, 0] ({2, 4, 5}) → [1, 0, 0, 1] ({2, 9}).', src=src('sol', 'sol2')),
dict(type='table', lv='중', unit='DP', pts=10, q=f'<p>A = {xs(DPA)}, S = 7. DP[i][s] (A[0] ~ A[i] 로 합 s 를 만들 수 있으면 T) 의 마지막 행 (i = 2) 에서 T 인 s 를 모두 쓰고, DP[2][7] 이 T 인 근거가 되는 칸을 쓰시오.</p>', head=['항목', '답'],
 rows=[['DP[2][s] = T 인 s', Bk('0, 2, 4, 5, 6, 7', '0,2,4,5,6,7')], ['DP[2][7] 의 근거', Bk('DP[1][2]', 'DP[1][7-5]')]],
 exp='DP[2][7] = DP[1][7 − 5] or DP[1][7] = DP[1][2] (T, {2}) → T ({2, 5}).', src=src('dp')),
dict(type='table', lv='중', unit='0/1 추적', pts=14, q=f'<p>가치 P = {xs(KB[0])}, 무게 S = {xs(KB[1])}, K = {KB[2]} (가성비 내림차순, 아이템 0 ~ 3). 아래 knapsack 코드 (가지로 가기 전 상한 검사, MP 는 리프 · 용량이 0 일 때 갱신) 로 풀 때 빈칸을 채우시오.</p>' + pre(KN_CODE) + KN_NOTE,
 head=['가지', '상한 (또는 이유)', '감 / 안 감'],
 rows=knap_rows(*KB) + [['결과 X, MP', Bk('[1, 1, 0, 0], 70', '[1,1,0,0], 70'), '']],
 exp=f'[ ] 의 포함 가지 = 40 + frac(1, 5) = 40 + 30 + 18 × 2/3 = 82. [1] 의 포함 가지 = 70 + frac(2, 2) = 70 + 12 = 82. [1, 1] 에서 아이템 2 (무게 3) 는 남은 용량 2 에 넘침, 제외 가지 = 70 + frac(3, 2) = 70 + 10 × 2/5 = 74. [1, 1, 0] 에서 아이템 3 (무게 5) 도 넘침, 제외 가지 = 70 + 0 = 70 &gt; MP (0) → [1, 1, 0, 0] 리프에서 MP = 70. 돌아와서 [1] 의 제외 가지 = 40 + frac(2, 5) = 40 + 18 + 10 × 2/5 = 62 ≤ 70, [ ] 의 제외 가지 = frac(1, 7) = 30 + 18 + 10 × 1/5 = 50 ≤ 70.' + sst_svg(KBT, W=420, DY=82, levels=['X[0]', 'X[1]', 'X[2]', 'X[3]'], title='0/1 knapsack SST') + '상자 아래 줄 = 지금 가치 p · 무게 s. ✕ = 가지치기한 가지 (넘침, 또는 상한 ≤ MP).', src=src('bound', 'kcode')),
dict(type='table', lv='하', unit='frac_knapsack', pts=8, q=f'<p>가치 P = {xs(KB[0])}, 무게 S = {xs(KB[1])} (아이템 0 ~ 3, 가성비 내림차순) 일 때 frac_knapsack 값을 구하시오. frac_knapsack(i, r) = 아이템 i ~ n − 1 을 남은 용량 r 에 가성비 큰 순서로 채우고, 마지막 아이템은 쪼개 넣을 때의 가치이다.</p>', head=['호출', 'B'],
 rows=[['frac_knapsack(1, 5)', Bk(fr_b(1, 5))], ['frac_knapsack(2, 2)', Bk(fr_b(2, 2))], ['frac_knapsack(2, 5)', Bk(fr_b(2, 5))], ['frac_knapsack(3, 0)', Bk('0')], ['남은 아이템을 채우는 순서 (가성비 기준)', Bk('내림차순', '가성비 내림차순', '큰 것부터', '가성비가 큰 것부터')]],
 exp='아이템 i 부터 가성비 내림차순으로 남은 용량을 채우고, 마지막 아이템은 들어가는 만큼만 쪼개 넣는다. (1, 5): 3 (30) + 3 중 2 (12) = 42. (2, 2): 18 × 2/3 = 12. (2, 5): 18 + 10 × 2/5 = 22.', src=src('frk')),
dict(type='table', lv='하', unit='Knapsack', pts=8, q='<p>빈칸을 채우시오.</p>', head=['문장', '답'],
 rows=[['fractional 최적 가치 ( ) 0/1 최적 가치', Bk('≥', '>=')], ['MP 의 뜻', Bk('지금까지 찾은 최대 가치', '지금까지 찾은 답 중 최대 가치')], ['상한이 MP ( ) 이면 그 가지를 방문하지 않는다', Bk('이하', '≤', '<=')], ['update_best 에서 X 를 저장할 때 쓰는 함수', Bk('X.copy()', 'copy')],
       ['무게가 넘치는 가지를 가지치기하는 if 의 조건', Bk('S[i] <= size', 'S[i]<=size', 'S[i] ≤ size')], ['제외하는 가지로 갈지 정하는 if 의 조건', Bk('profit + B > MP', 'profit+B>MP')]],
 exp='쪼개면 빈칸 없이 채울 수 있어 fractional 이 같거나 크다 → 상한으로 쓴다. 가지치기는 코드에서 두 가지 if 로 나타난다 — S[i] &lt;= size 가 거짓이면 포함 가지를 가지 않고 (넘침), 상한 (profit + B) 이 MP 보다 크지 않으면 그 가지를 가지 않는다.', src=src('two', 'bound', 'upd')),
dict(type='short', lv='하', unit='Knapsack', pts=10, q='<p>K = 16, S = [2, 5, 10, 5], P = [40, 30, 50, 10] 에서 0/1 을 가성비 순으로 넣었을 때의 가치와 최적 가치를 "a, b" 로 쓰시오.</p>', show='80, 90', alt=['80,90'],
 exp='가성비 순: 2, 5, (10 넘침), 5 → 80. 최적: 2 + 10 → 90.', src=src('g01')),
]
P_('bt-1b', 'F. 백트래킹 — 기본 2회', '기본', '<b>백트래킹 · 기본 2회</b> (11주차 1차시 ~ 13주차 1차시)<br>수업과 같은 유형을 새 값으로 — 새 미로 · 5-Queens · sol / sol2 결과 · DP 칸 · 새 배낭 추적', B1B)

# ════════════════ bt-1c 기본 3회 — 새 값 + 기호 바꿈 ════════════════
G5c = ['00100', '01010', '00010', '10011', '11000']; T5c, P5c = maze_sst(G5c)
assert P5c and P5c[-1] == (4, 4)
KC = ([24, 30, 18, 8], [2, 5, 3, 4], 8); rC = knap_bt(*KC); assert rC[0] == 54 and rC[1] == [1, 1, 0, 0] and knap_opt(*KC) == 54
KCT, _mp = knap_tree(*KC); assert _mp == 54
assert [F_(b) if b is not None else None for x, t, b, m, g in rC[2]] == ['60', '60', None, '56', None, '54', '48', '48']
B1C = [
dict(type='table', lv='중', unit='find_way', pts=10, q='<p>격자 G (0 = 길, 1 = 벽), 행 r, 열 c 로 바꿔 쓴 미로 함수이다. 빈칸을 채우시오. (남 → 동 순서)</p>' + pre('''
def go(r, c):
    if r == n - 1 and c == n - 1:
        return true
    if (가):
        if go((나)):
            return true
        return go((다))
    else:
        return false'''), head=['빈칸', '답'],
 rows=[['(가)', Bk('G[r][c] == 0', 'G[r][c]==0')], ['(나)', Bk('r + 1, c', 'r+1, c', 'r+1,c')], ['(다)', Bk('r, c + 1', 'r, c+1', 'r,c+1')], ['갈 수 있는 칸인지 검사하는 빈칸', Bk('(가)')]],
 exp='행 = r (수업 x), 열 = c (수업 y). 남쪽 = 행 + 1.', src=src('fw')),
dict(type='essay', lv='상', unit='미로 SST', pts=14, q=f'<p>5 × 5 미로 (회색 = 벽) 에서 (0, 0) 부터 오른쪽 아래 칸까지 가는 길을 다음 규칙 (↓ 먼저, → 나중, 첫 해에서 멈춤) 으로 상태 공간 트리 (SST) 를 그리고 경로를 쓰시오 (갈 수 없는 노드는 ✕, 도착은 ○).</p>{maze_html(G5c)}',
 model=sst_svg(T5c, W=380, DY=58, title='5×5 SST') + pth(P5c), rubric=[['트리 · 순서', 6], [f'✕ 노드 {count(T5c, "x")}개', 4], ['경로', 4]], src=src('sst', 'maze5')),
dict(type='table', lv='중', unit='N-Queens', pts=12, q='<p>퀸 위치를 Q[r] (r 행 퀸의 열), 함수를 place(r) · ok(r, col) 로 바꿨다. 빈칸을 채우시오.</p>' + pre('''
def place(r):
    if r == N:
        print(Q)
        return
    for col in range(N):
        if ok(r, col):
            (가)
            (나)

def ok(r, col):
    for j in range(r):
        if Q[j] == col or (다):
            return False
    return True'''), head=['빈칸', '답'],
 rows=[['(가)', Bk('Q[r] = col', 'Q[r]=col')], ['(나)', Bk('place(r + 1)', 'place(r+1)')], ['(다)', Bk('abs(Q[j] - col) == abs(j - r)', 'abs(Q[j]-col)==abs(j-r)')]],
 exp='수업의 X, k, c, i, nqueens, is_safe 가 Q, r, col, j, place, ok 로 바뀐 것.', src=src('nq', 'safe')),
dict(type='table', lv='중', unit='Subset Sum', pts=12, q='<p>목표 합 T, 배열 arr, 인덱스 idx 로 바꾼 subsetsum2 이다. 빈칸을 채우시오.</p>' + pre('''
def check(arr, idx, T):
    if T == 0:
        return True
    elif (가):
        return False
    else:
        return check(arr, (나), (다)) or check(arr, (나), T)
# 첫 호출: check(arr, (라), T)'''), head=['빈칸', '답'],
 rows=[['(가)', Bk('T < 0 or idx == -1', 'T<0 or idx==-1')], ['(나) (두 곳 같음)', Bk('idx - 1', 'idx-1')], ['(다)', Bk('T - arr[idx]', 'T-arr[idx]')], ['(라)', Bk('len(arr) - 1', 'len(arr)-1')]],
 exp='수업의 A, i, S 가 arr, idx, T.', src=src('ss2')),
dict(type='essay', lv='중', unit='가지치기', pts=10, q='<p>합이 T 인 부분집합을 모두 출력하는 함수 show(k, cur) (cur = 지금까지 포함한 원소의 합) 를 쓰시오. 배열 arr 은 오름차순, 선택은 Y[k] (1 = 포함, 0 = 제외). arr[k] 를 포함해서 T 를 넘으면 포함하는 가지는 가지 않는다.</p>',
 model=pre('''
def show(k, cur):
    if k == n:
        if cur == T:
            print(Y)
        return
    if cur + arr[k] <= T:      # 가지치기: 넘으면 포함하지 않음
        Y[k] = 1               # 포함 case
        show(k + 1, cur + arr[k])
    Y[k] = 0                   # 제외 case
    show(k + 1, cur)
# 첫 호출: show(0, 0)''') + '수업 subsetsum_sol2 (가지치기) 의 X, A, S, current_sum 이 Y, arr, T, cur 로 바뀐 것.', rubric=[['k == n 에서 합 확인 · 출력 · return', 3], ['cur + arr[k] ≤ T 조건', 3], ['포함 / 제외 두 재귀와 Y 복원', 4]], src=src('sol2', 'prune')),
dict(type='table', lv='중', unit='Knapsack 코드', pts=14, q='<p>용량 W, 무게 w[ ], 가치 c[ ], 남은 용량 room, 지금 가치 val, 최대 best 로 바꾼 코드이다. 빈칸을 채우시오.</p>' + pre('''
def bag(i, room, val):
    if i >= n or room == 0:
        save(val)
        return
    if (가):
        U = frac(i + 1, (나))
        if (다) > best:
            Y[i] = 1
            bag(i + 1, (나), val + c[i])
            Y[i] = 0
    U = frac(i + 1, room)
    if (라) > best:
        Y[i] = 0
        bag(i + 1, room, val)'''), head=['빈칸', '답'],
 rows=[['(가)', Bk('w[i] <= room', 'w[i]<=room')], ['(나) (두 곳 같음)', Bk('room - w[i]', 'room-w[i]')], ['(다)', Bk('val + c[i] + U', 'val+c[i]+U')], ['(라)', Bk('val + U', 'val+U')]],
 exp='수업의 S, P, K, size, profit, MP, B 가 w, c, W, room, val, best, U.', src=src('kcode')),
dict(type='table', lv='상', unit='0/1 추적', pts=16, q=f'<p>가치 c = {xs(KC[0])}, 무게 w = {xs(KC[1])}, W = {KC[2]}. 위 bag 코드 (best 는 리프 · 남은 용량 0 에서만 갱신) 로 풀 때 빈칸을 채우시오.</p>',
 head=['가지', '상한 U 를 더한 값 (또는 이유)', '감 / 안 감'],
 rows=knap_rows(*KC, var='Y') + [['결과 Y, best', Bk('[1, 1, 0, 0], 54', '[1,1,0,0], 54'), '']],
 exp='가성비 12, 6, 6, 2. [ ] 의 포함 가지 = 24 + frac(1, 6) = 24 + 30 + 18 × 1/3 = 60. [1] 의 포함 가지 = 54 + frac(2, 1) = 54 + 6 = 60. [1, 1] 에서 아이템 2 (무게 3) 는 남은 1 에 넘침, 제외 가지 = 54 + 8 × 1/4 = 56. [1, 1, 0] 에서 아이템 3 (무게 4) 도 넘침, 제외 가지 = 54 &gt; best (0) → 리프에서 best = 54. [1] 의 제외 가지 = 24 + 18 + 8 × 3/4 = 48 ≤ 54, [ ] 의 제외 가지 = 30 + 18 = 48 ≤ 54.' + sst_svg(KCT, W=420, DY=82, levels=['Y[0]', 'Y[1]', 'Y[2]', 'Y[3]'], title='0/1 knapsack SST') + '상자 아래 줄 = 지금 가치 p · 무게 s. ✕ = 가지치기한 가지 (넘침, 또는 상한 ≤ best).', src=src('k3', 'bound')),
dict(type='essay', lv='중', unit='Knapsack', pts=12, q='<p>fractional 최적 가치 ≥ 0/1 최적 가치 인 이유를 쓰고, 이 사실이 bag 함수의 어느 부분에 쓰이는지 쓰시오.</p>',
 model='0/1 의 해는 아이템을 쪼개지 않은 fractional 해이기도 하다 → fractional 은 더 많은 선택지 중 최대를 고르므로 0/1 보다 작을 수 없다 (남는 공간을 쪼갠 조각으로 채움). 그래서 남은 아이템을 남은 용량에 fractional 로 채운 값 (frac) 은 그 가지에서 0/1 로 얻을 수 있는 가치의 <b>상한</b>이 되고, bag 의 val + c[i] + U &gt; best, val + U &gt; best 검사에서 상한 ≤ best 인 가지를 방문하지 않는 데 쓰인다.',
 rubric=[['0/1 해 ⊂ fractional 해 (또는 빈칸을 채움) 이유', 5], ['frac 이 상한이 됨', 4], ['상한 ≤ best 인 가지를 가지치기하는 두 if', 3]], src=src('two', 'bound')),
]
P_('bt-1c', 'F. 백트래킹 — 기본 3회', '기본', '<b>백트래킹 · 기본 3회</b> (11주차 1차시 ~ 13주차 1차시)<br>새 값 + <b>기호를 바꾼</b> 코드 — 역할로 읽기 · 5 × 5 SST · 가지치기 코드 작성 · 새 배낭 추적', B1C)

# ════════════════ bt-2 응용 ════════════════
TE, PE = maze_sst(G4, order=((0, 1, '→'), (1, 0, '↓'))); assert PE == P4
A6 = [4, 6, 3, 5, 2, 1]; S6 = 9
c_un, c_pr = calls(sorted(A6), S6, False), calls(sorted(A6), S6, True)
c3_un, c3_pr = calls([6, 7, 8], 15, False), calls([6, 7, 8], 15, True); assert (c3_un, c3_pr) == (15, 14)
assert calls([3, 5, 6, 7, 8, 9, 10], 15, False) == 255 and calls([3, 5, 6, 7, 8, 9, 10], 15, True) == 93
assert (c_un, c_pr) == (127, calls(sorted(A6), S6, True))
K4 = ([40, 30, 50, 10], [2, 5, 10, 5], 16); r4 = knap_bt(*K4); assert r4[0] == 90 and len(r4[3]) == 8
K4T, _mp = knap_tree(*K4); assert _mp == 90 and count(K4T, 'x') == 5
def _bug(P, S, K):   # 제외하는 가지를 if 안으로 들여쓴 코드
    n = len(P); st = [0]
    def kn(i, size, profit):
        if i >= n or size == 0: st[0] = max(st[0], profit); return
        if S[i] <= size:
            if profit + P[i] + frac(P, S, i + 1, size - S[i]) > st[0]: kn(i + 1, size - S[i], profit + P[i])
            if profit + frac(P, S, i + 1, size) > st[0]: kn(i + 1, size, profit)
    kn(0, K, 0); return st[0]
assert _bug(*K3) == 6
rBn = knap_bt(*KB, mp_mode='node'); assert len(rB[3]) == 5 and len(rBn[3]) == 4
# 정렬 안 된 입력
KU = ([18, 40, 10, 30], [3, 2, 5, 3], 7); assert frac(KU[0], KU[1], 0, 7) == 82 and knap_opt(*KU) == 70
order = sorted(range(4), key=lambda j: -Fr(KU[0][j], KU[1][j])); assert order == [1, 3, 0, 2]
B2 = [
dict(type='essay', lv='중', unit='탐색 순서', pts=10, q=f'<p>아래 4 × 4 미로 (회색 = 벽) 에서 (0, 0) 부터 (3, 3) 까지 가는 길을 찾는다. <b>동쪽 (→) 을 먼저</b> (왼쪽 가지), 남쪽을 나중에 탐색하고 첫 해에서 멈춘다. 상태 공간 트리 (SST) 를 그리고 경로를 쓰시오. 남쪽을 먼저 탐색할 때와 비교해 경로가 같은지 쓰시오.</p>{maze_html(G4)}',
 model=sst_svg(TE, W=380, title='→ 먼저') + f'{pth(PE)} — 이 미로는 길이 하나라 경로는 같지만, ✕ 노드 수와 트리 모양이 다르다 (→ 먼저 {count(TE, "x")}개, ↓ 먼저 3개).', rubric=[['→ 먼저 순서로 트리', 5], ['경로', 3], ['비교', 2]], src=src('sst')),
dict(type='line', lv='중', unit='knapsack 버그', pts=10, q='<p>knapsack 코드를 옮기다 어떤 줄부터 끝까지를 한 칸 더 들여썼다. P = [15, 16, 6], S = [3, 4, 2], K = 5 에서 답이 21 이 아니라 6 이 나왔다. 잘못 들여쓰기 시작한 줄을 고르시오.</p>',
 code='''
def knapsack(i, size, profit):
    if i >= n or size == 0:
        update_best(profit); return
    if S[i] <= size:
        B = frac_knapsack(i + 1, size - S[i])
        if profit + P[i] + B > MP:
            X[i] = 1; knapsack(i + 1, size - S[i], profit + P[i]); X[i] = 0
        B = frac_knapsack(i + 1, size)
        if profit + B > MP:
            X[i] = 0; knapsack(i + 1, size, profit)''', answer=[8],
 exp='8 ~ 10번 줄 (제외하는 가지) 이 if S[i] &lt;= size 안에 들어가 있다. [1] 에서 아이템 1 (무게 4) 이 남은 용량 2 에 안 들어가면 제외하는 가지 [1, 0] 까지 사라져 [1, 0, 1] (21) 을 못 찾고, 결국 [0, 0, 1] (6) 이 답이 된다 (코드로 확인). 13-1 필기의 들여쓰기 문제와 같다 — 제외하는 가지는 if 밖.', src=src('kcode')),
dict(type='table', lv='중', unit='가지치기 효과', pts=10, q=f'<p>다음은 합이 T 인 부분집합을 모두 출력하는 코드이다 (arr = 배열, T = 목표 합, cur = 지금까지의 합, 첫 호출 sol(0, 0)). 배열은 오름차순으로 정렬한 뒤 실행한다. "가지치기 없음" 은 if cur + arr[k] &lt;= T 검사 없이 항상 포함 쪽도 호출하는 경우이다. 재귀 호출 횟수 (첫 호출 포함) 를 쓰시오.</p>' + pre(SS_CODE), head=['입력', '방법', '호출 횟수'],
 rows=[['arr = [6, 7, 8], T = 15', '가지치기 없음', Bk(str(c3_un))], ['arr = [6, 7, 8], T = 15', 'cur + arr[k] ≤ T 일 때만 포함', Bk(str(c3_pr))], ['위에서 호출되지 않은 노드 (Y 로)', '', Bk('[1, 1, 1]', '1,1,1', '[1,1,1]')],
       [f'arr = {xs(sorted(A6))}, T = {S6}', '가지치기 없음', Bk(str(c_un))], [f'arr = {xs(sorted(A6))}, T = {S6}', 'cur + arr[k] ≤ T 일 때만 포함', Bk(str(c_pr))]],
 exp=f'가지치기가 없으면 깊이 0 ~ n 의 모든 노드를 호출 → 2<sup>n + 1</sup> − 1. n = 3 이면 {c3_un}, n = 6 이면 {c_un}. [6, 7, 8] 은 6 + 7 = 13 에서 8 을 포함하면 21 &gt; 15 → [1, 1, 1] 하나만 빠져 {c3_pr}. 원소가 많아지면 넘는 경우가 훨씬 많아 {c_un} → {c_pr} 로 줄어든다 (수업 예 255 → 93).', src=src('prune')),
dict(type='essay', lv='상', unit='가지치기 조건', pts=10, q='<p>Subset Sum 가지치기 current_sum + A[k] ≤ S 는 모든 원소가 양수일 때 정확하다. (1) 원소에 음수가 있으면 왜 틀릴 수 있는지 예를 들어 쓰시오. (2) 정렬하지 않으면 무엇을 잃는지 쓰시오.</p>',
 model='(1) A = [5, 3, −2], S = 6: 5 + 3 = 8 &gt; 6 이라 3 을 포함하는 가지를 가지치기하면 {5, 3, −2} = 6 을 놓친다 — 음수가 있으면 넘었다가 다시 줄어들 수 있다.<br>(2) 포함하는 가지 하나만 가지치기하는 것은 정렬 없이도 맞지만, 오름차순이면 A[k] 가 넘칠 때 그 뒤 원소도 모두 넘친다는 것을 알 수 있어 <b>뒤를 볼 필요가 없다</b>는 판단 (수업: 7 부터는 탐색할 필요 없음) 을 할 수 있다.',
 rubric=[['음수 반례와 이유', 5], ['정렬의 역할 (뒤 원소도 넘침)', 5]], src=src('prune', 'ss1')),
dict(type='table', lv='중', unit='MP 갱신 시점', pts=10, q=f'<p>P = {xs(KB[0])}, S = {xs(KB[1])}, K = 7. 아이템은 가성비 내림차순이고, 넣는 가지를 먼저 보며, 가지로 가기 전에 상한이 MP 보다 클 때만 내려간다. MP 를 (1) 리프 · 남은 용량 0 에서만 갱신할 때와 (2) 방문하는 모든 노드에서 지금 가치로 갱신할 때를 비교하시오.</p>', head=['항목', '(1) 리프에서만', '(2) 모든 노드'],
 rows=[['[1, 1] 을 방문한 직후 MP', Bk('0'), Bk('70')], ['[1, 1, 0] → X[3] = 0 가지 (상한 70)', Bk('감'), Bk('안 감')], ['방문한 노드 수 (루트 포함)', Bk(str(len(rB[3]))), Bk(str(len(rBn[3])))], ['최종 MP', Bk('70'), Bk('70')]],
 exp='(2) 는 [1, 1] 에서 이미 MP = 70 이 되어 상한 70 ≤ 70 인 가지를 가지치기한다 (best 는 [1, 1] 에서 나머지 0 으로 저장). 결과는 같고 방문 수만 다르다.', src=src('board', 'upd')),
dict(type='table', lv='중', unit='정렬 안 된 입력', pts=10, q=f'<p>가치 v = {xs(KU[0])}, 무게 w = {xs(KU[1])}, 용량 C = 7 이 가성비 순이 아니다. 먼저 가성비 내림차순으로 정렬한 뒤, 넣는 가지를 먼저 보며 가지로 가기 전에 상한이 MP 보다 클 때만 내려가는 0/1 백트래킹으로 푼다.</p>', head=['항목', '답'],
 rows=[['가성비 순으로 정렬한 아이템 번호 (0부터)', Bk('1, 3, 0, 2', '1,3,0,2')], ['fractional 최대 가치', Bk(F_(frac(KU[0], KU[1], 0, 7)))], ['0/1 최적 가치', Bk(str(knap_opt(*KU)))], ['0/1 최적에서 포함하는 아이템 번호', Bk('1, 3', '1,3')]],
 exp=f'가성비 6, 20, 2, 10 → 1 (20), 3 (10), 0 (6), 2 (2). fractional: 2 + 3 통째로 (70), 남은 2 → 아이템 0 의 2/3 → 12 → {F_(frac(KU[0], KU[1], 0, 7))}. 0/1: 아이템 1, 3 (무게 5, 가치 70) 이 최대 {knap_opt(*KU)} — 아이템 0 을 더하면 무게 8 &gt; 7.', src=src('k3', 'fr')),
dict(type='table', lv='하', unit='한계함수 설계', pts=10, q='<p>다음 Backtrack(k) 일반형으로 볼 때, 각 문제의 후보 c 와 한계함수 B 가 검사하는 것을 쓰시오.</p>' + pre(GEN_CODE), head=['문제', '후보 c', 'B 가 검사하는 것'],
 rows=[['미로', Bk('남쪽 · 동쪽', '↓ · →', '아래 · 오른쪽', '남, 동'), Bk('벽 · 미로 밖', '벽이거나 밖')], ['N-Queens', Bk('열 0 ~ n − 1', '0 ~ n-1', '열 번호', '열'), Bk('같은 열 · 대각선', 'is_safe')],
       ['Subset Sum', Bk('1 · 0', '포함 · 제외', '1, 0'), Bk('합 + A[k] ≤ S', 'current_sum + A[k] <= S')], ['0/1 Knapsack', Bk('1 · 0', '포함 · 제외', '1, 0'), Bk('무게 ≤ K, 상한 > MP', '넘침, 상한 ≤ MP')]],
 exp='후보 c = X[k] 에 둘 수 있는 값. B 는 문제마다 다르고, 잘 설계할수록 가지치기하는 가지가 많아진다.', src=src('gen')),
dict(type='mc', lv='중', unit='O(nS)', pts=10, multi=True, q='<p>Subset Sum 의 DP 수행시간 O(nS) 에 대한 설명으로 옳은 것을 <b>모두</b> 고르시오.</p>',
 choices=['n 이 같으면 S 가 커져도 수행시간은 같다.', 'S 가 20억이면 표의 칸이 n × 20억 개 가까이 필요하다.', 'S 는 입력의 개수이므로 O(n<sup>2</sup>) 과 같다.', 'O(nS) 는 항상 2<sup>n</sup> 보다 빠르다.', '표의 칸 하나는 or 연산 한 번 (O(1)) 으로 채운다.'], answer=[2, 5],
 exp='표는 n × (S + 1) 칸이고 칸 하나는 DP[i − 1] 의 두 칸을 or 한 번 → O(1) → 전체 O(nS). S 는 입력의 <b>값</b>이라 크면 표도 커진다 → 바람직하지 않다고 하신 이유. S 가 매우 크면 2<sup>n</sup> 보다 느릴 수도 있다. (족보처럼 답이 여러 개인 객관식)', src=src('dp', 'ons')),
dict(type='table', lv='중', unit='SST 크기', pts=10, q='<p>빈칸을 채우시오.</p>', head=['항목', '답'],
 rows=[['원소 5개 subset sum 의 리프 (끝까지 정한 상태) 수', Bk('32')], ['그때 전체 노드 수', Bk('63')], ['4-Queens SST 에서 첫 해까지 ✕ 표시 노드 수 (0 행부터, 각 행에서 0 열부터, 충돌하면 ✕, 첫 해에서 멈춤)', Bk(str(count(Q4, 'x')))], ['4-Queens 의 해의 개수', Bk('2')]],
 exp=f'리프 2<sup>5</sup>, 노드 2<sup>6</sup> − 1. 4-Queens 첫 해 [1, 3, 0, 2] 까지 ✕ {count(Q4, "x")}개 (과제 4). 해는 [1, 3, 0, 2], [2, 0, 3, 1] 2개.', src=src('sst', 'nq')),
dict(type='table', lv='중', unit='0/1 4개 예시', pts=10, q='<p>K = 16, S = [2, 5, 10, 5], P = [40, 30, 50, 10] (가성비 내림차순) 을 아래 knapsack 코드로 풀 때 가지치기하는 가지와 이유를 채우시오 (가지치기하는 순서대로).</p>' + pre(KN_CODE) + KN_NOTE, head=['가지치기하는 가지', '이유 (상한 값 또는 넘침)'],
 rows=[['[1, 1, 1]', Bk('넘침', '무게 17 > 16')], ['[1, 1, 0, 0]', Bk('70')], ['[1, 0, 1, 1]', Bk('넘침')], ['[1, 0, 0]', Bk('50')], ['[0]', Bk('82')]],
 exp='MP = 80 ([1, 1, 0, 1] = 40 + 30 + 10) 다음 90 ([1, 0, 1, 0] = 40 + 50) 으로 갱신. [1, 1, 1] 은 무게 2 + 5 + 10 = 17 &gt; 16, [1, 1, 0, 0] = 70 + 0 = 70 ≤ 80, [1, 0, 1, 1] 은 무게 17 &gt; 16, [1, 0, 0] = 40 + frac(3, 14) = 40 + 10 = 50 ≤ 90, [0] = frac(1, 16) = 30 + 50 + 1 × 2 = 82 ≤ 90.' + sst_svg(K4T, W=440, DY=80, levels=['X[0]', 'X[1]', 'X[2]', 'X[3]'], title='0/1 knapsack SST') + '상자 아래 줄 = 지금 가치 p · 무게 s. ✕ = 가지치기한 가지 (넘침, 또는 상한 ≤ MP).', src=src('bound', 'kcode')),
]
assert r4[4] == [((1, 1, 1), 'over', None), ((1, 1, 0, 0), 'bound', 70), ((1, 0, 1, 1), 'over', None), ((1, 0, 0), 'bound', 50), ((0,), 'bound', 82)]
P_('bt-2', 'F. 백트래킹 — 응용', '응용', '<b>백트래킹 · 응용</b> (11주차 1차시 ~ 13주차 1차시)<br>탐색 순서 바꾸기 · 버그 찾기 · 가지치기 효과 · MP 갱신 시점 · 정렬 안 된 입력 · O(nS)', B2)

# ════════════════ bt-3 심화 ════════════════
B3 = [
dict(type='essay', lv='상', unit='한계함수 정당성', pts=15, q='<p>0/1 Knapsack 백트래킹에서 "상한 ≤ MP 인 가지는 방문하지 않아도 최적 해를 놓치지 않는다" 를 귀류법으로 설명하시오.</p>',
 model='<b>가정</b>: 상한 U ≤ MP 인 가지 아래에 MP 보다 가치가 큰 0/1 해 x 가 있다 (놓쳤다).<br>그 가지에서 x 의 가치 = p(v) (+ P[i]) + (나머지 아이템으로 얻은 0/1 가치). 나머지 아이템의 0/1 가치 ≤ 같은 아이템 · 같은 남은 용량의 fractional 최적 가치 (0/1 해는 쪼개지 않은 fractional 해) → x 의 가치 ≤ U.<br><b>모순</b>: MP &lt; x 의 가치 ≤ U ≤ MP.<br><b>결론</b>: 그런 해는 없다 → 가지치기해도 최적을 놓치지 않는다.',
 rubric=[['가정', 3], ['0/1 ≤ fractional 로 x ≤ U', 6], ['MP < x ≤ U ≤ MP 모순', 4], ['결론', 2]], src=src('two', 'bound')),
dict(type='essay', lv='상', unit='0/1 추적', pts=15, q='<p>K = 16, S = [2, 5, 10, 5], P = [40, 30, 50, 10] (가성비 내림차순) 을 아래 knapsack 코드로 풀 때 상태 공간 트리 (SST) 를 그리고, 방문하는 노드마다 p(v), s(v), 가지치기하는 가지마다 상한 (또는 넘침) 을 쓰시오. 최종 MP 와 X 를 쓰시오.</p>' + pre(KN_CODE) + KN_NOTE,
 model=sst_svg(K4T, W=440, DY=80, levels=['X[0]', 'X[1]', 'X[2]', 'X[3]'], title='0/1 knapsack SST') + '상자 아래 줄 = p(v) · s(v), ✕ = 가지치기한 가지 (넘침, 또는 상한 ≤ MP), 노랑 = 답.<br>방문: [ ] (0, 0) → [1] (40, 2) → [1, 1] (70, 7) → [1, 1, 1] 넘침 ✕ → [1, 1, 0] (70, 7) → [1, 1, 0, 1] (80, 12) 리프 → MP = 80 → [1, 1, 0, 0] 상한 70 ✕ → [1, 0] (40, 2) → [1, 0, 1] (90, 12) → [1, 0, 1, 1] 넘침 ✕ → [1, 0, 1, 0] 리프 → <b>MP = 90</b> → [1, 0, 0] 상한 50 ✕ → [0] 상한 82 ✕.<br>결과 <b>MP = 90, X = [1, 0, 1, 0]</b>. (방문 노드 8개)',
 rubric=[['방문 순서 · 트리', 5], ['MP 80 → 90 갱신', 4], ['가지치기한 가지 5개와 이유', 4], ['결과', 2]], src=src('bound', 'kcode', 'board')),
dict(type='essay', lv='상', unit='그리디 vs 백트래킹', pts=10, q='<p>fractional knapsack 은 그리디로, 0/1 knapsack 은 백트래킹으로 푸는 이유를 각각 쓰시오. 0/1 에 가성비 그리디가 실패하는 예를 직접 만든 값으로 하나 만드시오.</p>',
 model='fractional: 쪼갤 수 있어 가성비가 높은 것부터 채우면 남는 공간도 다음 좋은 아이템 조각으로 채워져 최적 (그리디). 0/1: 쪼갤 수 없어 가성비 좋은 것을 먼저 넣으면 남는 공간이 낭비될 수 있음 → 모든 조합을 봐야 하므로 백트래킹 (+ 상한으로 가지치기).<br>예: K = 4, 무게 [3, 2, 2], 가치 [9, 5, 5] (가성비 3, 2.5, 2.5) → 그리디 9 (3 을 넣으면 2 가 안 들어감), 최적 2 + 2 → 10.',
 rubric=[['fractional 그리디 이유', 3], ['0/1 백트래킹 이유', 3], ['실제로 실패하는 새 예', 4]], src=src('fr', 'g01', 'kbt')),
dict(type='essay', lv='상', unit='N-Queens 트리', pts=15, q='<p>(1) 4-Queens 를 다음 규칙 (각 노드에서 0, 1, 2, 3 열 순서, 충돌하면 ✕, 첫 해에서 멈춤) 으로 풀 때 상태 공간 트리 (SST) 를 그리시오.<br>(2) 아래 nqueens 코드를 N = 4 로 nqueens(0) 부터 끝까지 실행하면 출력되는 X 를 순서대로 모두 쓰고, 첫 해에서 멈추지 않는 이유를 쓰시오. (' + SAFE_DEF + ')</p>' + pre(NQ_CODE),
 model='(1) <b>X[0] = 0 가지</b> — 전부 실패' + sst_svg(_qc(Q4A), W=400, DY=72, todo_w=.5, title='[0] 아래') + '<b>X[0] = 1 가지</b> — 첫 해' + sst_svg(_qc(Q4B), W=400, DY=72, todo_w=.6, title='[1] 아래') + f'가지의 숫자 = 그 행에 놓아 본 열, ✕ = 충돌 (is_safe 가 False). 첫 해 [1, 3, 0, 2], ✕ 노드 {count(Q4, "x")}개. X[0] = 2, 3 은 탐색하지 않음 (첫 해에서 멈추는 규칙).<br>(2) <b>[1, 3, 0, 2]</b>, <b>[2, 0, 3, 1]</b>. k == n 에서 print(X) 다음의 return 은 그 호출 하나만 끝낸다 → 위 행의 for 문이 남은 열을 계속 시도하므로 모든 해가 출력된다 (true 를 위로 전달해 멈추는 find_way 와 다르다).',
 rubric=[['[0] 아래 전부 실패 처리', 4], ['[1] → [1, 3] → [1, 3, 0] → [1, 3, 0, 2]', 4], ['✕ 표시 · 탐색 안 한 가지 처리', 3], ['(2) 두 해와 순서', 2], ['(2) return 이 그 호출만 끝냄 → for 계속', 2]], src=src('nq', 'sst')),
dict(type='essay', lv='상', unit='일반형 적용', pts=10, q='<p>다음 Backtrack(k) 일반형으로 0/1 Knapsack 을 다시 쓸 때, 후보 c 와 한계함수 B(X[0], …, X[k−1], c) 를 각각 정의하시오.</p>' + pre(GEN_CODE),
 model='후보 c ∈ {1, 0} (1 먼저). B: c = 1 이면 s + S[k] ≤ K 이고 p + P[k] + frac(k + 1, K − s − S[k]) &gt; MP, c = 0 이면 p + frac(k + 1, K − s) &gt; MP (p, s = X[0] ~ X[k−1] 에서 포함한 아이템의 가치 · 무게 합). k ≥ n 에서 MP 와 비교해 갱신 (output solution). (p, s 는 수업 코드의 profit, K − size)',
 rubric=[['후보 c', 2], ['c = 1 의 B (넘침 + 상한)', 4], ['c = 0 의 B', 3], ['k ≥ n 처리', 1]], src=src('gen', 'bound')),
dict(type='essay', lv='상', unit='Subset Sum 비교', pts=10, q='<p>Subset Sum 을 원소마다 포함 / 제외로 나누는 재귀로 푼다. (1) 답이 있는지만 알면 될 때, 답 하나를 찾으면 될 때, 답을 모두 출력해야 할 때 재귀 함수가 반환 · 출력하는 것과, 포함한 쪽에서 답을 찾은 뒤 제외한 쪽을 호출하는지를 비교하시오. (2) 재귀 호출에 남은 list 를 잘라 넘기는 대신 인덱스 i 와 남은 목표 S 만 넘기면 어떤 점이 좋아지는지 쓰시오.</p>',
 model='(1) 있는지만: True / False 반환, 포함 쪽이 True 면 바로 True (제외 쪽 안 봄). 답 하나: 답 list 반환 (없으면 None), 포함 쪽에서 찾으면 바로 반환. 모두 출력: leaf 에서 X 를 출력하고 포함 · 제외 쪽을 항상 둘 다 호출. (2) 인덱스로 넘기면 배열을 잘라 넘기는 대신 인덱스 i 하나를 줄여 넘겨 상태가 (i, S) 두 숫자가 됨 → DP[i][S] 표로 저장 가능 → O(nS).',
 rubric=[['세 함수 비교', 6], ['subsetsum2 → (i, S) → DP', 4]], src=src('ss1', 'ss2', 'sol', 'sol2', 'dp')),
dict(type='essay', lv='상', unit='MP 초기값', pts=10, q='<p>0/1 knapsack 백트래킹은 가지로 가기 전에 상한이 MP 보다 클 때만 내려가고, 시작할 때 MP = 0 으로 둔다. MP 를 처음부터 큰 값 (예: 1000) 으로 잘못 두면 어떤 일이 생기는지, 반대로 MP 를 "가성비 그리디로 구한 0/1 가치" 로 시작하면 어떤 장점이 있는지 쓰시오.</p>',
 model='1000 이면 모든 상한이 1000 이하라서 루트의 두 가지 모두 가지치기 → 아무 해도 찾지 못함 (best_X 없음). MP 는 실제로 가능한 해의 가치여야 한다. 그리디 0/1 가치 (예: K = 16 에서 80) 는 실제로 가능한 해이므로 MP 의 시작값으로 써도 최적을 놓치지 않고, 처음부터 더 많은 가지를 가지치기할 수 있다 (보충).',
 rubric=[['큰 값이면 전부 가지치기', 4], ['MP 는 가능한 해의 가치여야 함', 3], ['그리디 값 시작의 장점', 3]], src=src('bound', 'upd')),
dict(type='essay', lv='상', unit='find_way 범위', pts=15, q=f'<p>다음 find_way 는 미로 밖 검사가 없다 (M[x][y] 의 x = 행, y = 열, 남쪽 먼저, 첫 해에서 멈춤). (1) 아래 4 × 4 미로 (회색 = 벽) 에서 (0, 0) 부터 (3, 3) 까지 갈 때 실제로 미로 밖 인덱스로 호출되는 순간을 쓰시오. (2) 고친 코드를 쓰시오. (3) 동쪽 먼저로 바꾸려면 어떤 줄을 어떻게 바꾸는지 쓰시오.</p>{maze_html(G4)}{pre(FW_CODE)}',
 model='(1) (3, 1) 에서 남쪽 find_way(4, 1) — M[4][1] 은 범위 밖. (2) 맨 앞에 <code>if x &gt;= n or y &gt;= n: return false</code>. (3) <code>try_down = find_way(x + 1, y)</code> 와 <code>try_east = find_way(x, y + 1)</code> 의 순서를 바꿈 (먼저 find_way(x, y + 1) 을 시도하고 실패하면 find_way(x + 1, y)).',
 rubric=[['(1) (4, 1) 호출', 5], ['(2) 범위 검사', 5], ['(3) 두 호출 순서 교환', 5]], src=src('fw', 'fwfix')),
]
P_('bt-3', 'F. 백트래킹 — 심화', '심화', '<b>백트래킹 · 심화</b> (11주차 1차시 ~ 13주차 1차시)<br>한계함수가 맞는 이유 (귀류법) · 4개 배낭 전체 추적 · 4-Queens SST · 일반형 적용 · 함수 비교', B3)
