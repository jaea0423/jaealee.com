# rnn-img — figure crops from rnn-slides.pdf

Source: `../rnn-slides.pdf` (45 PDF pages). File prefix `pNN` = slide footer number `NN/42` = PDF page − 1.
All figures in this deck are embedded rasters. Each was extracted with `pdfimages`, its soft mask (transparency) composited onto white, then trimmed to content with a small white margin and scaled to at most 1600 px wide. Where one slide holds several raster pieces that the redraw shows as one figure (p03, p18, p19, p31), the pieces were pasted onto one white canvas at their slide positions (scale = highest piece resolution) and trimmed together. Captions/credits that are vector text on the slide (e.g. "Examples of sequential data", "Colah's Blog", "Stanford CS231n", "Rolled RNN"/"Unrolled RNN") and the KNU logo are NOT included. Text that is part of the raster itself is kept.
Slide-navigation arrows (‹ ›) baked into the attention rasters (p39–p41) were painted white. p37 was saved as a 256-colour palette PNG to stay under 500 KB.

No figures on footer pages 04–05, 08, 10–15 (text/equations), 17, 20, 27–28 (text/table), 38 (text). Page 00 (title), 43 (Thank You) and 44 (References) are skipped.

| file | footer page | 내용 | redraw | notes |
|---|---|---|---|---|
| p01-sequential-data.png | 1 | 순차 데이터 예시: 음성 파형, DNA 크로마토그램 + 염기서열 GATAAATCTGGTCTTATTTCC, 시계열(Time–Dependent Variable), 영→한 번역 문장 | yes | 한 장의 래스터. 캡션 "Examples of sequential data"는 벡터라 미포함 |
| p02-rnn-family.png | 2 | RNN / LSTM / GRU 셀 3개(colah 그림) | yes | 원본 래스터 자체가 RNN의 h<sub>t−1</sub>, h<sub>t</sub> 라벨 가장자리가 잘려 있음. "Colah's Blog" 미포함 |
| p03-rolled-unrolled.png | 3 | Rolled RNN(A + 순환 화살표) = Unrolled(x0 x1 x2 … xt → A → h0 h1 h2 … ht) | yes | 래스터 2조각(왼쪽 rolled, 오른쪽 "=" + unrolled) 합성 |
| p06-seq-types.png | 6 | many-to-one / one-to-many / many-to-many(동기) / many-to-many(비동기: 은닉 5개, 입력 1–3, 출력 3–5) | yes | 래스터 안에 작은 출처 "Figure: Sebastian Raschka, Vahid Mirjalili, Python Machine Learning 3rd Ed." 포함(이미지 일부라 유지) |
| p07-rnn-cell.png | 7 | 펼친 RNN 3시점, 가운데 셀 내부 h<sub>t−1</sub>·x<sub>t</sub> → tanh → h<sub>t</sub> | yes | |
| p09-bptt.png | 9 | "Backpropagation through time": 19시점 입력(분홍)→은닉(초록)→출력(파랑) → 모두 Loss, 아래 회색 → / 빨간 ← | yes | 원본은 19시점(redraw는 12시점으로 줄임) |
| p16-truncated-bptt.png | 16 | "Truncated Backpropagation through time": 앞 7시점 순전파만, 뒤 6시점(상자)만 Loss·역전파 | yes | |
| p18-long-term.png | 18 | 위: 단기 의존(x0·x1 파랑 → h3 파랑), 아래: 장기 의존(x0·x1 빨강 → h<sub>t+1</sub> 빨강) | yes | 래스터 2조각(위·아래) 합성 |
| p19-lstm-chain.png | 19 | 펼친 LSTM 3시점(가운데만 선명) + 기호 범례 5개(Neural Network Layer, Pointwise Operation, Vector Transfer, Concatenate, Copy) | yes | 래스터 2조각(체인 + 범례) 합성 |
| p21-lstm-cellstate.png | 21 | LSTM 셀 — 셀 상태 C<sub>t−1</sub> → × → + → C<sub>t</sub>만 진하게 | yes | |
| p22-lstm-forget.png | 22 | 망각 게이트: h<sub>t−1</sub>, x<sub>t</sub> → 첫 σ → f<sub>t</sub> 진하게 | yes | 원본은 위 × 원은 흐린 채(redraw는 ×까지 강조) |
| p23-lstm-input.png | 23 | 입력 게이트: 두 번째 σ(i<sub>t</sub>)와 tanh(C̃<sub>t</sub>) 진하게 | yes | |
| p24-lstm-update.png | 24 | 셀 상태 갱신: 셀 상태선, f<sub>t</sub>의 ×, i<sub>t</sub>×C̃<sub>t</sub> → + 진하게 | yes | |
| p25-lstm-output.png | 25 | 출력 게이트: 네 번째 σ(o<sub>t</sub>), 셀 상태 → tanh → × → h<sub>t</sub>(오른쪽·위) 진하게 | yes | |
| p26-gru.png | 26 | GRU 셀: r<sub>t</sub>·z<sub>t</sub> σ, 1−, h̃<sub>t</sub> tanh, h<sub>t−1</sub> → × → + → h<sub>t</sub> | yes | |
| p29-medical-arch.png | 29 | Jung et al. 2021 그림: (a) 시점마다 Imputation → Encoding → Prediction 블록 반복, (b) imputation 모듈, (c) LSTM형 encoding 모듈 | no | 논문 그림(라벨·캡션 (a)(b)(c)는 래스터 일부). 원본 3501×2581 JPEG |
| p30-medical-plots.png | 30 | 같은 논문 결과 그래프 6개((a) CN … (f) CN-MCI-AD): 배경 막대 = 실제 진단, 선 4개 Our / MRNN / PLSTM-Z / MinimalRNN | no | 막대와 일치한 시점 수(53 중): Our 46(8·8·9·7·8·6), MinimalRNN 39, PLSTM-Z 26, MRNN 9 — r6_c 표와 일치 확인 |
| p31-rnnlm.png | 31 | 왼쪽: 펼친 RNN LM(what will the fat → will the fat cat). 오른쪽: t=4 학습 — embedding → RNN → Dense → softmax, 실제값(원-핫)·예측값 표, cross-entropy | yes | 래스터 2조각(왼쪽·오른쪽, 해상도 낮음) 합성. 예측값 0.1 0.05 0.05 0.1 0.7 0.03 0.07 |
| p32-charlm-train.png | 32 | 문자 단위 LM 학습(h e l l → e l l o), one-hot·hidden·output 값, W_xh·W_hh·W_hy | yes | 래스터 안에 왼쪽 설명 글("Example: Character-level Language Model …") 포함 |
| p33-charlm-sample.png | 33 | 같은 그림 + Softmax 확률과 Sample, 샘플을 다음 입력으로 되먹임 | yes | 원본은 Softmax 칸이 출력층 위에 세로로(redraw는 옆에). 래스터 안에 왼쪽 설명 글 포함 |
| p34-word-rep.png | 34 | 단어 표현 분류 트리(Local / Continuous, Prediction·Count Based, Glove로 이어지는 곡선) | yes | 원본 해상도 낮음(511 px) |
| p35-word2vec.png | 35 | Semantic(Woman→Man, Queen→King) / Syntactic(Big→Biggest, Small→Smallest) 두 패널 | yes | 한 장의 래스터에 두 패널 |
| p36-seq2seq.png | 36 | Encoder(RNN 3, x0 x1 x2, Embedding) → Context → Decoder(SOS y0 y1 → Dense → Softmax → y0 y1 EOS) | yes | |
| p37-nmt.png | 37 | NMT 강의 그림(les pauvres sont démunis → the poor don't have any money <END>, 설명 상자 3개) | yes | 래스터 안에 제목 "Neural Machine Translation (NMT)" 포함. 256색 팔레트 PNG |
| p39-attention-1.png | 39 | 어텐션 Seq2Seq 1단계: 디코더 <bos> → I. 막대 1번째 최고, 6번째 다음 | yes | 막대 높이 비(픽셀 측정) 1 : .26 : .13 : .13 : .16 : .39. 넘김 화살표 지움 |
| p40-attention-2.png | 40 | 2단계: <bos>, I → I saw. 막대 2번째 최고, 3번째 다음 | yes | 막대 비 .09 : 1 : .45 : .17 : .23 : .04. 원본 디코더 입력 줄에 "saw" 글자가 미리 보임(애니메이션 흔적). 넘김 화살표 지움 |
| p41-attention-3.png | 41 | 3단계: <bos>, I, saw → I saw a. 막대 3번째 최고, 2번째 다음 | yes | 막대 비 .43 : .78 : 1 : .25 : .25 : .25. 넘김 화살표 지움 |
| p42-transformer.png | 42 | Transformer 구조도 + 주석(Residual / Feed-forward / Encoder self-attention / Decoder-encoder attention / Decoder self-attention (masked)) | yes | |

Counts: 28 PNG files — redraw yes 26, no 2.
