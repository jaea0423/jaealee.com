# 문제지 용어 병기 — 한글 용어 뒤에 영어를 괄호로 붙인다 (문항마다 그 용어가 처음 나올 때 한 번)
# 수업 · 시험은 한글 용어, 개념노트는 영어 용어라서 둘을 이어 주려는 것. 코드 (<pre>, <code>) · 그림 (<svg>) · 정답 칸은 건드리지 않는다.
import re

# (한글, 영어) — 긴 것부터 적용. 한 글자짜리나 뜻이 여럿인 말 (가지, 해, 행, 열) 은 넣지 않는다
TERMS = [
    ('행렬 곱셈 순서', 'matrix chain multiplication'), ('행렬 곱셈', 'matrix multiplication'), ('부분 문제', 'subproblem'), ('바닥 조건', 'base case'), ('점화식', 'recurrence'),
    ('최소 신장 트리', 'minimum spanning tree'), ('신장 트리', 'spanning tree'), ('사이클 특성', 'cycle property'), ('컷 특성', 'cut property'), ('인접 행렬', 'adjacency matrix'), ('인접 리스트', 'adjacency list'),
    ('부분 그래프', 'subgraph'), ('가중치', 'weight'), ('간선', 'edge'), ('사이클', 'cycle'), ('차수', 'degree'), ('포레스트', 'forest'), ('비용', 'cost'),
    ('상태 공간 트리', 'state-space tree'), ('동적 계획법', 'dynamic programming'), ('분할 정복', 'divide and conquer'), ('리프 노드', 'leaf node'), ('최적성', 'optimality'), ('가변 길이 코드', 'variable-length code'), ('고정 길이 코드', 'fixed-length code'),
    ('그리디 방법', 'greedy method'), ('그리디 전략', 'greedy strategy'), ('귀납 가정', 'induction hypothesis'),
    ('보조 명제', 'lemma'), ('최적 해', 'optimal solution'), ('시간복잡도', 'time complexity'), ('수행시간', 'running time'),
    ('재귀 호출', 'recursive call'), ('부분집합', 'subset'), ('한계함수', 'bounding function'), ('가지치기', 'pruning'),
    ('백트래킹', 'backtracking'), ('의사코드', 'pseudocode'), ('오름차순', 'ascending order'), ('내림차순', 'descending order'),
    ('귀류법', 'proof by contradiction'), ('귀납법', 'induction'), ('대각선', 'diagonal'), ('빈도수', 'frequency'),
    ('백트랙', 'backtrack'), ('아이템', 'item'), ('인덱스', 'index'), ('반례', 'counterexample'), ('최적', 'optimal'),
    ('상한', 'upper bound'), ('후보', 'candidate'), ('원소', 'element'), ('무게', 'size'), ('가치', 'profit'),
    ('배낭', 'knapsack'), ('용량', 'capacity'), ('형제', 'sibling'), ('리프', 'leaf'), ('루트', 'root'), ('노드', 'node'),
    ('깊이', 'depth'), ('가성비', 'profit / size'), ('모순', 'contradiction'), ('약수', 'divisor'), ('정렬', 'sort'), ('경로', 'path'),
]
_PROT = re.compile(r'(<pre.*?</pre>|<svg.*?</svg>|<code.*?</code>|<[^>]+>|&[a-z]+;)', re.S)

def _annot_text(t, seen):
    """보호 구간 밖의 글에서, 아직 안 나온 용어의 첫 등장에만 (영어) 를 붙임"""
    parts = _PROT.split(t); marks = []
    for term, eng in TERMS:
        if term in seen: continue
        for i in range(0, len(parts), 2):
            seg = parts[i]; j = seg.find(term)
            while j != -1:
                after = seg[j + len(term):]
                if after.lstrip().startswith('('):          # 이미 괄호 설명이 붙어 있음 (예: 상태 (state))
                    j = seg.find(term, j + 1); continue
                marks.append(f'{term}({eng})')
                parts[i] = seg[:j] + f'\x00{len(marks) - 1}\x00' + after
                seen.add(term); break
            if term in seen: break
        # 같은 문항의 나머지 등장은 그대로 두되, 더 짧은 용어가 그 안을 다시 건드리지 않게 가림
        for i in range(0, len(parts), 2):
            if term in parts[i]:
                marks.append(term); parts[i] = parts[i].replace(term, f'\x00{len(marks) - 1}\x00')
    out = ''.join(parts)
    return re.sub('\x00(\\d+)\x00', lambda m: marks[int(m.group(1))], out)

def annotate(q):
    """문항 dict 하나의 글 (문제 · 보기 · 해설 · 채점 기준 · 표의 고정 글) 에 용어 병기"""
    seen = set()
    def A(s): return _annot_text(s, seen) if isinstance(s, str) else s
    if 'q' in q: q['q'] = A(q['q'])
    if 'items' in q: q['items'] = [[A(a), b] for a, b in q['items']]
    if 'choices' in q: q['choices'] = [A(c) for c in q['choices']]
    if 'head' in q: q['head'] = [A(h) for h in q['head']]
    if 'rows' in q: q['rows'] = [[A(c) for c in r] for r in q['rows']]      # 정답 칸 (dict) 은 그대로
    for k in ('exp', 'model'):
        if k in q: q[k] = A(q[k])
    if 'rubric' in q: q['rubric'] = [[A(r[0]), r[1]] if isinstance(r, list) else A(r) for r in q['rubric']]
    return q

if __name__ == '__main__':
    s = set(); print(_annot_text('최적 해가 아니다. 최적이다. <pre>상한</pre> 상한이 MP 이하. 상태 (state) 와 상태 공간 트리', s))
