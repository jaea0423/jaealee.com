# 백트래킹 개념노트 — A4 인쇄판 (build_greedy.py 와 같은 표현법 · 구조: 영문 용어 + 용어 표기 쪽, problem / input / output / example)
# 범위: 11주차 1차시 ~ 13주차 1차시 전반 (미로 · N-Queens · Subset Sum · 일반형 · SST · Knapsack)
import html as H, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapgen import *
from itertools import combinations, product
from fractions import Fraction as Fr
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'algorithm/lecture/chapter/backtracking.html')

# ═════════ 검증 ═════════
G4 = ['0111', '0010', '1011', '0000']
G5 = ['01010', '00001', '01001', '01100', '00110']
def find_way(G):
    n = len(G); log = []
    def fw(x, y, path):
        if x >= n or y >= n: log.append(('out', x, y)); return None
        if G[x][y] == '1': log.append(('wall', x, y)); return None
        if (x, y) == (n - 1, n - 1): return path + [(x, y)]
        log.append(('ok', x, y))
        r = fw(x + 1, y, path + [(x, y)])
        return r if r else fw(x, y + 1, path + [(x, y)])
    return fw(0, 0, []), log
P4, L4 = find_way(G4); P5, L5 = find_way(G5)
assert P4 == [(0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (3, 2), (3, 3)]
assert P5 == [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4)]
DEAD5 = {(x, y) for k, x, y in L5 if k == 'ok'} - set(P5); assert DEAD5 == {(2, 0), (3, 0), (4, 0), (4, 1)}
def queens(n):
    sols = []; X = [0] * n
    def ok(k, c): return all(X[i] != c and abs(X[i] - c) != abs(i - k) for i in range(k))
    def go(k):
        if k == n: sols.append(X[:]); return
        for c in range(n):
            if ok(k, c): X[k] = c; go(k + 1)
    go(0); return sols
assert queens(4) == [[1, 3, 0, 2], [2, 0, 3, 1]]
A7 = [8, 6, 7, 5, 3, 10, 9]; S15 = 15
SUBS = sorted(sorted(c) for r in range(1, 8) for c in combinations(A7, r) if sum(c) == S15)
assert SUBS == [[3, 5, 7], [5, 10], [6, 9], [7, 8]]
DP_A = [8, 6, 7]
DP = [[False] * 16 for _ in DP_A]
for i, a in enumerate(DP_A):
    for s in range(16):
        prev = (lambda t: (t == 0) if i == 0 else (DP[i - 1][t] if t >= 0 else False))
        DP[i][s] = s == 0 or (i == 0 and s == a) or (i > 0 and (DP[i - 1][s] or (s - a >= 0 and DP[i - 1][s - a])))
assert DP[2][15] and [s for s in range(16) if DP[2][s]] == [0, 6, 7, 8, 13, 14, 15]
AS = sorted(A7); cnt = [0, 0]
def s2(k, cs, pr):
    cnt[pr] += 1
    if k == 7: return
    if (not pr) or cs + AS[k] <= S15: s2(k + 1, cs + AS[k], pr)
    s2(k + 1, cs, pr)
s2(0, 0, 0); s2(0, 0, 1); assert cnt == [255, 93]
# Knapsack
K4, S4, P4k = 16, [2, 5, 10, 5], [40, 30, 50, 10]
best4 = max((sum(P4k[i] for i in c), c) for r in range(5) for c in combinations(range(4), r) if sum(S4[i] for i in c) <= K4)
assert best4 == (90, (0, 2))
P3, S3, K3 = [15, 16, 6], [3, 4, 2], 5
def frac(i, size, P=P3, S=S3):
    B = Fr(0)
    for j in sorted(range(i, len(P)), key=lambda j: -Fr(P[j], S[j])):
        if size == 0: break
        if S[j] <= size: B += P[j]; size -= S[j]
        else: B += Fr(P[j]) * size / S[j]; size = 0
    return B
assert frac(0, 16, P4k, S4) == 115 and frac(1, 2) == 8 and frac(2, 2) == 6 and frac(3, 0) == 0 and frac(3, 2) == 0 and frac(1, 5) == 19

# ═════════ 그림 ═════════
def fig_maze(G, path, dead=(), W=330, title='', mark_x=(), small=False):
    n = len(G); C = (W - 40) / n
    L, T = 34, 30                     # 왼쪽 · 위 여백 (row · column 번호 자리)
    st = ' style="max-width:54mm;display:block;margin:0 auto"' if small else ''   # 미로 그림 작게
    o = [f'<svg viewBox="0 0 {W + 14} {W + 10}" role="img"{st}><title>{title}</title>']
    for k in range(n):                # row 번호 (왼쪽) · column 번호 (위)
        o.append(f'<text x="{L - 9}" y="{T + k * C + C / 2 + 5}" font-size="14" fill="#6B7280" text-anchor="end">{k}</text>')
        o.append(f'<text x="{L + k * C + C / 2}" y="{T - 9}" font-size="14" fill="#6B7280" text-anchor="middle">{k}</text>')
    for x in range(n):
        for y in range(n):
            X0, Y0 = L + y * C, T + x * C
            fill = '#000' if G[x][y] == '1' else (YEL if (x, y) in path else ('#F7D9D1' if (x, y) in dead else '#fff'))
            o.append(f'<rect x="{X0}" y="{Y0}" width="{C}" height="{C}" fill="{fill}" stroke="#000" stroke-width="1.4"/>')
            if (x, y) in dead: o.append(f'<text x="{X0 + C / 2}" y="{Y0 + C / 2 + 6}" font-size="18" font-weight="800" text-anchor="middle" fill="{RED}">✕</text>')
    pts = ' '.join(f'{L + y * C + C / 2},{T + x * C + C / 2}' for x, y in path)
    if path: o.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2.4"/>')
    fs = 19 if small else 12.5
    o.append(f'<text x="{L + C / 2}" y="{T + C / 2 - C * .22}" font-size="{fs}" font-weight="800" text-anchor="middle">start</text>')
    o.append(f'<text x="{L + (n - .5) * C}" y="{T + (n - .5) * C - C * .22}" font-size="{fs}" font-weight="800" text-anchor="middle">goal</text>')
    o.append('</svg>'); return ''.join(o)

def fig_board(X, W=300, title=''):
    n = len(X); C = (W - 40) / n; o = [f'<svg viewBox="0 0 {W} {W - 10}" role="img"><title>{title}</title>']
    for r in range(n):
        for c in range(n):
            o.append(f'<rect x="{30 + c * C}" y="{10 + r * C}" width="{C}" height="{C}" fill="{YEL if X[r] == c else "#fff"}" stroke="#000" stroke-width="1.4"/>')
            if X[r] == c: o.append(f'<text x="{30 + c * C + C / 2}" y="{10 + r * C + C / 2 + 8}" font-size="22" font-weight="800" text-anchor="middle">Q</text>')
        o.append(f'<text x="18" y="{10 + r * C + C / 2 + 5}" font-size="13" font-weight="700" text-anchor="middle">{r}</text>')
    o.append('</svg>'); return ''.join(o)

def fig_diag():
    W, C = 680, 46; o = [f'<svg viewBox="0 0 {W} 296" role="img" style="max-width:128mm;display:block;margin:0 auto"><title>대각선 판정</title>']
    x0, y0 = 40, 30
    for r in range(5):
        for c in range(5):
            o.append(f'<rect x="{x0 + c * C}" y="{y0 + r * C}" width="{C}" height="{C}" fill="#fff" stroke="#000" stroke-width="1"/>')
    qi, qk = (1, 4), (4, 1)
    cx = lambda c: x0 + c * C + C / 2; cy = lambda r: y0 + r * C + C / 2
    for (r, c), lab in ((qi, '1'), (qk, '2')):
        o.append(f'<rect x="{x0 + c * C}" y="{y0 + r * C}" width="{C}" height="{C}" fill="{YEL}" stroke="#000" stroke-width="1.6"/><text x="{cx(c)}" y="{cy(r) + 5}" font-size="19" font-weight="800" text-anchor="middle">Q<tspan font-size="12" dy="4">{lab}</tspan></text>')
    # 대각선 · 밑변 · 높이: 두 Q 중심끼리, 글자보다 위 (나중에 그림)
    o.append(f'<line x1="{cx(4)}" y1="{cy(1)}" x2="{cx(1)}" y2="{cy(4)}" stroke="{RED}" stroke-width="2.4"/>')
    o.append(f'<line x1="{cx(1)}" y1="{cy(4)}" x2="{cx(4)}" y2="{cy(4)}" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/><line x1="{cx(4)}" y1="{cy(4)}" x2="{cx(4)}" y2="{cy(1)}" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/>')
    for k in range(5):   # row · column 번호
        o.append(f'<text x="{x0 - 9}" y="{cy(k) + 5}" font-size="13" fill="#6B7280" text-anchor="end">{k}</text><text x="{cx(k)}" y="{y0 - 8}" font-size="13" fill="#6B7280" text-anchor="middle">{k}</text>')
    # 밑변 · 높이 옆에 식
    o.append(f'<text x="{(cx(1) + cx(4)) / 2}" y="{y0 + 5 * C + 22}" font-size="15" font-weight="700" text-anchor="middle">밑변 = |c − X[i]|</text>')
    o.append(f'<text x="{x0 + 5 * C + 10}" y="{(cy(1) + cy(4)) / 2 + 5}" font-size="15" font-weight="700">높이 = |k − i|</text>')
    tx = x0 + 5 * C + 150
    for j, (q, s) in enumerate([('1', 'row = i, column = X[i]'), ('2', 'row = k, column = c')]):
        o.append(f'<text x="{tx}" y="{y0 + 40 + j * 34}" font-size="15" font-weight="600">Q<tspan font-size="10" dy="4">{q}</tspan><tspan dy="-4">: {s}</tspan></text>')
    o.append('</svg>'); return ''.join(o)

