# 日本語用語対照表（`glossary.ja.md`）

本表は、`articles/5-body-problem-in-education/` の日本語訳（`wks/sections/ja/`、`docs/metadata.ja.yaml`、`docs/figures/*-ja.svg`）における主要概念、機関名称、判定ラベル、および第3節の数理モデル記号を統一するものであり、読者向け用語集（`wks/sections/ja/00b-glossary.md`、`## 主要用語集`）と同期している。

## 1. 主要概念対照（`en` → `ja`）

| English | 日本語 | 備考 / 記号 |
|---|---|---|
| Five-Body Problem | 五体問題 | 宿題と評価の負荷を相互に連動する5主体のシステムとして捉える著者の枠組み |
| Asymmetric Verification Cost | 非対称な確認コスト | 課題やテストを出す数分間と、全答案を丁寧に確認する数時間との時間差 |
| Marking and Assessment Load | 採点・評価負担 | 教員が宿題やテストを採点し、学習状況を把握するための時間と心理的負担 |
| Capacity Threshold | 処理容量の閾値 | 教員が通常の労働時間内に全生徒の課題を丁寧に確認できなくなる上限 |
| Inspection Game | 検査ゲーム | 生徒の努力・手抜きと教員の確認頻度の選択を扱うゲーム理論モデル |
| Causal-Loop Coupling | 因果ループ結合 | ある主体の行動が別主体の反応を引き起こす因果の連鎖 |
| Reinforcing Loop | 強化ループ | 雪だるま式に負荷や緊張を増幅するフィードバックループ（$R_1\text{--}R_4$） |
| Weakened Balancing Loop | 弱体化した均衡ループ | 本来システムを安定させるはずだが前提不足で十分に働かない抑制ループ（$D_1\text{--}D_2$） |
| Delay and Hyperbolic Discounting | 遅延と双曲割引 | 成績など将来の報酬が遅れるほど現在の動機づけが急激に下がる現象 |
| Reverse Causation | 逆因果 | 学業の苦戦が保護者の厳しい統制を招くなど、常識と逆向きに因果が働くこと |
| Accountability and Goodhart's Law | 説明責任とグッドハートの法則 | 指標が高利害の目標になると、深い学びより指標そのものの最適化が起きる法則 |
| Campbell's Law | キャンベルの法則 | 社会改革が複雑な現実の中で意図せぬ歪みを生み、純粋な効果の切り分けが困難になること |
| Shadow Education | 影の教育（民間補習・学習塾） | 正規の学校教育と並行して機能する有料の学習塾・家庭教師・受験対策講座 |
| Generative AI Offloading | 生成AIへの課題丸投げ | 自ら考える代わりにチャットボットに課題の解答や作文を任せる行動 |
| Model-Coded Social Corpus | モデル分類ソーシャルコーパス | 人手ではなく自動AIモデルによって分類された公開オンライン投稿群 |
| Rapid Scoping Review | 迅速スコーピングレビュー | 事前登録や独立二重スクリーニングを伴わずに研究の全体像を整理するレビュー手法 |
| Evidence Grades (A to D) | 根拠グレード（A〜D） | A：大規模統合・公的調査、B：実験・縦断研究、C：横断調査・組合調査、D：報道・SNS投稿 |
| Abstract-Only Citation | 要旨のみ参照の引用 | ペイウォール等で全文取得不可の際、保存された要旨で確認できた内容に限定した引用 |
| Diagnosis-Only Scope | 診断専用スコープ | 政策・指導法・ソフトウェアの処方をせず、問題構造の分析のみに徹する方針 |
| Institutions responsible for national education / national education authorities | 国家教育を担当する機関 / 国家教育当局 | 各国の教育省・連邦／州の教育部門・国家教育行政機関の総称（DfE・MEXT・MEB等の固有名詞は保持） |
| Spectral radius | スペクトル半径 | 線形結合行列 $J$ の安定性を示す指標 $r(J)$ |
| Inter-model agreement (Cohen's kappa) | モデル間一致度（Cohen's $\kappa$） | 2つのAI分類モデル間の一致水準 |

## 2. 5主体と判定ラベル

| English | 日本語 | 記号 / 意味 |
|---|---|---|
| National education authorities | 国家教育当局（国家教育を担当する機関） | $B_1$、状態 $A$（目標圧力） |
| School | 学校 | $B_2$、状態 $H$（課題・監査量） |
| Teacher | 教員 | $B_3$、状態 $L$（採点負担） |
| Parent | 保護者 | $B_4$、状態 $P$（家庭圧力） |
| Student / Pupil | 生徒 | $B_5$、状態 $S$（回避 / AI） |
| Supported | 支持された | 根拠が元の命題を十分に裏づけている |
| Partly supported | 部分的に支持された | 一部の仕組みは裏づけられるが、条件やサブ主張が未検証・限定的 |
| Contested | 議論がある | 根拠の向きが分かれるか、元の命題の優先順位と食い違う |
| Contradicted | 反証された | 強い根拠が元の命題を直接否定している |
| Untested | 未検証 | 保管文献内に直接の実証テストがない（偽であることを意味しない） |

## 3. 固有機関名・制度名の表記ルール

- **OECD / TALIS / PISA**：経済協力開発機構（OECD）、国際教員指導環境調査（TALIS）、生徒の学習到達度調査（PISA）。
- **DfE (England)**：イングランド教育省（DfE）。
- **Ofsted / Ofqual**：教育水準局（Ofsted）、資格・試験規制局（Ofqual）。
- **MEXT (Japan)**：文部科学省（MEXT）。
- **NIER (Japan)**：国立教育政策研究所（NIER）。
- **MEB (Turkey)**：トルコ国民教育省（MEB）。
- **WHO / HBSC**：世界保健機関（WHO）、学齢期の子どもの健康行動に関する国際調査（HBSC）。
- **NASUWT**：英国全国学校教員・女性教員組合（NASUWT）。
- **Gaokao / Double Reduction / YKS / Maarif**：中国の大学統一入学試験（高考 / Gaokao）、「双減」政策（Double Reduction）、トルコの高等教育機関試験（YKS）、マアリフ（Maarif）教育課程モデル。
- **UnTrap**：著者が開発中の教育ソフトウェア（利益相反開示で原名を維持）。

## 4. 図表ラベル対応（`docs/figures/*-ja.svg`）

- `fig1-five-body-ja.svg`：結合した5つの主体と仮説上のフィードバックループ（$R_1\text{--}R_4$ 強化ループ、$D_1\text{--}D_2$ 弱体化した均衡ループ）。
- `fig2-feasibility-ja.svg`：週次容量利用率と実行可能な最大確認割合（$u = W / C$、$\bar{q} = \min(1, C / W)$）。
- `fig3-complaints-by-body-ja.svg`：主要コーパスにおける主体別不満テーマ（$n = 723$）。
- `fig4-complaints-by-type-ja.svg`：十分な一致度を持つ12の不満タイプ（$\kappa \ge 0.60$ かつ $k \ge 15$）。
- `fig5-complaints-by-language-ja.svg`：言語別の主体別不満テーマ（Blueskyのみ、各言語 $n \ge 20$）。
