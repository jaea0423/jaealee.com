# 백트래킹 문제지 공통 — 쪽 틀 (page) · 계산 도우미 · 상태 공간 트리 그림
# 모든 계산 값은 여기 함수로 구해서 넣고 assert 로 확인한다.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gx_core import *
from terms import annotate

OUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def Bk(a, *alt): return {'a': a, 'alt': list(alt)} if alt else {'a': a}
def sub(x, i): return f'{x}<sub>{i}</sub>'
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def pre(s): return '<pre>' + esc(s.strip('\n')) + '</pre>'
def ctab(head, rows):  # 문제 안에 넣는 작은 표 (주어진 값)
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows)
    return f'<table class="given" style="border-collapse:collapse;margin:6px 0;font-size:inherit"><tr>{h}</tr>{b}</table>'.replace('<th>', '<th style="border:1px solid #999;padding:2px 7px">').replace('<td>', '<td style="border:1px solid #999;padding:2px 7px;text-align:center">')

# 출처
def page(slug, title, level, scope, exam, written='2026년 11월 19일 작성'):
    assert sum(q['pts'] for q in exam) == 100, (slug, sum(q['pts'] for q in exam))
    exam = [annotate(dict(q)) for q in exam]   # 용어 병기: 한글(English)
    for q in exam:
        if 'rubric' in q: assert sum(r[1] for r in q['rubric']) == q['pts'], (slug, q['q'][:40])
        if q['type'] == 'table': assert all(len(r) == len(q['head']) for r in q['rows']), (slug, q['q'][:40])
    meta = dict(org='Kangwon National University CSE', subject='알고리즘', title=title, written=written,
                slug=f'algorithm-{slug}', lectureBase='../lecture', level=level, mcMax=1, scope=scope)
    body = ',\n\n'.join(json.dumps(q, ensure_ascii=False) for q in exam)
    html = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>알고리즘 {title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nanum+Myeongjo:wght@400;700;800&family=Nanum+Gothic:wght@400;700;800&family=Nanum+Gothic+Coding&family=Nanum+Pen+Script&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../exam-engine/exam.css">
<style>:root{{ --subject:#4F46E5; }}  /* 과목 색 — 이 한 줄만 과목마다 다르다 */</style>
<script src="../../exam-engine/exam.js"></script>
</head>
<body>
<div id="engineMissing" style="max-width:560px;margin:60px auto;padding:18px 20px;border:1.5px solid #141414;background:#fff;font:14px/1.7 sans-serif">
시험지 엔진을 불러오지 못했습니다.<br>이 파일은 <b>drive/exam-engine/exam.css · exam.js</b> 와 함께 있어야 열립니다.
(<code>drive/algorithm/exam/{slug}.html</code> 위치에서 열어 주세요.)</div>
<script>
/* ════════ 시험지 정보 ════════ */
const META = {json.dumps(meta, ensure_ascii=False, indent=2)};

/* ════════ 문항 ════════
   type  : mc 객관식 · ox O/X · short 단답 · table 표 빈칸 · line 코드 줄 고르기 · essay 서술
   생성  : exam/gen/gen_bt_exam.py — 계산 값은 bt_common.py 에서 assert 로 검증
   채점  : 엔진은 채점하지 않음. 문항마다 「정답 · 해설」을 펼쳐 스스로 확인 — rubric 은 [기준, 점수] (부분 점수) */
const EXAM = [
{body}
];
</script>
</body>
</html>
'''
    open(f'{OUT}/{slug}.html', 'w').write(html)
    print('ok', slug, len(exam), '문항')

def ox_order(items, key):
    """OX 문장 순서를 섞는다 (문제지마다 고정) — 같은 답이 4개 이상 이어지지 않게, O · X 비율이 한쪽으로 쏠리지 않았는지 확인"""
    import random, hashlib
    v = [b for _, b, _ in items]
    if len(v) >= 5: assert 0.3 <= sum(v) / len(v) <= 0.67, ('OX 치우침', key, sum(v), len(v))
    rnd = random.Random(int(hashlib.md5(key.encode()).hexdigest(), 16))
    for _ in range(500):
        x = items[:]; rnd.shuffle(x); s = ''.join('O' if b else 'X' for _, b, _ in x)
        bad = ('OOOO', 'XXXX', 'OXOXO', 'XOXOX')                     # 같은 답 4연속 · 번갈아 5개는 규칙처럼 보임
        if not any(b in s for b in bad) and not s.startswith('OOO') and not s.startswith('XXX'): return x
    return x
def OX(unit, pts, q, items, s):
    KOR = 'ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊ'
    items = ox_order(items, unit + q)
    import re as _re   # 그림 · 코드가 붙은 머리글은 <p> 밖에 둔다 (<p> 안에 <svg> · <pre> 를 넣지 않음)
    m = _re.search(r'<(svg|pre|figure|div)', q); text, extra = (q[:m.start()], q[m.start():]) if m else (q, '')
    return dict(type='ox', lv='기초', unit=unit, pts=pts, q=f'<p>{text.strip()} 각 문장이 맞으면 O, 틀리면 X 를 고르시오.</p>{extra}', items=[[a, b] for a, b, _ in items],
                exp='<br>'.join(f'<b>{KOR[i]} ({"O" if b else "X"})</b> {e}' for i, (_, b, e) in enumerate(items)), src=s)

# ═════════ 백트래킹 계산 도우미 ═════════
from itertools import combinations
from fractions import Fraction as Fr
YEL, RED = '#FFD84D', '#C0341D'
def maze_sst(G, order=((1, 0, '↓'), (0, 1, '→'))):
    """find_way 순서. 첫 해에서 멈춤 — 그 뒤 남은 branch 는 todo (상자 없이 선만). 노드 = [라벨, 가지, 상태, 자식]"""
    n = len(G); found = [False]; path = []
    def go(x, y, lab, trail):
        nd = [f'({x},{y})', lab, 'ok', []]
        if not (0 <= x < n and 0 <= y < n) or G[x][y] == '1': nd[2] = 'x'; return nd
        if (x, y) == (n - 1, n - 1): nd[2] = 'ans'; found[0] = True; path[:] = trail + [(x, y)]; return nd
        for dx, dy, l in order:
            nd[3].append(['', l, 'todo', []] if found[0] else go(x + dx, y + dy, l, trail + [(x, y)]))
        return nd
    return go(0, 0, '', []), path
def queens_sst(n, first_only=True, prefix=()):
    """nqueens 순서 (0 열부터). is_safe 실패 = x. first_only 면 첫 해 뒤는 todo, 아니면 끝까지 (해 여러 개)"""
    found = [None]; sols = []
    def ok(X):
        k = len(X) - 1
        return all(X[i] != X[k] and abs(X[i] - X[k]) != k - i for i in range(k))
    def go(X, lab):
        nd = ['[' + ','.join(map(str, X)) + ']' if X else '[ ]', lab, 'ok', []]
        if X and not ok(X): nd[2] = 'x'; return nd
        if len(X) == n:
            nd[2] = 'ans'; sols.append(X)
            if found[0] is None: found[0] = X
            return nd
        for c in range(n):
            nd[3].append(['', f'{c}', 'todo', []] if (first_only and found[0]) else go(X + [c], f'{c}'))
        return nd
    t = go(list(prefix), '')
    return (t, found[0]) if first_only else (t, sols)
def count(nd, st): return (nd[2] == st) + sum(count(c, st) for c in nd[3])
def ss_sst(A, S):
    """subsetsum1 순서 (포함 먼저), 첫 True 에서 멈춤 (남은 branch 는 todo). 노드 = 남은 S, 가지 = ○ 포함 / ✕ 제외"""
    found = [False]
    def go(i, s, lab):
        nd = [f'S = {s}'.replace('-', '−'), lab, 'ok', []]
        if s == 0: nd[2] = 'ans'; found[0] = True; return nd
        if s < 0 or i == len(A): nd[2] = 'x'; return nd
        for take in (1, 0):
            lab2 = '○' if take else '✕'
            nd[3].append(['', lab2, 'todo', []] if found[0] else go(i + 1, s - A[i] if take else s, lab2))
        return nd
    return go(0, S, '')
def subsets(A, S): return [list(c) for r in range(1, len(A) + 1) for c in combinations(A, r) if sum(c) == S]
def sol_first(A, S):
    if S == 0: return []
    if S < 0 or not A: return None
    r = sol_first(A[1:], S - A[0])
    return [A[0]] + r if r is not None else sol_first(A[1:], S)
def sol2_all(A, S):
    out = []; n = len(A); X = [0] * n
    def go(k):
        if k == n:
            if sum(a for a, x in zip(A, X) if x) == S: out.append(X[:])
            return
        X[k] = 1; go(k + 1); X[k] = 0; go(k + 1)
    go(0); return out
def calls(A, S, prune):
    c = [0]; n = len(A)
    def go(k, cs):
        c[0] += 1
        if k == n: return
        if (not prune) or cs + A[k] <= S: go(k + 1, cs + A[k])
        go(k + 1, cs)
    go(0, 0); return c[0]
def frac(P, S, i, size):
    B = Fr(0)
    for j in sorted(range(i, len(P)), key=lambda j: -Fr(P[j], S[j])):
        if size == 0: break
        if S[j] <= size: B += P[j]; size -= S[j]
        else: B += Fr(P[j]) * size / S[j]; size = 0
    return B
def F_(x): return str(x) if Fr(x).denominator == 1 else f'{Fr(x).numerator}/{Fr(x).denominator}'
def knap_bt(P, S, K, mp_mode='leaf'):
    """교수님 코드 (자식 방문 전에 검사). mp_mode='leaf' 잎 · 꽉 참에서만, 'node' 방문하는 모든 노드에서 MP 갱신 (판서)"""
    n = len(P); st = {'MP': 0, 'best': None}; steps = []; visited = []; cut = []
    def kn(i, size, profit, X):
        visited.append(tuple(X))
        if mp_mode == 'node' and profit > st['MP']: st['MP'] = profit; st['best'] = X + [0] * (n - len(X))
        if i >= n or size == 0:
            if profit > st['MP']: st['MP'] = profit; st['best'] = X + [0] * (n - len(X))
            return
        if S[i] <= size:
            b = profit + P[i] + frac(P, S, i + 1, size - S[i])
            steps.append((tuple(X), 1, b, st['MP'], b > st['MP']))
            if b > st['MP']: kn(i + 1, size - S[i], profit + P[i], X + [1])
            else: cut.append((tuple(X + [1]), 'bound', b))
        else:
            steps.append((tuple(X), 1, None, st['MP'], False)); cut.append((tuple(X + [1]), 'over', None))
        b = profit + frac(P, S, i + 1, size)
        steps.append((tuple(X), 0, b, st['MP'], b > st['MP']))
        if b > st['MP']: kn(i + 1, size, profit, X + [0])
        else: cut.append((tuple(X + [0]), 'bound', b))
    kn(0, K, 0, []); return st['MP'], st['best'], steps, visited, cut
def knap_opt(P, S, K):
    return max(sum(P[i] for i in c) for r in range(len(P) + 1) for c in combinations(range(len(P)), r) if sum(S[i] for i in c) <= K)
def xs(X): return '[' + ', '.join(map(str, X)) + ']'

# ── 상태 공간 트리 그림 (과제 4 형식: 상자 node · ✕ 실패 · 노랑 + 동그라미 정답 · 탐색 안 한 branch 는 선만) — 개념노트와 같은 그림
def sst_svg(root, W=680, DY=70, title='', levels=None, backtrack=False, fs=13, bh=28, todo_w=1, goal_note='', bt_label=True):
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
    o = [f'<svg viewBox="0 0 {W} {Hh}" style="width:100%;max-width:{W}px;height:auto;display:block;margin:8px 0" role="img"><title>{title}</title><defs><marker id="bta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9" fill="none" stroke="#000" stroke-width="1.6"/></marker></defs>']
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
    for nd in allnodes(root):   # 탐색 안 한 branch 끝의 흰 상자를 먼저 그림 (옆 상자를 가리지 않게)
        if nd[2] == 'todo':
            tw_ = min(40, DX * todo_w - 4); o.append(f'<rect x="{X_(nd) - tw_ / 2}" y="{Y_(nd)}" width="{tw_}" height="{bh2}" fill="#fff"/>')
    for nd in allnodes(root):
        x, y = X_(nd), Y_(nd); bw = bw_(nd)
        if nd[2] == 'todo': continue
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

def tree_svg(root, title, bw=74, bh=30, DX=None, DY=70, W=None):
    pos = {}; cnt = [0]
    def lay(nd, d):
        if not nd[3]: x = cnt[0]; cnt[0] += 1
        else: xs_ = [lay(c, d + 1) for c in nd[3]]; x = (xs_[0] + xs_[-1]) / 2
        pos[id(nd)] = (x, d); return x
    lay(root, 0); depth = max(d for _, d in pos.values())
    DX = DX or max(bw + 10, 60); W = cnt[0] * DX + 20; Hh = (depth + 1) * DY + 10
    X_ = lambda nd: 10 + pos[id(nd)][0] * DX + DX / 2; Y_ = lambda nd: 8 + pos[id(nd)][1] * DY
    o = [f'<svg viewBox="0 0 {W} {Hh}" style="width:100%;max-width:{min(W, 900)}px;height:auto;display:block;margin:8px 0" role="img"><title>{title}</title>']
    def edges(nd):
        for c in nd[3]:
            o.append(f'<line x1="{X_(nd)}" y1="{Y_(nd) + bh}" x2="{X_(c)}" y2="{Y_(c)}" stroke="#141414" stroke-width="1.4"/>')
            mx, my = .3 * X_(nd) + .7 * X_(c), .3 * (Y_(nd) + bh) + .7 * Y_(c); r = X_(c) >= X_(nd)
            o.append(f'<text x="{mx + (6 if r else -6)}" y="{my}" font-size="13" font-weight="700" text-anchor="{"start" if r else "end"}">{c[1]}</text>')
            edges(c)
    edges(root)
    def nodes(nd):
        x, y = X_(nd), Y_(nd); s = nd[2]
        fill = YEL if s == 'ans' else ('#FBE3DC' if s == 'x' else '#fff'); stroke = RED if s == 'x' else '#141414'
        o.append(f'<rect x="{x - bw / 2}" y="{y}" width="{bw}" height="{bh}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        o.append(f'<text x="{x}" y="{y + bh / 2 + 5}" font-size="13.5" font-weight="800" text-anchor="middle" fill="{RED if s == "x" else "#141414"}">{nd[0]}{" X" if s == "x" else (" O" if s == "ans" else "")}</text>')
        for c in nd[3]: nodes(c)
    nodes(root); o.append('</svg>'); return ''.join(o)
def maze_html(G):
    n = len(G); C = 26
    cells = ''.join(f'<rect x="{2 + y * C}" y="{2 + x * C}" width="{C}" height="{C}" fill="{"#555" if G[x][y] == "1" else "#fff"}" stroke="#141414"/>' for x in range(n) for y in range(n))
    return f'<svg viewBox="0 0 {n * C + 4} {n * C + 4}" style="width:{n * 30}px;height:auto;display:block;margin:6px 0" role="img"><title>미로</title>{cells}</svg>'
def tree_text(nd, depth=0):
    """트리를 들여쓰기 목록으로 (좁은 칸에서도 읽히게)"""
    mark = ' X' if nd[2] == 'x' else (' O (정답)' if nd[2] == 'ans' else '')
    line = '    ' * depth + (f'─{nd[1]}→ ' if nd[1] else '') + nd[0] + mark
    return [line] + [l for c in nd[3] for l in tree_text(c, depth + 1)]

# ── 0/1 knapsack: 추적 표 · 상태 공간 트리를 실행 결과에서 그대로 만든다 (손으로 적지 않음) ──
def xl(X): return '[' + ', '.join(map(str, X)) + ']' if X else '[ ]'
def knap_rows(P, S, K, var='X', mp='MP'):
    """수업 코드 순서대로: [가지, 상한 또는 넘침, 감 / 안 감] — 정답 칸은 Bk"""
    rows = []
    for (X, take, b, mpv, go) in knap_bt(P, S, K)[2]:
        lab = f'{xl(X)} → {var}[{len(X)}] = {take}'
        rows.append([lab, Bk('넘침', '무게 초과', '넘친다') if b is None else Bk(F_(b)), Bk('감' if go else '안 감')])
    return rows
def knap_tree(P, S, K):
    """수업 코드가 방문 · 가지치기한 node 로 만든 SST. 아래 줄 = p · s 또는 가지치기 이유 (넘침 / 상한 ≤ MP)"""
    n = len(P); st = {'MP': 0, 'best': None}
    def lab(X): return '[' + ','.join(map(str, X)) + ']' if X else '[ ]'
    def kn(i, size, profit, X, e):
        nd = [lab(X), e, 'ok', [], f'p {profit} · s {K - size}']
        if i >= n or size == 0:
            if profit > st['MP']: st['MP'] = profit; st['best'] = nd
            return nd
        if S[i] <= size:
            b = profit + P[i] + frac(P, S, i + 1, size - S[i])
            if b > st['MP']: nd[3].append(kn(i + 1, size - S[i], profit + P[i], X + [1], '1'))
            else: nd[3].append([lab(X + [1]), '1', 'x', [], f'{F_(b)} ≤ {st["MP"]}'])
        else: nd[3].append([lab(X + [1]), '1', 'x', [], '넘침'])
        b = profit + frac(P, S, i + 1, size)
        if b > st['MP']: nd[3].append(kn(i + 1, size, profit, X + [0], '0'))
        else: nd[3].append([lab(X + [0]), '0', 'x', [], f'{F_(b)} ≤ {st["MP"]}'])
        return nd
    t = kn(0, K, 0, [], '')
    st['best'][2] = 'ans'
    return t, st['MP']

# ═════════ 문제에 그대로 넣는 코드 · 정의 (문제만 보고 풀 수 있게) ═════════
KN_CODE = '''
def knapsack(i, size, profit):
    if i >= n or size == 0:
        update_best(profit); return
    if S[i] <= size:
        B = frac_knapsack(i + 1, size - S[i])
        if profit + P[i] + B > MP:
            X[i] = 1; knapsack(i + 1, size - S[i], profit + P[i]); X[i] = 0
    B = frac_knapsack(i + 1, size)
    if profit + B > MP:
        X[i] = 0; knapsack(i + 1, size, profit)'''
KN_NOTE = '<p>frac_knapsack(i, r) = 아이템 i ~ n − 1 을 남은 용량 r 에 쪼개 넣을 수 있다고 할 때의 최대 가치 (상한). update_best(p) = p &gt; MP 이면 MP = p 로 바꾸고 그때의 X 를 저장. 첫 호출은 knapsack(0, K, 0), 시작할 때 MP = 0.</p>'
NQ_CODE = '''
def nqueens(k):
    if k == N:
        print(X)
        return
    for c in range(N):
        if is_safe(k, c):
            X[k] = c
            nqueens(k + 1)'''
SAFE_DEF = 'is_safe(k, c) = k 행 c 열에 퀸을 놓아도 0 ~ k − 1 행의 퀸과 같은 열 · 같은 대각선에 있지 않으면 True'
SS_CODE = '''
def sol(k, cur):
    if k == n:
        if cur == T:
            print(X)
        return
    if cur + arr[k] <= T:
        X[k] = 1; sol(k + 1, cur + arr[k])
    X[k] = 0; sol(k + 1, cur)'''
SOL2_CODE = '''
def subsetsum_sol2(k):
    if k == n:
        if sum(A[i] for i in range(n) if X[i] == 1) == S:
            print(X)
        return
    X[k] = 1
    subsetsum_sol2(k + 1)
    X[k] = 0
    subsetsum_sol2(k + 1)'''
SOLA_CODE = '''
def subsetsum_sol(A, S):
    if S == 0:
        return []
    if S < 0 or len(A) == 0:
        return None
    z = A[0]
    B = A[1:]
    result = subsetsum_sol(B, S - z)
    if result is not None:
        return [z] + result
    return subsetsum_sol(B, S)'''