def fig_sst(root, W=680, DY=70, title='', levels=None, backtrack=False, fs=13, bh=28, todo_w=1, goal_note='', bt_label=True):
    """과제 형식 SST. node = [라벨, branch 라벨, 상태, 자식, (아래줄)]
    상태: ok = 상자, x = 상자 + 큰 ✕ (실패), ans = 상자 + 동그라미 + '정답 발견', todo = 상자 없는 branch (탐색 안 함), more = 점선 상자 (다른 그림에서 이어짐)"""
    sub = lambda nd: nd[4] if len(nd) > 4 else ''
    def tw(t, f):   # 글자 폭 추정 (Pretendard 기준, em)
        em = 0
        for ch in t:
            em += 1.0 if '가' <= ch <= '힣' else (.3 if ch in '[](),.· ' else (.6 if ch in '=≤>→+−' else .58))
        return em * f
    bw_ = lambda nd: max(tw(nd[0], fs), tw(sub(nd), fs - 2)) + 14
    pos = {}; cnt = [0.0]
    def lay(nd, d):
        if not nd[3]:
            w = todo_w if nd[2] == 'todo' else 1
            x = cnt[0] + w / 2; cnt[0] += w
        else:
            xs = [lay(c, d + 1) for c in nd[3]]; x = (xs[0] + xs[-1]) / 2
        pos[id(nd)] = (x, d); return x
    lay(root, 0); depth = max(d for _, d in pos.values())
    right_pad = 60 if levels else 0
    DX = (W - 20 - right_pad) / cnt[0]
    H = bh + (12 if any(sub(n) for n in [root]) else 0)
    def allnodes(nd):
        yield nd
        for c in nd[3]: yield from allnodes(c)
    hasub = any(sub(n) for n in allnodes(root)); bh2 = bh + (16 if hasub else 0)
    # 이웃 leaf 상자가 칸보다 넓으면 한 칸씩 아래로 엇갈려 놓음 (지그재그)
    drop = set(); grp = set(); bw_raw = bw_
    for nd in allnodes(root):
        kids = [c for c in nd[3] if c[2] != 'todo' and not c[3]]
        if any(bw_raw(c) > DX * .92 for c in kids):
            for k, c in enumerate(kids):
                grp.add(id(c))
                if k % 2: drop.add(id(c))
    def bw_(nd):   # leaf 상자는 칸에 맞춤 (엇갈린 묶음이면 두 칸까지)
        w = bw_raw(nd)
        return w if nd[3] else min(w, DX * (1.84 if id(nd) in grp else .92))
    Hh = depth * DY + bh2 + 22 + (bh2 + 10 if drop else 0)
    X_ = lambda nd: 10 + pos[id(nd)][0] * DX
    Y_ = lambda nd: 8 + pos[id(nd)][1] * DY + (bh2 + 10 if id(nd) in drop else 0)
    o = [f'<svg viewBox="0 0 {W} {Hh}" role="img"><title>{title}</title><defs><marker id="bta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9" fill="none" stroke="#000" stroke-width="1.6"/></marker></defs>']
    if levels:   # 오른쪽 단계 라벨 (X[0], X[1], …)
        for d, lab in enumerate(levels):
            if d < depth: o.append(f'<text x="{W - 8}" y="{8 + d * DY + bh2 + (DY - bh2) / 2 + 5}" font-size="{fs}" font-weight="700" text-anchor="end">{lab}</text>')
    def edges(nd):
        for c in nd[3]:
            x1, y1, x2 = X_(nd), Y_(nd) + bh2, X_(c)
            y2 = Y_(c)   # 탐색 안 한 branch 도 같은 길이 (끝에 보이지 않는 흰 상자)
            o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.4"/>')
            mx, my = .45 * x1 + .55 * x2, .45 * y1 + .55 * y2
            right = x2 >= x1 + 1; mid = abs(x2 - x1) < 1
            anchor = 'middle' if mid else ('start' if right else 'end')
            o.append(f'<text x="{mx + (0 if mid else (7 if right else -7))}" y="{my}" font-size="{fs - .5}" font-weight="700" text-anchor="{anchor}">{c[1]}</text>')
            if backtrack and c[2] == 'x':   # 실패 node → 부모로 돌아가는 곡선 화살표
                side = -1 if x2 < x1 else 1; bw = bw_(c)
                sx, sy = x2 + side * (bw / 2 + 4), Y_(c) + bh2 / 2
                ex, ey = x1 + side * (bw_(nd) / 2 + 4), Y_(nd) + bh2 / 2
                cxp = min(sx, ex) - 28 if side < 0 else max(sx, ex) + 28
                o.append(f'<path d="M{sx} {sy} Q{cxp} {(sy + ey) / 2} {ex} {ey}" fill="none" stroke="#000" stroke-width="1.2" marker-end="url(#bta)"/>')
                if bt_label:
                    mx2 = .25 * sx + .5 * cxp + .25 * ex; tw = 9 * (fs - 2) * .55
                    anc = 'end' if side < 0 else 'start'; tx = mx2 - 4 if side < 0 else mx2 + 4
                    if side < 0 and tx - tw < 2: anc, tx = 'start', mx2 + 6
                    if side > 0 and tx + tw > W - 2: anc, tx = 'end', mx2 - 6
                    o.append(f'<text x="{tx}" y="{(sy + ey) / 2 + 4}" font-size="{fs - 2}" font-style="italic" text-anchor="{anc}">backtrack</text>')
            edges(c)
    edges(root)
    for nd in allnodes(root):
        x, y = X_(nd), Y_(nd); bw = bw_(nd)
        if nd[2] == 'todo':
            o.append(f'<rect x="{x - 20}" y="{y}" width="40" height="{bh2}" fill="#fff"/>'); continue
        dash = ' stroke-dasharray="5 3"' if nd[2] == 'more' else ''
        o.append(f'<rect x="{x - bw / 2}" y="{y}" width="{bw}" height="{bh2}" fill="{YEL if nd[2] in ('ans', 'hl') else '#fff'}" stroke="#000" stroke-width="1.5"{dash}/>')
        ty = y + (bh2 / 2 + fs * .36 if not sub(nd) else bh / 2 + fs * .3)
        o.append(f'<text x="{x}" y="{ty}" font-size="{fs}" font-weight="800" text-anchor="middle">{nd[0]}</text>')
        if sub(nd): o.append(f'<text x="{x}" y="{y + bh2 - 7}" font-size="{fs - 2}" font-weight="600" text-anchor="middle">{sub(nd)}</text>')
        if nd[2] == 'x':
            e = 3
            o.append(f'<line x1="{x - bw / 2 - e}" y1="{y - e}" x2="{x + bw / 2 + e}" y2="{y + bh2 + e}" stroke="#000" stroke-width="1.5"/><line x1="{x + bw / 2 + e}" y1="{y - e}" x2="{x - bw / 2 - e}" y2="{y + bh2 + e}" stroke="#000" stroke-width="1.5"/>')
        if nd[2] == 'ans':
            o.append(f'<ellipse cx="{x}" cy="{y + bh2 / 2}" rx="{bw / 2 + 7}" ry="{bh2 / 2 + 8}" fill="none" stroke="#000" stroke-width="1.6"/>')
            if goal_note: o.append(f'<text x="{x + bw / 2 + 18}" y="{y + bh2 / 2 + 5}" font-size="{fs}" font-weight="700">“{goal_note}”</text>')
    o.append('</svg>'); return ''.join(o)

def maze_sst(G):
    """find_way 순서 그대로: ↓ 먼저, 막히면 →. 정답을 찾은 뒤 남은 branch 는 상자 없이"""
    n = len(G); found = [False]
    def go(x, y, lab):
        nd = [f'({x},{y})', lab, 'ok', []]
        if x >= n or y >= n or G[x][y] == '1': nd[2] = 'x'; return nd
        if (x, y) == (n - 1, n - 1): nd[2] = 'ans'; found[0] = True; return nd
        for dx, dy, l in ((1, 0, '↓'), (0, 1, '→')):
            nd[3].append(['', l, 'todo', []] if found[0] else go(x + dx, y + dy, l))
        return nd
    return go(0, 0, '')
def queens_sst(n, prefix=(), only=None, first_only=False):
    """nqueens 순서 그대로: column 0 ~ n−1, is_safe 실패는 ✕, 첫 정답 이후는 상자 없이.
    only = {깊이 1 의 column: 'full' | 'more'} 로 그림을 나눠 그림"""
    found = [False]
    lab = lambda X: '[' + ','.join(map(str, X)) + ']' if X else '[ ]'
    safe = lambda X, c: all(X[i] != c and abs(X[i] - c) != abs(i - len(X)) for i in range(len(X)))
    def go(X, e):
        nd = [lab(X), e, 'ok', []]
        if len(X) == n: nd[2] = 'ans'; found[0] = first_only; return nd
        for c in range(n):
            Y = list(X) + [c]
            if found[0]: nd[3].append(['', str(c), 'todo', []])
            elif not safe(X, c): nd[3].append([lab(Y), str(c), 'x', []])
            elif only is not None and len(X) == len(prefix) and only.get(c) == 'more':
                nd[3].append([lab(Y), str(c), 'more', []])
                if first_only: simulate(Y)
            elif only is not None and len(X) == len(prefix) and c not in only: nd[3].append(['', str(c), 'todo', []])
            else: nd[3].append(go(Y, str(c)))
        return nd
    def simulate(X):   # 그림에는 안 그리지만 found 를 맞추려고 탐색만
        if found[0]: return
        if len(X) == n: found[0] = True; return
        for c in range(n):
            if safe(X, c): simulate(list(X) + [c])
    return go(list(prefix), '')
SST4 = maze_sst(G4); SST5 = maze_sst(G5)
FIG_SST4 = fig_sst(SST4, DY=66, title='4 × 4 미로 SST')
FIG_SST5 = fig_sst(SST5, DY=56, title='5 × 5 미로 SST')
# nqueens 는 print 후에도 계속 돌므로 끝까지 (정답 2개)
QA = queens_sst(4, (), {0: 'full', 1: 'more', 2: 'more', 3: 'more'}); QB = queens_sst(4, (1,)); QC = queens_sst(4, (2,)); QD = queens_sst(4, (3,))
FIG_QA = fig_sst(QA, DY=82, fs=12, levels=['X[0]', 'X[1]', 'X[2]', 'X[3]'], title='4-Queens SST — X[0] = 0')
FIG_QB = fig_sst(QB, DY=82, fs=12, levels=['X[1]', 'X[2]', 'X[3]'], title='4-Queens SST — X[0] = 1')
FIG_QC = fig_sst(QC, DY=82, fs=12, levels=['X[1]', 'X[2]', 'X[3]'], title='4-Queens SST — X[0] = 2')
FIG_QD = fig_sst(QD, DY=82, fs=12, levels=['X[1]', 'X[2]', 'X[3]'], title='4-Queens SST — X[0] = 3')
def ss_tree():
    """subsetsum1 (A = [8, 6, 7], S = 15) — 교수님 설명 순서, 첫 True 에서 멈춤"""
    def nd(lab, e, st='ok', ch=()): return [lab, e, st, list(ch)]
    return nd('S = 15', '', 'ok', [
        nd('S = 7', '○', 'ok', [nd('S = 1', '○', 'ok', [nd('S = −6', '○', 'x'), nd('S = 1', '✕', 'x')]),
                                nd('S = 7', '✕', 'ok', [nd('S = 0', '○', 'ans')])]),
        nd('', '✕', 'todo')])
FIG_SS = fig_sst(ss_tree(), DY=74, levels=['8', '6', '7'], title='Subset Sum SST')
def ss2_tree():
    """subsetsum2 — 뒤에서부터 A[2] = 7, A[1] = 6, A[0] = 8 (첫 True 에서 멈춤, subsetsum1 그림과 같은 기준)"""
    def nd(lab, e, st='ok', ch=()): return [lab, e, st, list(ch)]
    return nd('S = 15', '', 'ok', [
        nd('S = 8', '○', 'ok', [nd('S = 2', '○', 'ok', [nd('S = −6', '○', 'x'), nd('S = 2', '✕', 'x')]),
                                nd('S = 8', '✕', 'ok', [nd('S = 0', '○', 'ans')])]),
        nd('', '✕', 'todo')])
assert 15 - 7 - 6 - 8 == -6 and 15 - 7 - 8 == 0
FIG_SS2 = fig_sst(ss2_tree(), DY=74, levels=['7', '6', '8'], title='subsetsum2 SST')
def sol_tree():
    """subsetsum_sol — subsetsum1 과 같은 순서, 아래 줄 = return 값. 포함 case 가 성공하면 제외 case 는 안 봄"""
    def nd(lab, e, st, ret, ch=()): return [lab, e, st, list(ch), ret]
    return nd('S = 15', '', 'ok', 'return [8, 7]', [
        nd('S = 7', '○', 'ok', 'return [7]', [nd('S = 1', '○', 'ok', 'return None', [nd('S = −6', '○', 'x', 'None'), nd('S = 1', '✕', 'x', 'None')]),
                                             nd('S = 7', '✕', 'ok', 'return [7]', [nd('S = 0', '○', 'ans', 'return [ ]')])]),
        ['', '✕', 'todo', []]])
FIG_SOL = fig_sst(sol_tree(), DY=84, levels=['8', '6', '7'], title='subsetsum_sol SST')
def sol2_tree():
    """subsetsum_sol2 — X[k] = 1 먼저, 0 나중. 끝 (k == n) 까지 가서 합 확인, 멈추지 않음"""
    A3 = [8, 6, 7]
    def go(X):
        lab = '[' + ','.join(map(str, X)) + ']' if X else '[ ]'
        if len(X) == 3:
            t = sum(a for a, x in zip(A3, X) if x)
            return [lab, str(X[-1]), 'ans' if t == 15 else 'x', [], f'합 {t}']
        return [lab, str(X[-1]) if X else '', 'ok', [go(X + [1]), go(X + [0])]]
    return go([])
FIG_SOL2 = fig_sst(sol2_tree(), DY=78, levels=['8', '6', '7'], title='subsetsum_sol2 SST')
def prune_tree():
    """가지치기 버전 — sort 한 A = [6, 7, 8], S = 15. 포함해서 S 를 넘으면 그 branch 는 호출 안 함"""
    A3 = [6, 7, 8]; pruned = []
    def go(X, t):
        lab = '[' + ','.join(map(str, X)) + ']' if X else '[ ]'
        e = str(X[-1]) if X else ''
        if len(X) == 3: return [lab, e, 'ans' if t == 15 else 'x', [], f'합 {t}']
        k = len(X); ch = []
        if t + A3[k] <= 15: ch.append(go(X + [1], t + A3[k]))
        else: ch.append([lab[:-1] + (',' if X else '') + '1]', '1', 'x', [], f'{t + A3[k]} > 15']); pruned.append(X + [1])
        ch.append(go(X + [0], t))
        return [lab, e, 'ok', ch, f'합 {t}']
    t = go([], 0); return t, pruned
PRUNE_TREE, PRUNED = prune_tree(); assert PRUNED == [[1, 1, 1]]
def _calls(nd): return (0 if nd[2] == 'x' and nd[4].endswith('> 15') else 1) + sum(_calls(c) for c in nd[3])
assert _calls(PRUNE_TREE) == 14   # 가지치기 없으면 1 + 2 + 4 + 8 = 15
FIG_PRUNE = fig_sst(PRUNE_TREE, DY=78, levels=['6', '7', '8'], title='가지치기 SST')
def code_diff(lang, title, rows):
    """rows = [(줄, 'dim' | 'new')] — 그대로인 줄은 흐리게, 바뀐 줄은 형광 배경"""
    out = []
    for line, kind in rows:
        if '#' in line: c, cm = line.split('#', 1); t = H.escape(c) + '<span class="cm">#' + H.escape(cm) + '</span>'
        else: t = H.escape(line)
        st = 'opacity:.38' if kind == 'dim' else 'background:var(--hl);display:inline-block;width:100%'
        out.append(f'<span style="{st}">{t}</span>')
    return f'<div class="code"><div class="ch"><span class="lang">{lang}</span><span>{title}</span></div><pre>{chr(10).join(out)}</pre></div>'
PRUNE_CODE = code_diff('pseudocode', 'subsetsum_sol2(k) — 가지치기', [
    ('def subsetsum_sol2(k):', 'dim'),
    ('    if k == n:', 'dim'),
    ('        current_sum = 0', 'dim'),
    ('        for i in range(n):', 'dim'),
    ('            if X[i] == 1:', 'dim'),
    ('                current_sum += A[i]', 'dim'),
    ('        if current_sum == S:', 'dim'),
    ('            print(X)', 'dim'),
    ('        return', 'dim'),
    ('    if current_sum + A[k] <= S:      # 바뀐 부분: 포함해도 S 를 넘지 않을 때만', 'new'),
    ('        X[k] = 1                     # 포함 case', 'new'),
    ('        subsetsum_sol2(k + 1)', 'new'),
    ('    X[k] = 0', 'dim'),
    ('    subsetsum_sol2(k + 1)', 'dim')])
def ks_tree():
    """0/1 knapsack 판서 example — 왼쪽 = 넣음 (1), 오른쪽 = 안 넣음 (0)"""
    return ['[ ]', '', 'ok', [
        ['[1]', '1 (upper bound 23)', 'ok', [
            ['[1,1]', '1', 'x', [], 'size 7 > 5'],
            ['[1,0]', '0 (upper bound 21)', 'ok', [
                ['[1,0,1]', '1 (upper bound 21)', 'ans', [], 'p 21 → MP'],
                ['[1,0,0]', '0', 'x', [], 'upper bound 15 ≤ 21']], 'p 15 · s 3']], 'p 15 · s 3'],
        ['[0]', '0', 'x', [], 'upper bound 19 ≤ 21']], 'p 0 · s 0']

def fig_bag(fills, note, U=14, K=16, S=S4, P=P4k, items=True):
    """배낭 그림: 왼쪽 눈금 (맨 위 = K), 가운데 배낭, 오른쪽 item 목록. 아래 글은 배낭 아래 가운데"""
    BW = 120; x0 = 58; y0 = 14; H0 = K * U; LX = x0 + BW + 26
    W = LX + (120 if items else 0)
    o = [f'<svg viewBox="0 0 {W} {H0 + 52}" role="img" style="max-width:{W * .26:.0f}mm;display:block;margin:0 auto"><title>{note}</title>']
    for t in range(0, K + 1, 4):
        y = y0 + H0 - t * U; lab = f'K = {K}' if t == K else str(t)
        o.append(f'<line x1="{x0 - 5}" y1="{y}" x2="{x0}" y2="{y}" stroke="#000"/><text x="{x0 - 9}" y="{y + 4}" font-size="12" font-weight="{800 if t == K else 600}" text-anchor="end">{lab}</text>')
    y = y0 + H0
    for i, w, kind in fills:
        y -= w * U; val = Fr(P[i]) * w / S[i]
        o.append(f'<rect x="{x0 + 4}" y="{y}" width="{BW - 8}" height="{w * U}" fill="{YEL}" stroke="#000" stroke-width="1.4"/>')
        amt = str(w) if w == S[i] else f'{w}/{S[i]}'
        cy = y + w * U / 2
        o.append(f'<text x="{x0 + BW / 2}" y="{cy - 1}" font-size="12" font-weight="800" text-anchor="middle">{i + 1}번 {amt}</text>')
        o.append(f'<text x="{x0 + BW / 2}" y="{cy + 12}" font-size="11" font-weight="600" text-anchor="middle">({val})</text>')
    if y > y0 + 1: o.append(f'<text x="{x0 + BW / 2}" y="{(y0 + y) / 2 + 5}" font-size="13" font-weight="800" text-anchor="middle" fill="{RED}">빈 {round((y - y0) / U)}</text>')
    o.append(f'<path d="M{x0} {y0 - 6} V{y0 + H0 + 3} H{x0 + BW} V{y0 - 6}" fill="none" stroke="#000" stroke-width="2.4"/>')
    if items:   # 넣을 수 있는 item 목록 (input 과 같음)
        o.append(f'<text x="{LX}" y="{y0 + 10}" font-size="12" font-weight="800">item: size (profit)</text>')
        for k in range(len(S)):
            o.append(f'<text x="{LX}" y="{y0 + 32 + k * 20}" font-size="12" font-weight="600">{k + 1}번: {S[k]} ({P[k]})</text>')
    o.append(f'<text x="{x0 + BW / 2}" y="{H0 + 46}" font-size="13" font-weight="700" text-anchor="middle">{note}</text>')
    o.append('</svg>'); return ''.join(o)
FIG_FR = fig_bag([(0, 2, 'r'), (1, 5, 'r'), (2, 9, 'r')], 'fractional: 40 + 30 + 45 = 115')
FIG_80 = fig_bag([(0, 2, 'r'), (1, 5, 'r'), (3, 5, 'r')], '0/1 가성비 순 (greedy): 80')
FIG_90 = fig_bag([(0, 2, 'r'), (2, 10, 'r')], '0/1 optimal: 40 + 50 = 90')

def fig_ksst():
    W, Hh = 680, 400
    o = [f'<svg viewBox="0 0 {W} {Hh}" role="img"><title>0/1 knapsack 상태 공간 트리</title>']
    N = {'r': (340, 14, '[ ]', 'p 0 · s 0'), 'a': (190, 124, '[1]', 'p 15 · s 3'), 'b': (290, 234, '[1, 0]', 'p 15 · s 3'), 'c': (200, 344, '[1, 0, 1]', 'p 21 · s 5')}
    Xn = {'x1': (80, 234, '[1, 1]', 'size 7 > 5'), 'x2': (420, 344, '[1, 0, 0]', 'upper bound 15 ≤ 21'), 'x3': (540, 124, '[0]', 'upper bound 19 ≤ 21')}
    def ln(a, b, lab, cut=False, right=False):
        x1, y1 = a[0], a[1] + 44; x2, y2 = b[0], b[1]
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED if cut else "#000"}" stroke-width="1.6"{" stroke-dasharray=\"6 4\"" if cut else ""}/>')
        o.append(f'<text x="{(x1 + x2) / 2 + (9 if right else -9)}" y="{(y1 + y2) / 2}" font-size="12.5" font-weight="700" text-anchor="{"start" if right else "end"}">{lab}</text>')
    ln(N['r'], N['a'], 'X[0] = 1 · upper bound 23'); ln(N['r'], Xn['x3'], 'X[0] = 0 · upper bound 19', True, True)
    ln(N['a'], Xn['x1'], 'X[1] = 1', True); ln(N['a'], N['b'], 'X[1] = 0 · upper bound 21', False, True)
    ln(N['b'], N['c'], 'X[2] = 1 · upper bound 21'); ln(N['b'], Xn['x2'], 'X[2] = 0 · upper bound 15', True, True)
    for k, (x, y, a, b) in N.items():
        o.append(f'<rect x="{x - 60}" y="{y}" width="120" height="44" rx="7" fill="{YEL if k == "c" else "#fff"}" stroke="#000" stroke-width="1.6"/>')
        o.append(f'<text x="{x}" y="{y + 18}" font-size="13.5" font-weight="800" text-anchor="middle">{a}</text><text x="{x}" y="{y + 36}" font-size="12.5" font-weight="600" text-anchor="middle">{b}</text>')
    for k, (x, y, a, b) in Xn.items():
        o.append(f'<rect x="{x - 60}" y="{y}" width="120" height="44" rx="7" fill="#F7D9D1" stroke="{RED}" stroke-width="1.5" stroke-dasharray="6 4"/>')
        o.append(f'<text x="{x}" y="{y + 18}" font-size="13.5" font-weight="800" text-anchor="middle" fill="{RED}">{a} ✕</text><text x="{x}" y="{y + 36}" font-size="12.5" font-weight="600" text-anchor="middle">{b}</text>')
    o.append('</svg>'); return ''.join(o)
