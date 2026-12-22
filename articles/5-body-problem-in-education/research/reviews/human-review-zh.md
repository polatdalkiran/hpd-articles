# 简体中文版人工审查与核验记录（`human-review-zh.md`）

- **目标语言：** 简体中文（`zh`）
- **基准版本：** `2.3.0-preprint`（22.12.2026），对齐 `wks/sections/en/` 与 `docs/metadata.en.yaml`
- **执行角色：** `paper-translator`（遵循 `multilingual-translation.md` 与 `human-review.md`）

## 1. 交付文件清单

- `research/glossary.zh.md`：中英核心术语、机构专称、裁定标签及图 1–图 5 标签对照表。
- `docs/metadata.zh.yaml`：包含全部 21 项必填字段（`title`、`author`、`date: "22.12.2026"`、`version: "2.3.0-preprint"`、`doi: "PENDING: DOI"`、`orcid`、`affiliation`、`contact`、`correspondence`、`repository`、`funding`、`competing_interests`、`data_repository`、`author_verification`、`contributors`、`license`、`privacy_policy`、`abstract`（含阅读指南）、`keywords`（10 项）、`ai_disclaimer`、`contribution_invitation`）。
- `wks/sections/zh/`：全部 17 节与英文源严格一一对应（`00-front.md` 至 `15-statements.md`，含 `00b-glossary.md`）。
- `article.zh.md`（4,721 词、150 条参考文献，自动生成 `## 参考文献` 与 ` [仅查阅摘要]` 标记）及 `article.zh.zip`（7 个文件：`article.zh.md`、`docs/metadata.zh.yaml` 与 5 张 `-zh.svg` 矢量图）。

## 2. 六大质量支柱核查

1. **通俗自然的人类中文表达：** 消除直译腔与多余破折号（将 10 处双破折号 `——` 改为括号、冒号或分号），`verify.py style zh` 达成 **`style: 0 tics`**。
2. **引言前术语表：** `wks/sections/zh/00b-glossary.md` 紧随 `00-front.md`、位于 `01-introduction.md` 之前，使用规范标题 **`## 核心术语与定义`**，覆盖全部 17 项核心术语。
3. **减少内部代号与机构表述统一：** 正文叙述中避免孤立代号，完整表述概念；泛指教育行政机构统一采用“负责国家教育的机构”/“国家教育主管部门”，专称机构（DfE、Ofsted、Ofqual、MEXT、NIER、WHO、NASUWT）保留准确专名。
4. **范围立场与核心导读保留：** 在 `00-front.md` 与 `01-introduction.md` 开头完整保留非普遍性、作者生命历程立场及土耳其至全球的研究意图声明；在 `00-front.md` 与 `docs/metadata.zh.yaml` 摘要中保留**阅读指南**（建议先读第 14 节）；完整翻译第 14.1 节与表 9（涵盖全部 9 条未检验命题：`T3, T4, S4, S6, P1, P6, K1, M1, X1`）。
5. **一手文献引用与图表核验：** 17 个分节与英文源的 `[@id]` 引用键集合零差异；`verify.py citations zh` 返回 **`citations: ok`**。5 张本地化图链接全部指向 `figures/fig*-zh.svg`，图注不含 `$...$` LaTeX，且无前置 `Figure N.` / `图 N.` 编号前缀。
6. **防幻觉与数值完整性：** 未杜撰任何主张、数字或文献。对 `4 千 345` 与 `逾二十五万` 做准确表达以对齐源文本格式后，`verify.py numbers zh` 返回 **`numbers: 0 paragraphs need manual review`**。人工智能使用政策与幻觉免责声明、利益冲突（UnTrap）及仅作诊断立场在 `00-front.md`、`docs/metadata.zh.yaml` 与 `15-statements.md` 三处完全同步。

## 3. 自动化核验命令输出（于 `articles/5-body-problem-in-education/` 执行）

- `verify.py citations zh` -> `citations: ok`
- `verify.py numbers zh` -> `numbers: 0 paragraphs need manual review`
- `verify.py style zh` -> `style: 0 tics`
- `verify.py build zh` -> `article.zh.md: 4721 words, 150 references`；`article.zh.zip: 7 files (article.zh.md, docs/metadata.zh.yaml, 5 SVG figures)`
