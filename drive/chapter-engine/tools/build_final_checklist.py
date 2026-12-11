# 알고리즘 기말 — 진도 체크 페이지 (lecture/final-check.html)
# 기말 페이지 (lecture/final.html) 의 자료 목록을 그대로 읽어 만든다 → 기말 페이지에 자료가 늘면 이 스크립트만 다시 실행
# 체크 상태는 보는 브라우저에만 저장 (localStorage) — 기기마다 따로
import os, re, html as H, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'algorithm/lecture/final.html')
OUT = os.path.join(ROOT, 'algorithm/lecture/final-check.html')

s = open(SRC, encoding='utf-8').read()
KIND = {'단원노트': '노트', '암기노트': '노트', '문제지': '문제지', '모의고사': '모의고사', '차시필기': '필기'}
SECS = []
for sid, title, body in re.findall(r'<section id="([^"]+)" aria-labelledby="[^"]+"[^>]*><h2[^>]*>(.*?)</h2>(.*?)</div></section>\s*(?=<section id=|</main>)', s, re.S):
    items, seen = [], set()
    for kind, row in re.findall(r'<section class="week-row"[^>]*><h2[^>]*>(.*?)</h2><div class="sessions">(.*?)</div></section>', body, re.S):
        k = KIND.get(H.unescape(re.sub('<[^>]+>', '', kind)), '기타')
        for href, inner in re.findall(r'<a class="resource-link" href="([^"]+)"[^>]*>(.*?)</a>', row, re.S):
            name = H.unescape(re.search(r'<strong>(.*?)</strong>', inner).group(1))
            sub = re.search(r'</strong><span>(.*?)</span>', inner)
            sub = H.unescape(sub.group(1)) if sub else ''
            if 'final-check' in href: continue          # 이 페이지 자신은 빼기
            key = (href, sub)
            if key in seen: continue
            seen.add(key)
            iid = sid + ':' + re.sub(r'[^\w.-]', '', href.split('/')[-1]) + (':' + sub if k == '필기' and sub else '')   # 같은 차시 전반 · 후반 구분
            items.append({'id': iid, 'k': k, 'href': href, 'name': name, 'sub': sub, 'score': k in ('문제지', '모의고사')})
    SECS.append({'id': sid, 'title': H.unescape(re.sub('<[^>]+>', '', title)), 'items': items})
assert sum(len(x['items']) for x in SECS) > 30, '기말 페이지 형식이 바뀌었는지 확인'