FIG_KSST = fig_sst(ks_tree(), DY=82, levels=['X[0]', 'X[1]', 'X[2]'], title='0/1 knapsack SST')

def fig_vtri():
    """일반화 그림: 큰 삼각형 = SST 전체, 꼭짓점 = root, v 아래 작은 삼각형 = 앞으로 정할 부분"""
    W, Hh = 680, 300
    o = [f'<svg viewBox="0 0 {W} {Hh}" role="img"><title>노드 v</title>', '<polygon points="230,12 20,288 440,288" fill="#fff" stroke="#000" stroke-width="1.5"/>']
    pts = [(230, 12), (208, 50), (240, 88), (214, 126), (236, 162)]
    o.append('<polyline points="' + ' '.join(f'{x},{y}' for x, y in pts) + '" fill="none" stroke="#000" stroke-width="2.4"/>')
    o.append(f'<circle cx="230" cy="12" r="7" fill="#000"/><text x="218" y="17" font-size="13" font-weight="800" text-anchor="end">root</text>')
    for x, y in pts[1:-1]: o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="#000" stroke-width="1.4"/>')
    vx, vy = pts[-1]; o.append(f'<circle cx="{vx}" cy="{vy}" r="12" fill="{YEL}" stroke="#000" stroke-width="1.6"/><text x="{vx}" y="{vy + 5}" font-size="14" font-weight="800" text-anchor="middle">v</text>')
    for cx, lab, an in ((186, 'X[i] = 1', 'end'), (286, 'X[i] = 0', 'start')):
        o.append(f'<line x1="{vx}" y1="{vy + 12}" x2="{cx}" y2="206" stroke="#000" stroke-width="1.8"/><circle cx="{cx}" cy="206" r="6" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        o.append(f'<polygon points="{cx},212 {cx - 34},288 {cx + 34},288" fill="#E5E7EB" stroke="#000" stroke-width="1.3"/>')   # leaf 까지 = 큰 삼각형 밑변까지, 회색으로 구분
        o.append(f'<text x="{(vx + cx) / 2 + (-10 if an == "end" else 10)}" y="190" font-size="13" font-weight="800" text-anchor="{an}">{lab}</text>')
    tx = 470
    for j, t in enumerate(['v 까지 온 길 : X[0] ~ X[i − 1] 정함', 'v 의 두 branch : X[i] 정함', '회색 삼각형 : X[i + 1] ~ X[n − 1]']):
        o.append(f'<text x="{tx}" y="{60 + j * 44}" font-size="14" font-weight="700">{t}</text>')
    o.append('</svg>'); return ''.join(o)
def ks_full_tree():
    """P = [15, 16, 6], S = [3, 4, 2] 의 SST 전체 (거르기 전). v = [1] 강조"""
    P3, S3 = [15, 16, 6], [3, 4, 2]
    def go(X):
        p = sum(a for a, x in zip(P3, X) if x); sz = sum(a for a, x in zip(S3, X) if x)
        lab = '[' + ','.join(map(str, X)) + ']' if X else '[ ]'
        st = 'hl' if X == [1] else 'ok'
        ch = [] if len(X) == 3 else [go(X + [1]), go(X + [0])]
        return [lab, str(X[-1]) if X else '', st, ch, f'p {p} · s {sz}']
    return go([])
FIG_KFULL = fig_sst(ks_full_tree(), DY=80, fs=12, levels=['X[0]', 'X[1]', 'X[2]'], title='0/1 knapsack SST 전체')
FIG_V = fig_vtri()


x_ = lambda i: f'X[{i}]'
X, n_ = v('X'), v('n')
# fractional knapsack 동작 표 (K = 16) 검증
FR_ROWS = []; _left = K4
for i in range(4):
    put = min(S4[i], _left); got = Fr(P4k[i]) * put / S4[i]; _left -= put
    FR_ROWS.append([f'{i + 1}번', str(S4[i]), str(P4k[i]), str(P4k[i] // S4[i]), (f'{put}' if put == S4[i] else f'{put} / {S4[i]}'), str(got)])
assert sum(Fr(r[5]) for r in FR_ROWS) == 115 and FR_ROWS[2][4] == '9 / 10'
CH = []

# 1 ──────────────────────────────
CH.append(('1', 'Backtracking method', '11주차 1차시', [
 unit('', f'''<dl class="def"><dt>backtracking</dt><dd>거슬러 올라가는 method: {hl('진행 → 막힌다 → 되돌아간다 (back-track)')} 를 반복</dd></dl>'''),
 unit('지금까지 배운 method 와 비교', f'''{table(['method', 'approach', 'feature'], [
   ['Divide and Conquer', '큰 problem → 작은 problem 으로 나눠 recursive call', 'call 때 같은 것을 다시 계산 → 비효율'],
   ['Dynamic Programming', 'DC + 작은 problem 의 답을 DP table 에 저장 후 다시 사용', '다시 계산하지 않음 → 비효율 줄임'],
   ['Greedy Method', '현재 상태에서 가장 좋은 choice 를 반복', 'choice 를 되돌리지 않음<br>→ optimal 이라는 증명 필요'],
   ('sel', ['Backtracking', '가능한 choice 를 다 해 보고, 막히면 되돌아감', 'solution 이 있으면 무조건 찾음<br>→ 오래 걸릴 수 있음'])], ['30%', '40%', '30%'])}'''),
 unit('feature', f'''<ul class="dot"><li>사실 backtracking 은 {hl('가능한 방식을 다 해 보는 것')} — 막히면 되돌아가서 다시 시작</li>
 <li>오래 걸릴 수 있다<br>→ 하지만 {hl('한계함수 (bounding function) 로 쓸데없는 branch 를 제외')}하면 시간을 크게 줄일 수 있다 (5장){fn('보충', 'ex) Subset Sum 가지치기: recursive call 255 → 93 (4장).')}</li>
 <li>start → goal path 가 1개 이상 존재한다면 {hl('무조건 solution 을 찾을 수 있다')}</li>
 <li>greedy, DC, DP 로 solution 이 없을 때 {hl('최후의 보루')}로 쓰는 algorithm (비효율적이기 때문){fn('보충', '이 내용은 12주차 1차시 일반형 설명 때 나왔다.')}</li></ul>'''),
]))

# 2 ──────────────────────────────
CH.append(('2', 'example 1 : 미로 탈출', '11주차 1차시', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>미로의 왼쪽 위 (start) 에서 오른쪽 아래 (goal) 까지 갈 수 있는 {hl('path 찾기')}</dd>
 <dt>input</dt><dd>{v('n')} × {v('n')} 미로 {v('M')} (2차원 list){fn('보충', '수업에서 자료형을 따로 말하지 않았다. 코드에서 M[x][y] 로 한 칸을 꺼내므로 2차원 배열 — python 이면 list 안에 list (ex) M = [[0, 1, 1, 1], [0, 0, 1, 0], …]).')}</dd>
 <dt>output</dt><dd>path 가 있으면 true, 없으면 false</dd>
 <dt>example</dt><dd>input: 4 × 4 미로, 5 × 5 미로</dd>
 <dt>rule</dt><dd>가능한 방향은 남쪽 (↓), 동쪽 (→) — {hl('이 순서대로')} 탐방, 막히면 backtrack</dd></dl>'''),
 unit('동작 — 4 × 4 미로', f'''<div class="figrow"><figure>{fig_maze(G4, [], title='4×4 input', small=True)}<figcaption>input 미로</figcaption></figure><figure>{fig_maze(G4, P4, title='4×4 path', small=True)}<figcaption>찾은 path</figcaption></figure></div>
 {table(['^step', '동작'], [['1', '남쪽 → (1, 0)'], ['2', '남쪽 → (2, 0) 벽 → <mark>backtrack</mark>, 동쪽 → (1, 1)'], ['3', '남쪽 → (2, 1), 남쪽 → (3, 1)'], ['4', '남쪽 → 막힘 (미로 밖) → <mark>backtrack</mark>, 동쪽 → (3, 2)'], ['5', '남쪽 → 막힘 → <mark>backtrack</mark>, 동쪽 → (3, 3) <mark>goal</mark>']], ['12%', '88%'])}'''),
 unit('동작 — 5 × 5 미로', f'''<div class="figrow"><figure>{fig_maze(G5, [], title='5×5 input', small=True)}<figcaption>input 미로</figcaption></figure><figure>{fig_maze(G5, P5, dead=DEAD5, title='5×5 path', small=True)}<figcaption>찾은 path</figcaption></figure></div>
 {table(['^step', '동작'], [
   ['1', '남쪽 → (1, 0), (2, 0), (3, 0), (4, 0)'],
   ['2', '남쪽 → 막힘 (미로 밖) → <mark>backtrack</mark>, 동쪽 → (4, 1)'],
   ['3', '남쪽 → 막힘 → <mark>backtrack</mark>, 동쪽 → (4, 2) 벽 → <mark>backtrack</mark>'],
   ['4', '(3, 0), (2, 0) 은 이미 남쪽을 해 봤고 동쪽이 벽 → 계속 <mark>backtrack</mark>'],
   ['5', '(1, 0) 에서 동쪽 → (1, 1)'],
   ['6', '남쪽 → (2, 1) 벽 → <mark>backtrack</mark>, 동쪽 → (1, 2)'],
   ['7', '남쪽 → (2, 2)'],
   ['8', '남쪽 → (3, 2) 벽 → <mark>backtrack</mark>, 동쪽 → (2, 3)'],
   ['9', '남쪽 → (3, 3)'],
   ['10', '남쪽 → (4, 3) 벽 → <mark>backtrack</mark>, 동쪽 → (3, 4)'],
   ['11', '남쪽 → (4, 4) <mark>goal</mark>']], ['12%', '88%'])}'''),
 unit('상태 공간 트리 (State-Space Tree) — 4 × 4 미로', f'''<figure>{FIG_SST4}</figure>
 <p>발견 path: {' → '.join(f'({x}, {y})' for x, y in P4)}{fn('참고', '상태 공간 트리 (State-Space Tree, SST) 는 5장. node = 지금 위치, ✕ = 벽 · 미로 밖 (실패 → backtrack), 노랑 = 정답, 끝에 상자가 없는 branch = 정답을 찾아서 탐색하지 않은 branch.')}</p>'''),
 unit('상태 공간 트리 (State-Space Tree) — 5 × 5 미로', f'''<figure>{FIG_SST5}</figure>
 <p>발견 path: {' → '.join(f'({x}, {y})' for x, y in P5)}</p>'''),
 unit('find_way(x, y) — path 가 있으면 true', f'''<p>한 칸은 {v('M')}[{v('x')}][{v('y')}]{fn('참고', '미로판을 M, row 를 x, column 을 y 라 함 (5 × 5 미로면 x, y = 0 ~ 4).')}<br>갈 수 있는 칸은 {hl('safe')}.{fn('참고', '막힌 칸을 unsafe 라 할 수도 있지만 코드에서 필요 없어서 따로 정의하지 않는다.')}<br>첫 call: <code>find_way(0, 0)</code></p>{code('pseudocode', 'find_way(x, y)', """
def find_way(x, y):
    if x == n - 1 and y == n - 1:     # goal 에 도착한다면
        return true
    if M[x][y] == safe:               # 갈 수 있는 칸이면 (바로 backtrack 할 필요 없으면)
        try_down = find_way(x + 1, y) # 1순위: 남쪽으로 recursive call
        if try_down == true:          # 1순위로 goal 에 도착한다면
            return true
        try_east = find_way(x, y + 1) # 2순위 (1순위 실패 시): 동쪽으로 recursive call
        return try_east
    else:                             # 벽이면
        return false                  # backtrack""")}
 <ul class="dot"><li>남쪽이 실패하면 돌아와서 동쪽으로 시도 = backtrack{fn('판서 정정', '처음 판서는 두 번째 if 와 else 가 첫 if 안쪽에 들여써져 있었다 → 그러면 goal 이 아닐 때 아무것도 안 함. 12주차 1차시에 교수님이 if · if · else 를 같은 높이로 고치셨다.')}{fn('판서 정정', 'fine_way → find_way (오타).')}{fn('보충', '미로 밖 (x ≥ n 또는 y ≥ n) 검사가 없어서 실제로 돌리면 범위 밖 index 가 된다. 함수 맨 앞에 if x >= n or y >= n: return false 를 두면 된다.')}</li></ul>'''),
]))

# 3 ──────────────────────────────
CH.append(('3', 'example 2 : N-Queens', '11주차 1차시', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>{v('N')} × {v('N')} 체스판에 queen {v('N')} 개를 놓되 {hl('서로 같은 row, column, diagonal 에 있으면 안 됨')}</dd>
 <dt>input</dt><dd>체스판 크기 {v('N')}</dd>
 <dt>output</dt><dd>가능한 배치 {X} (모두 출력)<br>({X}[{v('k')}] = {v('k')} 번째 row 에 놓인 queen 의 column index)</dd>
 <dt>example</dt><dd>input: {v('N')} = 4<br>output: {X} = [1, 3, 0, 2], [2, 0, 3, 1]</dd></dl>'''),
 unit('4-Queens 의 solution 2가지', f'''<div class="figrow"><figure>{fig_board([1, 3, 0, 2], title='solution 1')}<figcaption>{X} = [1, 3, 0, 2]</figcaption></figure><figure>{fig_board([2, 0, 3, 1], title='solution 2')}<figcaption>{X} = [2, 0, 3, 1]</figcaption></figure></div>
 <p>{X}[0] 부터 채운다: {X}[0] = 0 가능 → {X}[1] 은 0 안 됨, 1 안 됨, 2 가능 → … 막히면 backtrack.</p>'''),
 unit('diagonal 판정', f'''<figure>{fig_diag()}</figure>
 <p>Q<sub>1</sub> = 이미 놓은 위쪽 queen, Q<sub>2</sub> = 새로 놓을 queen.<br>{hl('밑변 |c − X[i]| 과 높이 |k − i| 가 같으면 같은 diagonal')}.</p>
'''),
 unit('nqueens(k) · is_safe(k, c) — X[k] 를 정함', f'''<ul class="dot"><li><b>nqueens(k)</b>: row k 에 queen 을 놓을 column 을 정하고 다음 row 로 넘어감 (X[k] 결정)</li>
 <li><b>is_safe(k, c)</b>: row k, column c 에 놓아도 위쪽 queen 들과 충돌 (같은 column · diagonal) 이 없는지 확인</li>
 <li>첫 call: <code>nqueens(0)</code></li></ul>{code('pseudocode', 'nqueens(k) · is_safe(k, c)', """
def nqueens(k):
    if k == N:                  # 모든 row 를 거쳤다면
        print(X)                # 완성된 배치 하나 출력
        return
    for c in range(N):          # row k 에서 모든 column (c) 을 반복
        if is_safe(k, c):       # 놓아도 충돌이 없으면
            X[k] = c
            nqueens(k + 1)      # 다음 row 로 recursive call
    # for 가 끝남 = row k 에 놓을 곳 없음 → 앞 row 로 돌아감 (backtrack)

def is_safe(k, c):
    for i in range(k):          # queen 이 놓여 있는 모든 row (0 ~ k-1) 에서 반복
        if X[i] == c:           # 같은 column
            return False
        if abs(X[i] - c) == abs(i - k):   # 같은 diagonal (밑변 = 높이)
            return False
    return True                 # 충돌 없음""")}
 <ul class="dot"><li>print(X) 는 한 번에 배치 하나를 출력하지만, return 후 앞 row 의 for 가 다른 column 을 계속 시도하므로 {hl('모든 배치가 차례로 출력')}된다</li>
 <li>abs(x) = x 의 절댓값 |x| 을 return 하는 python 함수{fn('보충', 'ex) abs(−3) = 3, abs(3) = 3. abs(X[i] − c) = |X[i] − c|.')}</li>
 <li>row 마다 queen 은 하나씩 놓으므로 row 충돌은 확인할 필요 없다</li>
 <li>for 가 끝나면 이 row 에는 더 놓을 곳이 없음 → 위 row 로 돌아감 = backtrack{fn('판서 정정', '필기의 N-queens(k) / Nqueens(k+1) / pueudocode 등 이름 · 오타는 nqueens 로 통일. for 줄의 "$ c" 는 콜론.')}</li></ul>'''),
 unit('상태 공간 트리 (State-Space Tree) — 4-Queens', f'''<p>nqueens 는 print(X) 후에도 계속 돌기 때문에 SST 도 끝까지 그린다.</p>
 <figure>{FIG_QA}<figcaption>X[0] = 0 쪽 — 전부 실패. [1], [2], [3] 은 아래 그림에서 이어짐</figcaption></figure>
 <figure>{FIG_QB}<figcaption>X[0] = 1 쪽</figcaption></figure>'''),
 unit('', f'''<figure>{FIG_QC}<figcaption>X[0] = 2 쪽</figcaption></figure>
 <figure>{FIG_QD}<figcaption>X[0] = 3 쪽 — 전부 실패</figcaption></figure>
 <p>출력되는 배치 (찾은 순서): {X} = {hl('[1, 3, 0, 2]')}, {hl('[2, 0, 3, 1]')}<br>X[0] = 2, 3 쪽은 X[0] = 1, 0 쪽과 좌우 대칭.</p>'''),
]))

# 4 ──────────────────────────────
dp_rows = [[str(i), str(DP_A[i])] + [hl('T') if DP[i][s] else 'F' for s in range(16)] for i in range(3)]   # T 만 형광펜
assert DP[1][14] and DP[0][8] and DP[2][15] and DP[1][8] and not DP[1][9]
def dp_table():
    """i · A[i] 오른쪽 구분선, 위에 s 묶음 머리줄, 마지막 cell 동그라미 = 원하는 값"""
    sep = 'border-right:1.2pt solid var(--line)'
    cols = '<col style="width:5.5%"><col style="width:6.5%">' + '<col style="width:5.5%">' * 16
    h1 = (f'<tr><th class="c" rowspan="2" style="vertical-align:bottom">i</th><th class="c" rowspan="2" style="vertical-align:bottom;{sep}">A[i]</th>'
          f'<th class="c" colspan="16" style="border-bottom:.5pt solid var(--hair)">s (만들려는 합)</th></tr>')
    h2 = '<tr>' + ''.join(f'<th class="c">{c}</th>' for c in range(16)) + '</tr>'
    body = ''
    for i in range(3):
        cells = ''
        for c in range(16):
            t = 'T' if DP[i][c] else 'F'
            if i == 2 and c == 15: t = '<span style="display:inline-block;border:1.4pt solid #000;border-radius:50%;padding:0 .9mm">' + hl('T') + '</span>'
            elif t == 'T': t = hl('T')
            cells += f'<td class="c">{t}</td>'
        body += f'<tr><td class="c">{i}</td><td class="c" style="{sep}">{DP_A[i]}</td>{cells}</tr>'
    note = '<div style="text-align:right;font-size:8pt;margin-top:-1mm;padding-right:calc(2.75% - .4em)">원하는 값 DP[2][15] ↑</div>'   # 화살표가 동그라미 T 아래
    return f'<table class="t"><colgroup>{cols}</colgroup><thead>{h1}{h2}</thead><tbody>{body}</tbody></table>{note}'
DP_TABLE = dp_table()
CH.append(('4', 'example 3 : Subset Sum', '11주차 1차시 ~ 12주차 1차시', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>set {v('A')} 의 subset 중 {hl('element 의 합이 S 가 되는 subset')} 이 존재하는지 (혹은 그 subset 이 무엇인지)</dd>
 <dt>input</dt><dd>set {v('A')} (단, 양의 정수)<br>목표 합 {v('S')}</dd>
 <dt>output</dt><dd style="padding-top:0;padding-bottom:0"><table class="t" style="margin:0"><colgroup><col style="width:38%"><col style="width:62%"></colgroup><tbody><tr><td>subsetsum1, subsetsum2</td><td>존재하면 True, 없으면 False</td></tr><tr><td>subsetsum_sol</td><td>solution subset 하나 (없으면 None)</td></tr><tr><td style=\"border-bottom:0\">subsetsum_sol2</td><td style=\"border-bottom:0\">solution 을 모두 출력 (없으면 아무것도 출력 안 함)</td></tr></tbody></table></dd>
 <dt>example</dt><dd>input: <span style="display:inline-block;vertical-align:top">{v('A')} = {{8, 6, 7, 5, 3, 10, 9}}<br>{v('S')} = 15</span><br>output: subset 4개 — {{8, 7}}, {{7, 5, 3}}, {{5, 10}}, {{6, 9}}{fn('판서 정정', '필기의 A 는 {8, 6, 7, 5, 4, 10, 9} 였으나, 답 {7, 5, 3} 이 나오려면 4 가 아니라 3 이다 (12주차 1차시 판서로 확인).')}</dd></dl>
 <ul class="dot"><li>예전에 한 부분합 maximum (연속된 구간) 과 다름 — 순서 상관없고 연속되지 않아도 됨 → backtracking 으로 풀 수 있음</li>
 <li>element 마다 포함 / 제외 2가지 → subset 의 개수 {hl('2<sup>|A|</sup>')} 개를 하나씩 체크{fn('참고', 'element 하나마다 포함 / 제외 2가지를 고르고, 각 선택은 서로 영향을 주지 않는다 → 2 × 2 × … × 2 (|A| 번) = 2^|A|. ex) A 가 7개면 2^7 = 128 개 (공집합 포함).')}</li></ul>'''),
 unit('subsetsum1(A, S) — 있으면 True', f'''{code('pseudocode', 'subsetsum1(A, S)', """
def subsetsum1(A, S):
    if S == 0:                    # 목표 합이 됐다면
        return True
    if S < 0 or len(A) == 0:      # 목표 합보다 넘쳤거나 더 가져올 element 가 없음
        return False
    z = A[0]                      # 0번째와 나머지로 element 를 분할
    B = A[1:]
    with = subsetsum1(B, S - z)       # 포함 case: S 가 z 만큼 줄어듦
    without = subsetsum1(B, S)        # 제외 case: S 는 그대로
    return with or without            # 두 case 중 하나만 True 여도 True return""")}
 <p>with, without = z 를 포함한 / 제외한 case 의 결과.{fn('보충', 'with 는 python keyword 라 실제 python 코드에서는 변수 이름으로 쓸 수 없다 (ex) with_z). pseudocode 로는 상관없다.')}</p>
 <p style="margin-top:3mm"><b>상태 공간 트리 (State-Space Tree) — A = [8, 6, 7], S = 15</b></p><figure>{FIG_SS}<figcaption>node = 남은 목표 S, branch = 오른쪽에 적힌 element 를 포함 (○) 할지 제외 (✕) 할지{fn('보충', '교수님 설명대로 첫 True 에서 멈췄다. 위 코드는 with 와 without 을 둘 다 계산한 뒤 or 하므로 실제로는 나머지도 돈다. return subsetsum1(B, S − z) or subsetsum1(B, S) 로 쓰면 첫 True 에서 멈춘다.')}</figcaption></figure>'''),
 unit('subsetsum2(A, i, S) — 남은 element 를 index i 로', f'''<p>첫 call: <code>subsetsum2(A, len(A) - 1, S)</code></p>{code('pseudocode', 'subsetsum2(A, i, S)', """
# subsetsum1 과 같은 일 — list 를 자르지 않고 index i 만 줄임 (A[0] ~ A[i] 가 남은 element)
def subsetsum2(A, i, S):
    if S == 0:                        # 목표 합이 됐다면
        return True
    elif S < 0 or i == -1:            # 목표 합보다 넘쳤거나 남은 element 가 없음
        return False
    else:                             # 맨 뒤 A[i] 를 포함할지 제외할지
        with = subsetsum2(A, i - 1, S - A[i])     # 포함 case: S 가 A[i] 만큼 줄어듦
        without = subsetsum2(A, i - 1, S)         # 제외 case: S 는 그대로
        return with or without        # 두 case 중 하나만 True 여도 True return""")}
 <p>subsetsum1 과 하는 일은 같고, list 를 잘라 넘기는 대신 {hl('index i 하나만 줄여')} 넘긴다<br>→ 인자가 (i, S) 두 숫자라서 점화식 · DP table 로 옮길 수 있다.{fn('보충', '필기의 질문 "저번 코드랑 뭐가 다른지" 에 대한 답.')}</p>
 <p style="margin-top:3mm"><b>상태 공간 트리 (State-Space Tree)</b></p><figure>{FIG_SS2}<figcaption>subsetsum1 과 같은 방식이지만 뒤에서부터 (7 → 6 → 8) 보므로 tree 모양이 달라진다</figcaption></figure>'''),
 unit('점화식 → DP table', f'''<div class="eq">DP[{v('i')}][{v('s')}] = <span style="display:inline-block;text-align:center;vertical-align:top">DP[{v('i')} − 1][{v('s')} − A[{v('i')}]]<br><span style="font-size:.72em;color:var(--ink-2)">A[{v('i')}] 포함 case</span></span> or <span style="display:inline-block;text-align:center;vertical-align:top">DP[{v('i')} − 1][{v('s')}]<br><span style="font-size:.72em;color:var(--ink-2)">A[{v('i')}] 제외 case</span></span></div>
 <ul class="dot"><li>DP[{v('i')}][{v('s')}] = A[0] ~ A[{v('i')}] 로 {hl('합 s 를 만들 수 있으면 T')}, 없으면 F</li></ul>
 {DP_TABLE}
 <ul class="dot"><li>A = [8, 6, 7], S = 15{fn('보충', 's − A[i] 가 음수면 포함 case 는 없음 (F). s = 0 은 아무것도 포함하지 않으면 되므로 항상 T.')}</li>
 <li>table size = row {n_} × column ({v('S')} + 1)<br>cell 하나 = O(1){fn('보충', 'cell 하나를 채울 때 or 연산 한 번 (기본 연산).')}</li>
 <li>∴ {hl(f'{v("T")}({n_}) = O({n_}{v("S")})')}</li></ul>'''),
 unit('O(nS) 의 문제점', f'''<p>수행시간에 input 의 {hl('크기가 아니라 값')} ({v('S')}) 이 들어가면 비정상적으로 크게 유추될 수 있다 → 바람직하지 않음.{fn('보충', '이런 수행시간을 의사 다항 시간 (pseudo-polynomial time) 이라고 한다. S 를 나타내는 bit 수 log S 로 보면 S 는 그 지수이다.')}</p>
 <p>ex) {v('A')} = [1억, 5억, 1.5억, …, 7억] (10개), {v('S')} = 20억 → O({n_}{v('S')}) = O(10 × 20억)</p>'''),
 unit('subsetsum_sol(A, S) — solution 하나를 return', f'''{code('pseudocode', 'subsetsum_sol(A, S)', """
# subsetsum1 과 같은 방식 — True / False 대신 solution subset 하나를 return (없으면 None)
def subsetsum_sol(A, S):
    if S == 0:                   # 목표 합이 됐다면
        return []                # 빈 list 를 return → 아래 return [z] + result 에서 [z] 와 합쳐짐
    if S < 0 or len(A) == 0:     # 목표 합보다 넘쳤거나 남은 element 가 없음
        return None
    z = A[0]                     # 0번째와 나머지로 element 를 분할
    B = A[1:]
    result = subsetsum_sol(B, S - z)     # 포함 case 시도: z 를 포함하고 나머지로 S − z 를 만들어 봄
    if result is not None:               # 포함 case 성공이면
        return [z] + result              # z 를 앞에 붙여 return
    return subsetsum_sol(B, S)           # 실패면 제외 case: S 를 그대로""")}

 <p style="margin-top:3mm"><b>상태 공간 트리 (State-Space Tree)</b></p><figure>{FIG_SOL}<figcaption>아래 줄 = return 값. 포함 case 가 성공하면 제외 case 는 보지 않는다 (코드도 실제로 멈춤){fn('판서 정정', '필기의 result [Z] + result 는 return [z] + result (return 과 + 빠짐). 대문자 Z 는 element 하나라 소문자 z 로.')}</figcaption></figure>'''),
 unit('subsetsum_sol2(k) — solution 을 모두 출력', f'''<p>{X} = element 마다 포함 1, 제외 0<br>첫 call: <code>subsetsum_sol2(0)</code><br>ex) problem 의 example {v('A')} = [8, 6, 7, 5, 3, 10, 9] 이면 [1, 0, 1, 0, 0, 0, 0] = {{8, 7}}, [0, 0, 0, 1, 0, 1, 0] = {{5, 10}}</p>
 {code('pseudocode', 'subsetsum_sol2(k)', """
# 하나 찾고 멈추지 않고 모두 출력 — X 를 끝까지 (1 / 0) 다 정한 뒤 합을 확인
def subsetsum_sol2(k):
    if k == n:                       # 모든 element 를 거쳤다면
        current_sum = 0
        for i in range(n):           # 포함한 element 의 합
            if X[i] == 1:            # 포함이라면
                current_sum += A[i]
        if current_sum == S:         # 목표 합이 됐다면
            print(X)                 # 이 X 를 출력
        return                       # 돌아가서 다른 X 도 계속 찾음
    X[k] = 1                         # 포함 case: A[k] 를 포함
    subsetsum_sol2(k + 1)            # 다음 element 로 recursive call
    X[k] = 0                         # 제외 case: A[k] 를 제외
    subsetsum_sol2(k + 1)            # 다음 element 로 recursive call""")}
 <p style="margin-top:3mm"><b>상태 공간 트리 (State-Space Tree) — A = [8, 6, 7], S = 15</b></p><figure>{FIG_SOL2}<figcaption>branch 1 = 포함, 0 = 제외. 합 = 포함한 element 의 합<br>합은 leaf node 에서만 보므로 2<sup>3</sup> = 8 개 모두 확인{fn('판서 정정', '필기의 if i in range(n) 은 for, print X 는 print(X), k == n 일 때 return 이 빠져 있었다 (없으면 X[n] 을 건드림).')}</figcaption></figure>'''),
 unit('더 효율적으로 — sort + 가지치기', f'''<p>{v('A')} 를 {hl('ascending order 로 sort')}: [3, 5, 6, 7, 8, 9, 10]<br>3 ○, 5 ✕, 6 ○ 에서 7 을 포함하면 15 를 넘음 → ascending order 이므로 그 뒤도 볼 필요 없음.</p>
 {PRUNE_CODE}
 <p style="margin-top:3mm"><b>상태 공간 트리 (State-Space Tree) — sort 한 A = [6, 7, 8], S = 15</b></p><figure>{FIG_PRUNE}<figcaption>branch 1 = 포함, 0 = 제외. 합 = 지금까지 포함한 element 의 합<br>[1,1,1] 은 6 + 7 + 8 = 21 &gt; 15 라 호출하지 않고 바로 ✕ (가지치기) — 위 그림은 끝까지 호출한 뒤 합 21 을 보고 버림<br>그림의 상자 수는 같지만 recursive call 은 15 → 14 번</figcaption></figure>
 <ul class="dot"><li>recursive call 수 {hl('255 → 93')}{fn('보충', '판서에 없던 수치 — 코드로 세어 확인. 교체한 줄의 current_sum 은 원래 코드에서 k == n 일 때만 계산된다. 실제로는 지금까지의 합을 인자로 넘겨야 한다: def subsetsum_sol2(k, current_sum) … subsetsum_sol2(k + 1, current_sum + A[k]).')}</li></ul>'''),
]))

# 5 ──────────────────────────────
CH.append(('5', 'Backtracking 일반형 · 한계함수 · 상태 공간 트리', '12주차 1차시', [
 unit('Backtrack(k) — 일반형', f'''<p>일반적인 backtracking algorithm 은 이 틀을 따른다 (미로 · N-Queens · Subset Sum 등).<br>solution {x_(0)}, {x_(1)}, …, {x_(v('n') + ' − 1')} 를 앞에서부터 하나씩 정하고, 막히면 backtrack.<br>첫 call: <code>Backtrack(0)</code></p>
 {code('pseudocode', 'Backtrack(k)', """
# X[k] (k 번째 선택) 를 정하는 함수
def Backtrack(k):
    if k >= n:                                   # X 를 다 정했다면
        output solution                          # solution 이면 출력
        return
    for each possible candidate c for X[k]:     # X[k] 후보 c 를 하나씩 꺼내 반복
        if B(X[0], X[1], ..., X[k-1], c) == True:   # 한계함수 B 통과 (충돌 없음)
            X[k] = c                             # X[k] 로 정하고
            Backtrack(k + 1)                     # 다음 선택으로 recursive call""")}
 <dl class="def"><dt>candidate c</dt><dd>X[k] 자리에 올 수 있는 {hl('후보 값')} — problem 마다 다름<br>ex) N-Queens 는 column 0 ~ N − 1, Subset Sum 은 1 (포함) / 0 (제외){fn('판서 정정', 'condidate → candidate.')}</dd>
 <dt>한계함수 B<br><span style="font-weight:500;font-size:.85em">Bounding function</span></dt><dd>candidate c 를 골라도 {hl('조건과 충돌하지 않는지')} 확인하는 함수<br>True → 진행<br>False → 그 branch 는 보지 않음 (가지치기)</dd></dl>
 <p>for each possible candidate c for X[k] = 후보 c 를 하나씩 X[k] 에 넣어 보는 반복<br>ex) N-Queens 면 <code>for c in range(N):</code></p>'''),
 unit('예제별 X[k] · candidate c · 한계함수 B', f'''{table(['problem', 'X[k] 의 뜻', 'candidate c', '한계함수 B'], [
   ['N-Queens', 'row k 의 queen column', '0 ~ N − 1', '같은 column · diagonal 아님 (is_safe)'],
   ['Subset Sum', 'A[k] 포함 여부', '1 / 0', '지금까지 합 + A[k] ≤ S (가지치기)'],
   ['미로', 'k 번째 이동 방향', '↓ / →', '벽 · 미로 밖 아님'],
   ['0/1 Knapsack', 'item k 포함 여부', '1 / 0', 'size ≤ K, upper bound &gt; MP (7장)']], ['20%', '24%', '22%', '34%'])}
 <p>backtracking 은 모든 경우를 고려해서 비효율적이지만, {hl('B 를 잘 설계해 쓸데없는 branch 를 제외')}하면 시간을 크게 줄여 쓸 만한 algorithm 이 된다.{fn('확인 필요', 'N-Queens 의 B 를 판서에서 정확히 어떻게 적으셨는지 필기에 없다 ("못 들음").')}</p>'''),
 unit('상태 공간 트리 (State-Space Tree, SST)', f'''<p>recursive call tree 에서 node 하나 = 지금까지 정한 상태 = {hl('상태 (state)')}<br>이 tree 를 {hl('SST')} 라 부른다.{fn('주의', '용어를 외우라는 것이 아니라 지식으로 알려 주신 것 (교수님).')}</p>
