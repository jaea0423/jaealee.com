# 개념노트 HTML 미리보기 — chapter.css · chapter.js 를 안에 넣어 파일 하나로 열리게 함 (대화로 보내 확인할 때)
import sys, os, re
src = os.path.abspath(sys.argv[1]); out = sys.argv[2]
eng = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
s = open(src).read()
css = open(os.path.join(eng, 'chapter.css')).read(); js = open(os.path.join(eng, 'chapter.js')).read()
s = re.sub(r'<link rel="stylesheet" href="[^"]*chapter\.css">', lambda m: '<style>' + css + '</style>', s, count=1)
s = re.sub(r'<script src="[^"]*chapter\.js"></script>', lambda m: '<script>' + js + '</script>', s, count=1)
assert not re.search(r'href="[^"]*chapter\.css"', s) and not re.search(r'src="[^"]*chapter\.js"', s)
open(out, 'w').write(s); print(out, len(s))
