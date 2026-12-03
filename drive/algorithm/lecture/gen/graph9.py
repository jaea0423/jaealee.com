"""13-2 예제 그래프 (a ~ i, 간선 14개) 그림 도구"""
GW = {('a','b'):4, ('a','h'):8, ('b','c'):8, ('b','h'):11, ('c','i'):2, ('c','d'):7, ('c','f'):4,
      ('d','f'):14, ('d','e'):9, ('e','f'):10, ('h','i'):7, ('g','i'):6, ('g','h'):1, ('f','g'):2}
GP = {'a':(50,170), 'b':(160,50), 'c':(330,50), 'd':(500,50), 'e':(610,170), 'f':(500,290), 'g':(330,290), 'h':(160,290), 'i':(250,170)}   # 13-2 그림과 같은 위치
def ek(a, b): return (a, b) if (a, b) in GW else (b, a)
def gfig(F=(), chosen=(), pick=None, show_cut=True, title='', note=''):
    """F: 지금까지 고른 노드, chosen: 이미 고른 간선, pick: 이번에 고르는 간선"""
    F = set(F); chosen = set(chosen)
    cross = [e for e in GW if (e[0] in F) != (e[1] in F)] if (F and show_cut) else []
    o = [f'<svg width="100%" viewBox="0 0 660 {366 if note else 336}" role="img" style="display:block;max-width:600px;margin:0 auto"><title>{title}</title>']
    for (a, b), w in GW.items():
        (x1, y1), (x2, y2) = GP[a], GP[b]
        e = (a, b)
        if e == pick: st = 'stroke="#16A34A" stroke-width="5"'
        elif e in chosen: st = 'stroke="var(--accent)" stroke-width="4"'
        elif e in cross: st = 'stroke="#DC2626" stroke-width="2.2" stroke-dasharray="7 5"'
        else: st = 'stroke="var(--line)" stroke-width="1.6"'
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {st}/>')
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        col = '#16A34A' if e == pick else ('#DC2626' if e in cross else 'var(--ink-3)')
        o.append(f'<rect x="{mx-11}" y="{my-10}" width="22" height="19" rx="4" fill="var(--bg)"/><text x="{mx}" y="{my+5}" font-size="13" font-weight="700" text-anchor="middle" fill="{col}">{w}</text>')
    for v, (x, y) in GP.items():
        inF = v in F
        o.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{"#DBEAFE" if inF else "#FEF3C7"}" stroke="{"#2563EB" if inF else "#B45309"}" stroke-width="2"/><text x="{x}" y="{y+5}" font-size="15" font-weight="800" text-anchor="middle" fill="#111">{v}</text>')
    if note: o.append(f'<text x="330" y="354" font-size="13" text-anchor="middle" fill="var(--ink-2)">{note}</text>')
    o.append('</svg>')
    return ''.join(o)