'''),
]))

# 6 ──────────────────────────────
CH.append(('6', 'example 4 : Knapsack', '12주차 2차시', [
 unit('', f'''<dl class="def"><dt>problem</dt><dd>크기 {v('K')} 인 knapsack (배낭) 에 {hl('size 합이 K 를 넘지 않게')} item 을 골라 담아 {hl('profit 합을 maximize')}</dd>
 <dt>input</dt><dd>knapsack 크기 {v('K')}<br>item 별 size list {v('S')}<br>item 별 profit list {v('P')}</dd>
 <dt>output</dt><dd>담을 수 있는 profit 합의 maximum</dd>
 <dt>example</dt><dd>input: <span style="display:inline-block;vertical-align:top">{v('K')} = 16<br>{v('S')} = [2, 5, 10, 5]<br>{v('P')} = [40, 30, 50, 10]</span></dd></dl>
 {table(['condition', '내용'], [['1 (제약)', '선택한 item 의 size 합 ≤ K'], ['2 (목표)', '선택한 item 의 profit 합 maximum']], ['25%', '75%'])}'''),
 unit('두 종류', f'''{table(['', 'fractional knapsack', '0/1 knapsack'], [['뜻', 'item 을 쪼개 담을 수 있음 (일부만 넣어도 됨)', '포함 (1) 하거나 제외 (0), 쪼갤 수 없음'], ['method', 'greedy', 'backtracking']], ['16%', '42%', '42%'])}
 <p>{hl('fractional optimal solution 의 profit ≥ 0/1 optimal solution 의 profit')} (항상)<br>쪼개서 빈칸 없이 꽉꽉 채울 수 있기 때문.</p>'''),
 unit('fractional — 가성비 greedy', f'''<div class="figrow"><figure>{FIG_FR}</figure><div>
 <p>가성비 {v('P')} / {v('S')} = 20, 6, 5, 2{fn('참고', 'item 이 이미 가성비 순으로 나열되어 있다.')}<br>{hl('가성비 좋은 것부터 최대로 넣음')} = greedy strategy<br>fractional knapsack 에서는 이 strategy 가 optimal</p>
 {table(['item', '^size', '^profit', '^가성비', '^넣은 양', '^얻은 profit'], FR_ROWS + [('tot', ['total', '', '', '', '16', hl('115')])], ['16%', '13%', '15%', '16%', '20%', '20%'])}
 <p>greedy 단원이 아니라서 optimality 증명은 생략.</p></div></div>''', 'newpage'),
 unit('0/1 — 가성비 순서로는 optimal 이 아님', f'''<div class="figrow"><figure>{FIG_80}</figure><figure>{FIG_90}</figure></div>
 {table(['method', 'item', '^profit'], [('bad', ['가성비 순 (greedy)', '2 (40), 5 (30), 5 (10) → 빈칸 4' + fn('참고', '세 번째로 가성비 좋은 10 (50) 은 넣으면 16 을 넘쳐서 건너뜀.'), '80']), ['optimal', '2 (40), 10 (50)', hl('90')]], ['30%', '52%', '18%'])}
 <p>가성비 순서로 넣는 strategy 가 틀린다 → 0/1 은 {hl('backtracking')}</p>'''),
]))

# 7 ──────────────────────────────
ks_rows = [   # MP 열 = 그 step 이 끝난 뒤 MP
   ['1', '[1]', '15 + 8 (item 1 을 남은 2 만큼) = 23', '23 &gt; MP → 진행', '0'],
   ('bad', ['2', '[1,1]', 'size 3 + 4 = 7 &gt; K', '(1) 넘침 → ✕', '0']),
   ['3', '[1,0]', '15 + 6 (item 2 를 남은 2 만큼) = 21', '21 &gt; MP → 진행', '0'],
   ('sel', ['4', '[1,0,1]', '15 + 6 = 21 (leaf)', 'solution → MP 갱신', hl('21')]),
   ('bad', ['5', '[1,0,0]', '15 + 0 (남은 item 없음) = 15', '15 ≤ MP → (2) ✕', '21']),
   ('bad', ['6', '[0]', '0 + 19 (item 1 전부 16 + item 2 절반 3) = 19', '19 ≤ MP → (3) ✕', '21'])]
CH.append(('7', 'example 4 : 0/1 Knapsack backtracking', '12주차 2차시 ~ 13주차 1차시', [
 unit('', f'''<dl class="def"><dt>example</dt><dd>input: <span style="display:inline-block;vertical-align:top">{v('P')} = [15, 16, 6]<br>{v('S')} = [3, 4, 2]<br>{v('K')} = 5</span><br>가성비 5, 4, 3{fn('참고', '가성비 내림차순 (큰 것부터) 으로 sort 되어 있어야 한다. sort 되어 있지 않으면 먼저 sort. upper bound (fractional) 을 가성비 큰 것부터 채워서 구하기 때문.')}</dd>
 <dt>solution 형태</dt><dd>{X} = [_, _, _] → 2<sup>3</sup> = 8가지</dd></dl>'''),
 unit('상태 공간 트리 (SST) 와 node v · p(v) · s(v)', f'''<p>{X} = [ ] 에서 시작, 왼쪽 branch {x_(v('i'))} = 1 (포함), 오른쪽 branch {x_(v('i'))} = 0 (제외)</p>
 <figure>{FIG_KFULL}<figcaption>가지치기 전 SST 전체. node = 지금까지 정한 X, 아래 줄 = p(v) · s(v)<br>노랑 = v 예시 [1]: X[0] = 1 을 정함 → p(v) = 15, s(v) = 3</figcaption></figure>
 <dl class="def"><dt>node v</dt><dd>SST 의 node 하나 = {x_(0)} ~ {x_(v('i') + ' − 1')} 까지 정한 상태</dd>
 <dt>p(v)</dt><dd>v 까지 포함한 item 의 profit 합</dd>
 <dt>s(v)</dt><dd>v 까지 포함한 item 의 size 합</dd></dl>
