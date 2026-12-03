# 판서 그림: F 와 V − F, 그 사이 간선 (노드 이름은 판서에 없음 → 그림에만 위치로 둠)
BN = {'f1': (300, 178), 'f2': (330, 302), 'f3': (340, 455), 'f4': (100, 290), 'f5': (115, 440),
      'x1': (770, 120), 'x2': (755, 292), 'x3': (995, 215), 'x4': (1165, 205), 'x5': (850, 465), 'x6': (1105, 400)}
BCUT = [('f1', 'x1', 4), ('f1', 'x2', 3), ('f2', 'x1', 5), ('f2', 'x2', 2), ('f3', 'x2', 5), ('f3', 'x5', 3)]
BIN = [('x1', 'x2', 3), ('x2', 'x3', 4), ('x1', 'x3', None), ('x3', 'x4', None), ('x3', 'x5', '…'), ('x3', 'x6', '…'), ('x4', 'x6', None)]
FPATH0 = 'M200 60 C 60 80, 20 250, 40 430 C 60 560, 180 610, 330 600 C 460 590, 470 470, 440 330 C 420 180, 470 70, 330 55 Z'
FPATH1 = 'M200 60 C 60 80, 20 250, 40 430 C 60 560, 180 610, 330 600 C 460 590, 470 470, 455 395 C 560 370, 830 390, 822 292 C 815 205, 600 225, 452 255 C 430 180, 470 70, 330 55 Z'   # B 까지 감싼 F
def board_fig(show_cut=True, hi_min=False, fpath=None):
    o = ['<svg width="100%" viewBox="0 0 1280 740" role="img" style="display:block;max-width:660px;margin:0 auto"><title>F 와 V − F 사이의 간선</title>',
         '<path d="M700 50 C 900 20, 1150 60, 1230 160 C 1290 300, 1230 500, 1080 540 C 920 570, 760 560, 720 420 C 690 300, 640 90, 700 50 Z" fill="#FEF3C7" fill-opacity=".35" stroke="#9CA3AF" stroke-width="3" stroke-dasharray="3 6"/>',
         f'<path d="{fpath or FPATH0}" fill="#DBEAFE" fill-opacity=".75" stroke="var(--ink)" stroke-width="3"/>',
         '<text x="270" y="690" font-size="56" font-weight="700" text-anchor="middle" fill="var(--ink)">F</text>',
         '<text x="1060" y="630" font-size="48" font-weight="700" text-anchor="middle" fill="var(--ink-2)">V − F</text>']
    mn = min(w for *_, w in BCUT)
    for a, b, w in BIN:
        (x1, y1), (x2, y2) = BN[a], BN[b]
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="var(--ink-2)" stroke-width="3"/>')
        if w is not None:
            o.append(f'<text x="{(x1+x2)/2+18}" y="{(y1+y2)/2-6}" font-size="38" fill="var(--ink-2)">{w}</text>')
    for a, b, w in BCUT:
        (x1, y1), (x2, y2) = BN[a], BN[b]
        is_min = hi_min and w == mn
        col = '#16A34A' if is_min else ('#DC2626' if show_cut else 'var(--ink)')
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{7 if is_min else 3.5}"/>')
    # 가중치 글자는 판서 위치 근처에
    for (x, y, t) in [(550, 135, '4'), (690, 195, '5'), (700, 262, '3'), (560, 335, '2'), (670, 405, '5'), (610, 535, '3')]:
        o.append(f'<text x="{x}" y="{y}" font-size="44" font-weight="700" text-anchor="middle" fill="{"#16A34A" if hi_min and t == "2" else ("#DC2626" if show_cut else "var(--ink)")}">{t}</text>')
    if show_cut:
        o.append('<path d="M560 20 C 600 200, 520 420, 590 720" fill="none" stroke="#7C3AED" stroke-width="4" stroke-dasharray="14 10"/><text x="600" y="40" font-size="34" font-weight="700" fill="#7C3AED">컷</text>')
    for v, (x, y) in BN.items():
        o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="var(--bg)" stroke="var(--ink)" stroke-width="3.5"/>')
    o.append('</svg>')
    return ''.join(o)
FIG3 = board_fig()
cut_rows = [[str(w), '빨간 선'] for *_, w in sorted(BCUT, key=lambda e: e[2])]
M['SECTIONS'].append(('s3', '구현을 생각하기 위한 그림 — F, V − F, 컷', '★★', f'''
    <p>F 와 V − F 를 벤 다이어그램처럼 그리고, 두 영역을 잇는 간선들 사이에 <b>컷 선</b>을 하나 둠. 이 컷 선이 가로지르는 간선들이 <b>컷</b>.</p>
    <div class="fig">{FIG3}<p class="cap" style="text-align:center;font-size:13px;color:var(--ink-3)">판서를 옮긴 그림 — F (진한 선), V − F (연한 점선), 빨간 간선 = 컷의 간선, 보라 점선 = 컷 선</p></div>
    <p>이 그림에서 컷의 간선은 6개: 가중치 4, 5, 3, 2, 5, 3. V − F 안쪽 간선 (3, 4, …) 은 컷이 아님.</p>
    {call("extra", "보충 — 이 그림에서 Prim 이 고르는 간선", "컷의 간선 중 최소는 <b>2</b> → Prim 은 이 간선을 T 에 넣고, 그 V − F 쪽 노드를 F 로 옮김. (이 그림으로 설명이 이어질 예정이라 판서 내용이 나오면 맞춰 고칩니다.)")}''',
'''F 집합이 있음(벤다이어그램처럼 하고 그 안에 노드가 콩콩콩 있으면 돼)
V-F도 있을 것임(벤다이어그램으로 하되 여기 영역은 연한 선으로 표시하셨어)
그리고 이 두 곳을 잇는 엣지들이 있어.
사진참고해줘(이런식으로 그래프가 있다고 하고 설명 이어갈 예정)
저 사이에 컷 선을 하나 두면 돼(여기 있는 것들이 컷'''))
M['KEYS'] += ['판서 그림: F 와 V − F 를 잇는 간선 6개 (4, 5, 3, 2, 5, 3) 가 컷. 컷 선 하나로 표시.']
M['CHECKS'] += ['판서 그림에서 컷의 간선 고르기']
