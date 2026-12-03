import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lec import *
import graph9
M = dict(week=14, ses=1, date='2026.12.03', dow='목', h1='14주차 1차시', sub='수업 진행 중',
         KEYS=['필기를 받는 중입니다.'], CHECKS=['필기 반영 확인'], TERMS=[], VOCAB=[],
         SECTIONS=[('s1', '수업 시작', '', '<p>필기를 보내 주시면 여기부터 채웁니다.</p>', '')])
for f in sorted(os.listdir(os.path.dirname(__file__) or '.')):
    if f.startswith('add141') and f.endswith('.py'): exec(open(os.path.join(os.path.dirname(__file__), f)).read())
out = os.path.join(os.path.dirname(__file__), '..', 'week14', '14-1.html')
open(out, 'w').write(build(M)); print(out, os.path.getsize(out))