'''),
 unit('', f'''<p><b>node v 일반화</b></p><figure>{FIG_V}<figcaption>큰 삼각형 = SST 전체, 회색 삼각형 = v 의 child 아래 subtree (leaf 까지)</figcaption></figure>''', 'newpage'),
 unit('한계함수 — MP 와 두 branch 의 upper bound', f'''<dl class="def"><dt>MP</dt><dd>maximum current profit — {hl('지금까지 찾은 solution 중 가장 큰 profit')}</dd>
 <dt>upper bound</dt><dd>그 branch 에서 얻을 수 있는 profit 의 maximum<br>= 남은 size 를 {hl('fractional 로 채운 값')} (0/1 ≤ fractional 이므로)</dd></dl>
 {table(['', '왼쪽 branch X[i] = 1', '오른쪽 branch X[i] = 0'], [['남은 size', 'K − s(v) − S[i]', 'K − s(v)'], ['upper bound', 'p(v) + P[i] + fractional(i + 1, K − s(v) − S[i])', 'p(v) + fractional(i + 1, K − s(v))'], ['방문 안 함', 'upper bound ≤ MP', 'upper bound ≤ MP']], ['18%', '41%', '41%'])}
 <p style="margin-top:3mm"><b>가지치기 (pruning) 하는 3가지 경우</b></p>
 {table(['^No.', '가지치기하는 branch', '이유'], [
   ['(1)', '이미 넘쳐서 들어갈 수 없는 branch', 'size 합 &gt; K → solution 이 될 수 없음'],
   ['(2)', '포함해도 되는데 굳이 제외하는 branch (upper bound ≤ MP)', '남은 item 이 없어 더 얻을 profit 이 없음 → 지금 profit 으로는 MP 를 못 넘음' + fn('보충', '(2) 와 (3) 은 같은 식 (오른쪽 upper bound ≤ MP). (2) 는 남은 item 이 없어 fractional 부분이 0 인 경우.')],
   ['(3)', hl('fractional upper bound ≤ MP'), '남은 부분을 쪼개서 꽉 채워도 (가장 좋은 경우) MP 를 못 넘으면, 0/1 로는 더더욱 못 넘음']], ['9%', '33%', '58%'])}'''),
 unit('동작', f'''<p>input: {v('P')} = [15, 16, 6], {v('S')} = [3, 4, 2], {v('K')} = 5 (item 0, 1, 2)</p><figure>{FIG_KSST}<figcaption>✕ = 가지치기한 branch (아래 줄 = 이유)<br>branch 1 = 포함 · 0 = 제외</figcaption></figure>
 {table(['^step', 'node', 'upper bound (지금 profit + 남은 size 를 fractional 로)', '판단', '^MP'], ks_rows, ['8%', '12%', '46%', '24%', '10%'])}
 <ul class="dot"><li>결과 {hl('MP = 21, X = [1, 0, 1]')}{fn('확인 필요', '판서는 [1] 에서 MP 를 15 (지금 profit) 로 갱신했고, 아래 update_best 코드는 leaf · 꽉 찼을 때만 갱신한다 (그 경우 [1] 에서 MP = 0). 이 example 에서는 판단과 결과가 같다.')}</li></ul>'''),
 unit('frac_knapsack(i, size) — fractional upper bound B', f'''<p>B = item i ~ n − 1 을 남은 size 에 fractional 로 꽉 채웠을 때의 profit<br>= 앞으로 더 얻을 수 있는 profit 의 {hl('upper bound')}</p>
 <p>S[j] = size<br>P[j] = profit<br>n = item 수<br>size = 남은 size</p>{code('python', 'frac_knapsack(i, size)', """
# item i ~ n-1 을 남은 size 에 쪼개서 꽉 채울 때의 profit (upper bound 계산용)
def frac_knapsack(i, size):
    B = 0
    items = sorted(range(i, n), key=lambda j: P[j] / S[j], reverse=True)
    # item i ~ n-1 을 가성비 (P[j] / S[j]) 큰 순서로 정렬 = descending order
    for j in items:                   # 가성비 큰 item 부터 하나씩
        if size == 0:                 # 남은 size 가 없다면
            break
        if S[j] <= size:              # item j 가 통째로 들어가면
            B += P[j]                 # 전부 포함
            size -= S[j]
        else:                         # 넘치면 남은 size 만큼만 잘라서 포함
            B += P[j] * (size / S[j])
            size = 0
    return B""")}
 <ul class="dot"><li><code>sorted(range(i, n), …)</code>: item 번호 i ~ n − 1 을 정렬한 list</li>
 <li><code>key=lambda j: P[j] / S[j]</code>: 정렬할 때 비교할 값 = item j 의 가성비<br>(lambda = 이름 없는 짧은 함수. j 를 받아 P[j] / S[j] 를 return)</li>
 <li><code>reverse=True</code>: 큰 것부터 (descending order). 없으면 작은 것부터 (ascending order)</li>
 <li>ex) i = 1 이면 item 1, 2 의 가성비 4, 3 → items = [1, 2]</li></ul>'''),
 unit('knapsack(i, size, profit) · update_best(profit)', f'''<ul class="dot"><li><b>knapsack(i, size, profit)</b>: X[i] 를 정함. size = 남은 size (K − s(v)), profit = 지금 profit p(v)</li>
 <li><b>update_best(profit)</b>: 더 좋은 solution 이면 MP 갱신</li>
 <li>첫 call: <code>knapsack(0, K, 0)</code> → 끝나면 MP, best_X 가 답</li></ul>{code('python', 'knapsack(i, size, profit) · update_best(profit)', """
# 일반형 Backtrack(k) 에 upper bound 가지치기를 더한 것
def knapsack(i, size, profit):
    if i >= n or size == 0:           # 모든 item 을 거쳤거나 꽉 찼다면
        update_best(profit)           # MP 갱신 시도
        return
    if S[i] <= size:                  # 포함 case: item i 가 들어갈 때만
        B = frac_knapsack(i + 1, size - S[i])
        if profit + P[i] + B > MP:    # upper bound > MP 일 때만 내려감
            X[i] = 1
            knapsack(i + 1, size - S[i], profit + P[i])
            X[i] = 0
    B = frac_knapsack(i + 1, size)    # 제외 case: if 밖 → 항상 검사
    if profit + B > MP:               # upper bound > MP 일 때만 내려감
        X[i] = 0
        knapsack(i + 1, size, profit)

def update_best(profit):
    if profit > MP:                   # 지금까지보다 좋으면
        MP = profit                   # MP 갱신
        best_X = X                    # 그때의 X 저장 (실제로는 X.copy())""")}
 {table(['가지치기 3가지', '코드에서'], [['(1) 넘침', '<code>if S[i] &lt;= size:</code> 가 False → 포함 case 안 봄'], ['(2) · (3) upper bound ≤ MP', '<code>if profit + (P[i] +) B &gt; MP:</code> 가 False → 그 branch 안 봄']], ['32%', '68%'])}
 <ul class="dot"><li>{hl('제외 case (X[i] = 0) 는 if 밖')} — 넘쳐서 포함할 수 없어도 제외 branch 는 항상 검사한다{fn('판서 정정', '필기에서 X[i] = 0 부분이 if S[i] <= size 안쪽에 들여써져 있었다 → 그러면 넘칠 때 제외 branch 까지 사라져 이 example 답이 21 이 아니라 6 이 된다 (코드로 확인). if 밖이어야 한다. 그 밖에 Trure → True, uupdate_best · proffit → update_best · profit.')}{fn('보충', 'best_X = X 는 같은 list 를 가리켜 나중에 바뀐다 → X.copy() (교수님: pseudocode 라 신경 쓰지 않아도 됨). 실제 python 에서는 global MP, best_X 와 시작 전 X = [0] * n, MP = 0 이 필요.')}</li></ul>'''),
]))

build(OUT, title='Backtracking 개념노트', run='알고리즘 - 개념노트 - Backtracking',
      kick='알고리즘 · 윤지현 교수님 · 11주차 1차시 ~ 13주차 1차시', h1='Backtracking', h1_en='백트래킹',
      chapters=CH, pdf='backtracking.pdf', pre_page=('용어 표기', glossary([
        ('기본', [('backtracking', '백트래킹'), ('backtrack', '되돌아가다'), ('method', '방법'), ('algorithm', '알고리즘'), ('approach · feature', '방식 · 특징'), ('choice', '선택'), ('rule', '규칙'), ('total', '합계')]),
        ('문제 · 답', [('problem', '문제'), ('example', '예시 · 예제'), ('input · output', '입력 · 출력'), ('solution', '해'), ('optimal', '최적'), ('optimality', '최적성'), ('candidate', '후보'), ('condition', '조건'), ('minimum · maximum', '최소 · 최대'), ('maximize', '최대화'), ('judgment', '판단')]),
        ('진행', [('recursive call', '재귀 호출'), ('call · return', '호출 · 반환'), ('step', '단계'), ('sort', '정렬'), ('ascending order', '오름차순'), ('index', '인덱스'), ('pseudocode', '의사코드')]),
        ('자료구조', [('tree', '트리'), ('node', '노드'), ('root', '루트'), ('leaf', '리프'), ('branch', '가지'), ('child', '자식'), ('subtree', '서브트리'), ('set · subset', '집합 · 부분집합'), ('element', '원소'), ('list', '리스트'), ('table', '표 (DP 테이블)')]),
        ('예제', [('upper bound · lower bound', '상한 · 하한'), ('path', '경로'), ('row · column', '행 · 열'), ('diagonal', '대각선'), ('queen', '퀸'), ('knapsack', '배낭'), ('item', '물건'), ('size', '크기 (무게)'), ('profit', '가치'), ('fractional', '쪼갤 수 있는'), ('MP (maximum current profit)', '지금까지 찾은 최대 가치')]),
        ('다른 기법', [('Divide and Conquer (DC)', '분할 정복'), ('Dynamic Programming (DP)', '동적 계획법'), ('Greedy Method', '그리디 방법')])],
        note='한계함수 (bounding function) · 상태 공간 트리 (State-Space Tree, SST) 는 수업에서 한글로 쓴 용어라 본문에서도 한글로 씁니다.')))
print('ok', OUT, len(FN), 'notes')
