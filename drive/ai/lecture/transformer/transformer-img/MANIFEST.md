# transformer-img — figure crops from transformer-slides.pdf

Source: `../transformer-slides.pdf` (41 PDF pages). File prefix `pNN` = slide footer number `NN/38` = PDF page − 1.
All figures in this deck are embedded rasters. Each was extracted with `pdfimages`, its soft mask (transparency) composited onto white, then trimmed to content with a 12 px white margin and scaled to at most 1600 px wide. p21 has two raster pieces on one slide (left: X·W = Q/K/V, right: softmax formula = Z); they were pasted onto one white canvas at their slide positions and trimmed together. Slide titles, page numbers, the KNU logo and vector text on the slide (e.g. footnote "Visualization reference") are NOT included. Text that is part of the raster itself (captions of the jalammar figures, panel titles of p26, labels of p30) is kept.
Script: `scratchpad/p7/tools/crop.py` (same method as the P6 rnn-img crops).

No figures on footer pages 01 (text + YouTube links), 03, 08–09 (equations), 12–14, 16–18, 22, 27–29, 31–33, 35, 37–38 (text/equations). Page 00 (title), 39 (Thank You) and 40 (References) are skipped.
`cube-*.svg` (section 27 practice cubes) are exercises made for this deck, not lecture figures — they have no PNG here.

| file | footer page | 내용 | redraw | notes |
|---|---|---|---|---|
| p02-seq2seq.png | 2 | Seq2Seq: Encoder(RNN 3, x0 x1 x2) → 빨간 Context → Decoder(SOS y0 y1 → Dense → Softmax → y0 y1 EOS), 빨간 Embedding 화살표가 x0을 가리킴 | yes | P6 36쪽 그림과 같은 그림. 다시 그린 그림의 Embedding 화살표를 원본대로(x0을 가리킴) 고침 |
| p04-bahdanau-paper.png | 4 | Bahdanau 외 ICLR 2015 논문 첫 쪽(제목 · 저자 · 초록 일부) | no | 논문 캡처, 원본 그대로 표시 |
| p05-attn-arch.png | 5 | 어텐션 Seq2Seq(I am a student → je suis étudiant): LSTM·Embedding, 디코더 → 인코더 4곳, Softmax 위 빨간 막대 4개, 괄호 → Dense → Softmax → étudiant | yes | 막대 높이(px) 33 : 114 : 47 : 102 = I .29 : am 1 : a .41 : student .89 — am이 가장 높음 |
| p06-attn-score.png | 6 | 인코더 상태 h1–h4(4칸 세로 벡터), 디코더 s_t(초록), s_t → h_i 화살표, 위 Softmax와 막대 | yes | 막대 비 5쪽과 같음 |
| p07-attn-context.png | 7 | 막대 × h_i(점선) → 괄호 → a_t(칸 색이 섞임), a_t와 s_t concatenate → Dense → Softmax → étudiant | yes | 막대 비 5쪽과 같음 |
| p10-aiayn-paper.png | 10 | Vaswani 외 "Attention Is All You Need" 제목 · 저자 8명 · 소속 · 메일 | no | 논문 캡처, 원본 그대로 표시 |
| p11-transformer.png | 11 | Transformer 구조도 + 주석(Residual connections and layer normalization 점선 화살표 4개, Feed-forward ×2, Encoder self-attention, Decoder-encoder attention, Decoder self-attention (masked)) | yes | 다시 그린 그림의 잔차 점선 화살표를 2개 → 원본대로 4개(인코더 Add & Norm 2, 디코더 위 Add & Norm 2)로 고침 |
| p15-pe-heatmap.png | 15 | 위치 인코딩 히트맵(Position 0–50 × Depth 0–128, 색 막대 −1–1) | yes | 다시 그린 그림은 식으로 계산 |
| p19-qkv.png | 19 | Thinking / Machines: x1 x2(4칸) → q k v(3칸), W^Q W^K W^V(4×3) + jalammar 캡션 | yes | |
| p20-selfattn-steps.png | 20 | Score 112 · 96 → ÷8 → 14 · 12 → softmax 0.88 · 0.12 → × v → z1 z2, 테두리 | yes | |
| p21-matrix-calc.png | 21 | X × W^Q/K/V = Q/K/V(왼쪽) + softmax(QKᵀ/√dk)V = Z(오른쪽) | yes | 래스터 2조각 합성 |
| p23-heads-weights.png | 23 | ATTENTION HEAD #0 / #1: Q·K·V와 W0, W1(4×3) | yes | |
| p24-eight-heads.png | 24 | X → 8개 헤드 → Z0 … Z7 | yes | |
| p25-concat-wo.png | 25 | 1) Z0–Z7 이어 붙임(2×24) 2) × W^O(24×4) 3) = Z(2×4) | yes | |
| p26-sdpa-mha.png | 26 | Scaled Dot-Product Attention / Multi-Head Attention 블록도 | yes | 패널 제목은 래스터 일부 |
| p30-norm-cubes.png | 30 | BN / LN in CNNs / LN in Transformer 정육면체(5×5×5) | yes | 축: 세로 H, W(Seq_len) · 왼쪽 아래 C · 오른쪽 아래 N. BN = 맨 앞 C 한 칸의 판(오른쪽 앞면 전체 + 윗면 맨 앞 줄 + 왼쪽 앞면 맨 앞 세로줄), LN in CNNs = 맨 앞 N 한 칸의 판(왼쪽 앞면 전체 + 윗면 맨 앞 줄 + 오른쪽 앞면 맨 앞 세로줄), LN in Transformer = 맨 앞 N · 맨 아래 Seq_len의 C 줄(왼쪽 앞면 맨 아래 줄 + 오른쪽 앞면 맨 아래 앞 한 칸). 다시 그린 그림을 6×6 → 5×5로, 맞닿은 면의 칸을 원본대로 고침 |
| p34-causal-mask.png | 34 | 16 × 16 인과 마스크(대각선 진한 파랑, 아래 삼각형 파랑, 위 삼각형 회색) | yes | 원본 해상도 낮음(228 px) |
| p36-three-attn.png | 36 | Encoder Self-Attention / Masked Decoder Self-Attention / Encoder-Decoder Attention 화살표 그림 | yes | 원본은 세 패널이 세로로(다시 그린 그림은 가로로). 원본 해상도 낮음(288 px) |

Counts: 18 PNG files — redraw yes 16, no 2 (paper captures p04, p10).