PAGE = '''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light">
<title>진도 체크 · 기말고사 · 알고리즘 · 자료실</title><link rel="stylesheet" href="../../navigation.css?v=20260912a"><script src="../../navigation.js?v=20260912a" defer></script>
<style>
:root{--ok:#2966b1;--ok-bg:#e8f0fc;--star:#c98a00}
.total{display:flex;align-items:center;gap:1rem;margin:0 0 2rem;font-size:.95rem;color:var(--muted)}
.bar{flex:1;height:.5rem;background:var(--line);border-radius:1rem;overflow:hidden}.bar i{display:block;height:100%;background:var(--ok);width:0}
.sec{margin-bottom:2.2rem}.sec-head{display:flex;align-items:baseline;justify-content:space-between;gap:1rem;border-bottom:1px solid #3d434c;padding-bottom:.5rem}
.sec-head h2{margin:0;font-size:1.15rem}.sec-head span{font-size:.88rem;color:var(--muted);font-variant-numeric:tabular-nums;white-space:nowrap}
.item{display:flex;align-items:center;gap:.9rem;padding:.75rem .3rem;border-bottom:1px solid var(--line)}
.item.done .name{color:var(--muted)}
.tag{flex:none;width:3.6rem;font-size:.78rem;color:var(--muted)}
.what{flex:1;min-width:0}.name{font-weight:600;font-size:1rem}.name:hover{color:var(--focus);text-decoration:underline}
.what small{display:block;color:var(--muted);font-size:.84rem;margin-top:.1rem}
.ctl{flex:none;display:flex;align-items:center;gap:.5rem}
.rd{width:2.6rem;height:2.6rem;border-radius:50%;border:1.5px solid #9aa1ab;background:#fff;color:#7a808a;font-size:.8rem;cursor:pointer;padding:0}
.rd[aria-pressed="true"]{background:var(--ok);border-color:var(--ok);color:#fff;font-weight:650}
.sc{display:flex;align-items:center;gap:.25rem;font-size:.85rem;color:var(--muted)}
.sc input{width:3.4rem;height:2.4rem;border:1px solid #c4c9d0;border-radius:.4rem;text-align:center;font-variant-numeric:tabular-nums;background:#fff}
.sc.none{visibility:hidden}
.st{width:2.4rem;height:2.4rem;border:0;background:none;font-size:1.35rem;line-height:1;color:#c4c9d0;cursor:pointer;padding:0}
.st[aria-pressed="true"]{color:var(--star)}
.rd:focus-visible,.st:focus-visible,.sc input:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.legend{font-size:.88rem;color:var(--muted);margin:-1rem 0 1.6rem;line-height:1.7}
.tools{display:flex;gap:.6rem;margin-top:1rem}.tools button{border:1px solid var(--line);background:#fff;border-radius:.4rem;padding:.5rem .9rem;font-size:.88rem;color:#3d434c;cursor:pointer}
@media(max-width:600px){.item{flex-wrap:wrap;gap:.4rem .7rem}.tag{width:3.2rem}.what{flex-basis:calc(100% - 4rem)}.ctl{width:100%;justify-content:flex-end}}
@media print{.site-header,.tools,footer,.skip-link{display:none}body{background:#fff}.workspace{max-width:none;padding:0}.page-heading{padding:0 0 1rem}
  .item{padding:.35rem 0;break-inside:avoid}.rd,.sc input{width:1.9rem;height:1.9rem}.sc input{width:2.8rem}.sec{break-inside:auto}.sec-head{break-after:avoid}}
</style></head>
<body><a class="skip-link" href="#main">본문으로 이동</a><div class="workspace"><header class="site-header"><a class="wordmark" href="/home/#drive">jaealee.com <span>자료실</span></a><a class="back" href="./final.html">← 기말고사</a></header>
<main id="main"><header class="page-heading"><p class="eyebrow">알고리즘 · 기말고사</p><h1>진도 체크</h1><p>기말 자료를 한 곳에서 표시합니다. 체크는 이 브라우저에 저장됩니다.</p></header>
<div class="total"><span id="tot"></span><div class="bar"><i id="totbar"></i></div></div>
<p class="legend">1차 · 2차 = 읽기 / 풀기 회차 · 점수 = 문제지 점수 (100점 만점) · ★ = 다시 볼 것</p>
<div id="list"></div>
<div class="tools"><button type="button" id="printBtn">인쇄</button><button type="button" id="resetBtn">체크 모두 지우기</button></div>
</main><footer>2026 · 2학기</footer></div>
<script>
const SECS = __DATA__;
const KEY = 'alg-final-check-v1';
let S = {}; try { S = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { S = {}; }   // 저장이 막힌 브라우저에서도 화면은 동작
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
const esc = t => String(t).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const st = id => S[id] || (S[id] = {});

function render() {
  document.getElementById('list').innerHTML = SECS.map(sec => `
    <section class="sec" data-sec="${sec.id}"><div class="sec-head"><h2>${esc(sec.title)}</h2><span class="cnt"></span></div>
    ${sec.items.map(it => { const v = S[it.id] || {}; return `
      <div class="item${v.r1 ? ' done' : ''}" data-id="${esc(it.id)}">
        <span class="tag">${esc(it.k)}</span>
        <div class="what"><a class="name" href="${esc(it.href)}">${esc(it.name)}</a>${it.sub ? `<small>${esc(it.sub)}</small>` : ''}</div>
        <div class="ctl">
          <button type="button" class="rd" data-f="r1" aria-pressed="${!!v.r1}" aria-label="${esc(it.name)} 1차">1차</button>
          <button type="button" class="rd" data-f="r2" aria-pressed="${!!v.r2}" aria-label="${esc(it.name)} 2차">2차</button>
          <label class="sc${it.score ? '' : ' none'}"><input type="number" inputmode="numeric" min="0" max="100" value="${v.sc ?? ''}" aria-label="${esc(it.name)} 점수"${it.score ? '' : ' tabindex="-1"'}>점</label>
          <button type="button" class="st" data-f="again" aria-pressed="${!!v.again}" aria-label="${esc(it.name)} 다시 볼 것">★</button>
        </div></div>`; }).join('')}
    </section>`).join('');
  count();
}
function count() {          // 단원별 · 전체 진행 — 1차를 한 자료 수
  let a = 0, n = 0;
  SECS.forEach(sec => { const d = sec.items.filter(it => (S[it.id] || {}).r1).length; a += d; n += sec.items.length;
    document.querySelector(`[data-sec="${sec.id}"] .cnt`).textContent = `${d} / ${sec.items.length}`; });
  document.getElementById('tot').textContent = `전체 ${a} / ${n}`;
  document.getElementById('totbar').style.width = (n ? a / n * 100 : 0) + '%';
}
document.addEventListener('click', e => {
  const b = e.target.closest('.rd, .st'); if (!b) return;
  const row = b.closest('.item'), v = st(row.dataset.id), f = b.dataset.f;
  v[f] = !v[f]; b.setAttribute('aria-pressed', v[f]);
  if (f === 'r1') row.classList.toggle('done', v[f]);
  save(); count();
});
document.addEventListener('input', e => {
  if (!e.target.matches('.sc input')) return;
  const v = st(e.target.closest('.item').dataset.id), x = e.target.value.trim();
  if (x === '') delete v.sc; else v.sc = Math.max(0, Math.min(100, +x));
  save();
});
document.getElementById('printBtn').onclick = () => window.print();
document.getElementById('resetBtn').onclick = () => {
  const b = document.getElementById('resetBtn');
  if (b.dataset.arm) { S = {}; save(); render(); b.textContent = '체크 모두 지우기'; delete b.dataset.arm; }
  else { b.dataset.arm = '1'; b.textContent = '한 번 더 누르면 지웁니다'; setTimeout(() => { if (b.dataset.arm) { delete b.dataset.arm; b.textContent = '체크 모두 지우기'; } }, 4000); }
};
render();
</script></body></html>
'''
open(OUT, 'w', encoding='utf-8').write(PAGE.replace('__DATA__', json.dumps(SECS, ensure_ascii=False)))
print('ok', OUT, sum(len(x['items']) for x in SECS), 'items')
