"""알고리즘 수업 정리 페이지 생성기 — 13-2.html 을 틀(template)로 써서 본문만 바꿔 끼움.
(원래 생성기 lecgen.py 가 사라져서 다시 만든 것. 디자인·스크립트는 13-2.html 과 똑같이 유지)"""
import html as H, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, '..', 'week13', '13-2.html')
LV = {'b': '기본', 'm': '응용', 'h': '심화'}

def esc(t): return H.escape(t, quote=False)
def raw(text): return f'<details class="raw"><summary>필기 원문</summary><div class="txt">{esc(text)}</div></details>'
def table(head, rows):
    th = ''.join(f'<th>{h}</th>' for h in head)
    tb = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'
def call(kind, title, body): return f'<div class="call {kind}"><div class="t">{title}</div><p>{body}</p></div>'

def build(M):
    s = open(TPL, encoding='utf-8').read()
    wk, ses, date, dow = M['week'], M['ses'], M['date'], M['dow']
    tag = f'{wk}주차 {ses}차시'
    # 제목
    s = re.sub(r'<title>알고리즘 [^<]*</title>', f'<title>알고리즘 {tag} — {esc(M["h1"])}</title>', s, count=1)
    # 사이드: 날짜
    s = re.sub(r'<div class="when">[^<]*</div>', f'<div class="when">{tag} · {date} ({dow})</div>', s, count=1)
    secs = M['SECTIONS']
    allsec = [(sid, t) for sid, t, *_ in secs] + [('sg', '용어 정리'), ('sq', '확인 필요'), ('sx', '예상 문제')]
    toc = '\n'.join(f'        <li><a href="#{sid}"><span class="num">{i+1:02d}</span>{esc(t)}</a></li>' for i, (sid, t) in enumerate(allsec))
    s = re.sub(r'(<ul class="toc" id="toc">\n).*?(\n      </ul>)', lambda m: m.group(1) + toc + m.group(2), s, count=1, flags=re.S)
    chk = '\n'.join(f'        <label><input type="checkbox"><span>{c}</span></label>' for c in M['CHECKS'])
    s = re.sub(r'(<div class="chk">\n).*?(\n      </div>)', lambda m: m.group(1) + chk + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'<b id="vTotal">\d+</b>', f'<b id="vTotal">{len(M["VOCAB"])}</b>', s, count=1)
    # 본문
    hero = f'''<div class="hero" data-w="{wk}">
    <span class="chip">{wk}주차 · {ses}차시</span>
    <button class="chip extra-chip" id="extraChip"></button>
    <h1>{M["h1"]}</h1>
    <p class="sub">{M["sub"]}</p>
    <div class="metaline">
      <span>{date} ({dow})</span>
      <span><b>윤지현</b> 교수님</span>
      <span>교재 범위 없음 (판서 수업)</span>
      <span><b style="color:var(--c3)">시험은 필기 내에서 약 80%</b></span>
    </div>
  </div>'''
    flow = '<nav class="flow">\n' + '\n'.join(f'    <a href="#{sid}"><b>{i+1:02d}</b> {esc(t[:12])}</a>' for i, (sid, t, *_) in enumerate(secs)) + '\n  </nav>'
    keys = '<div class="keys">\n' + '\n'.join(f'    <div class="key"><div class="n">핵심 {i+1}</div><p>{k}</p></div>' for i, k in enumerate(M['KEYS'])) + '\n  </div>'
    body = []
    for i, (sid, t, stars, html, rawtext) in enumerate(secs):
        badge = f'<div class="badges"><span class="badge exam">시험 {stars}</span></div>' if stars else ''
        body.append(f'''  <!-- {i+1:02d} -->
  <section id="{sid}">
    <h2 class="st"><span class="sq">{i+1:02d}</span>{t}</h2>
    {badge}
    {html}
    {raw(rawtext) if rawtext else ''}
  </section>''')
    n = len(secs)
    terms = '\n'.join(f'      <div class="term"><b>{a}</b><span class="e">{e}</span><p>{d}</p></div>' for a, e, d in M['TERMS'])
    body.append(f'''  <!-- {n+1:02d} -->
  <section id="sg">
    <h2 class="st"><span class="sq">{n+1:02d}</span>용어 정리</h2>
    <div class="terms">
{terms}
    </div>
  </section>''')
    body.append(f'''  <!-- {n+2:02d} -->
  <section id="sq">
    <h2 class="st"><span class="sq">{n+2:02d}</span>확인 필요</h2>
    {M.get("SQ", "") or "<p>아직 없음.</p>"}
  </section>''')
    Q = M.get('Q') or []
    qs = '\n'.join(f'''    <div class="q">
      <div class="qh"><span class="qn">Q{i+1}</span><span>{q}</span><span class="type">{ty}</span><span class="lv {lv}">{LV[lv]}</span></div>
      <div class="ans"><span class="lab">{lab}</span>{a}</div>
    </div>''' for i, (ty, lv, q, lab, a) in enumerate(Q))
    body.append(f'''  <!-- {n+3:02d} -->
  <section id="sx">
    <h2 class="st"><span class="sq">{n+3:02d}</span>예상 문제</h2>
    {'<p style="font-size:13px;color:var(--ink-3);margin-bottom:14px">시험은 <b>필기 내에서 약 80%</b> 출제 — 필기 예시를 그대로 또는 입력만 바꿔 냈습니다. 난이도 — <b style="color:var(--c2)">기본</b> 수업 그대로 · <b style="color:var(--accent-deep)">응용</b> 새 입력 · 비교 · <b style="color:var(--c3)">심화</b> 수업 논리를 새 상황에. 답을 누르면 열립니다.</p>' + chr(10) + qs if Q else '<p>수업이 끝나면 채웁니다.</p>'}
  </section>''')
    note = hero + '\n\n  ' + flow + '\n\n  ' + keys + '\n\n' + '\n'.join(body) + '\n\n'
    a = s.index('<div class="hero" data-w="13">'); b = s.index('<footer>')
    s = s[:a] + note + s[b:]
    s = re.sub(r'<footer><span>[^<]*</span>', f'<footer><span>알고리즘 · {tag} · {date}</span>', s, count=1)
    # 단어장
    vl = '\n'.join(f'''    <li class="vword">
      <div><span class="w">{w}</span><span class="ipa">{ipa}</span><span class="pos">{pos}</span></div>
      <div><p class="mean">{mean}</p>
      <p class="ex">{ex}<span class="ko">{ko}</span></p></div>
    </li>''' for w, ipa, pos, mean, ex, ko in M['VOCAB'])
    s = re.sub(r'(<ul class="vlist" id="vlist">\n).*?(\n  </ul>)', lambda m: m.group(1) + vl + m.group(2), s, count=1, flags=re.S)
    s = s.replace('<span class="chip">13주차 2차시 단어장</span>', f'<span class="chip">{tag} 단어장</span>')
    s = s.replace('<span class="chip">13주차 2차시 필기 원문</span>', f'<span class="chip">{tag} 필기 원문</span>')
    # 필기 원문
    items = [(sid, t, r) for sid, t, st, h, r in secs if r]
    rl = '\n'.join(f'''    <div class="rawitem">
      <div class="seq">{i+1:02d}<span>&nbsp;</span></div>
      <div>
        <div class="body">{esc(r)}</div>
        <div class="where"><a href="#{sid}">{i+1:02d}. {esc(t)}</a></div>
      </div>
    </div>''' for i, (sid, t, r) in enumerate(items))
    a = s.index('<div class="rawnote" id="rawlist">') + len('<div class="rawnote" id="rawlist">\n')
    b = s.index('\n  </div>\n</div>', a)
    s = s[:a] + rl + s[b:]
    return s

def codebox(title, code, tag='pseudo'):
    """code: 줄 끝 '# 주석' 은 회색으로. 키워드 몇 개는 굵게"""
    import re as _re
    out = []
    for line in code.strip('\n').split('\n'):
        c = ''
        if '#' in line:
            i = line.index('#'); line, c = line[:i], line[i:]
        t = esc(line)
        t = _re.sub(r'\b(while|for|in|if|return|def)\b', r'<span class="kw">\1</span>', t)
        out.append(t + (f'<span class="cm">{esc(c)}</span>' if c else ''))
    return f'<div class="codebox pseudo"><div class="head"><span><span class="tag">{tag}</span>{title}</span><button class="copy">복사</button></div><pre><code>' + '\n'.join(out) + '</code></pre></div>'
