#!/bin/bash
# PDF 내보내기 전에 한 번 실행 — 웹 글꼴 CDN 이 막힌 환경에서도 PDF 가 화면과 같은 글꼴(Pretendard·STIX Two·JetBrains Mono)을 쓰게 함.
# 이게 없으면 Noto/Liberation 대체 글꼴로 찍혀 화살표·기호가 작게 나온다.
set -e
T=$(mktemp -d); cd "$T"
npm pack -q pretendard@1.3.9 @fontsource/stix-two-text@5.0.13 @fontsource/jetbrains-mono@5.0.20 >/dev/null
for f in *.tgz; do mkdir -p "x/${f%.tgz}"; tar xzf "$f" -C "x/${f%.tgz}"; done
pip install -q --break-system-packages fonttools brotli 2>/dev/null || true
mkdir -p ~/.fonts
cp x/pretendard-1.3.9/package/dist/public/variable/PretendardVariable.ttf ~/.fonts/
python3 - <<'PY'
from fontTools.ttLib import TTFont; import glob, os
for f in glob.glob('x/fontsource-stix-two-text-*/package/files/stix-two-text-latin-*.woff2') + glob.glob('x/fontsource-jetbrains-mono-*/package/files/jetbrains-mono-latin-*-normal.woff2'):
    t = TTFont(f); t.flavor = None; t.save(os.path.expanduser('~/.fonts/' + os.path.basename(f)[:-6] + '.ttf'))
PY
fc-cache -f >/dev/null && fc-list | grep -ci "pretendard\|stix two\|jetbrains"
