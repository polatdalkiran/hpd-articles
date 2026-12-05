# 简体中文学术术语表（`geoint-new-framework-proposal`）

本术语表旨在确保 `article.zh.md` 与 `docs/metadata.zh.yaml` 在翻译过程中保持学术术语统一、概念边界清晰、英文核心缩写与模型代号原样保留。

## 1. 核心架构与七大定义术语（`D1`–`D7`）

| 英文原术语 | 简体中文标准译法 | 保留缩写 / 代号 | 说明与语境边界 |
| :--- | :--- | :--- | :--- |
| Geointelligence / Geospatial Intelligence | 地理空间情报 | `GEOINT` | 统称性上层领域概念 |
| Geographic Intelligence (Foundational GEOINT) | 地理情报（基础 GEOINT） | `D1` / `GEOINT` | 金字塔第一层；面向静态与半静态自然及人工地理实体 |
| Spatial Intelligence (Dynamic GEOINT) | 空间情报（动态 GEOINT） | `D2` / `GEOINT` | 金字塔第二层；面向活体行为体、移动平台与可重定位战术目标 |
| Target Intelligence (Decision-Grade GEOINT) | 目标情报（决策级 GEOINT） | `D3` / `GEOINT` | 金字塔第三层（塔尖）；面向全源验证、置信度评估与指挥决策支持 |
| Three-Tier Pyramid and Asymmetric Bidirectional Service Architecture | 三层金字塔与非对称双向服务架构 | `D4` | 向上开放标准化数据供给（推），向下受密级管控的按需采集请求（拉） |
| Geospatial Artificial Intelligence | 地理空间人工智能 | `GeoAI` / `D5` | 跨层级空间显式多模型、多智能体领域专用 AI 架构 |
| Predictive Geospatial Intelligence | 预测性地理空间情报 | `Predictive GEOINT` / `D6` | 耦合 GeoAI 与确定性物理、统计及条令模型的闭环时空推演学科 |
| Counter-Geospatial Intelligence | 反地理空间情报 | `Counter-GEOINT` / `D7` | 双模态防护与反欺骗学科，抵御物理诱饵、数字污染、地理空间干扰与机器人投毒 |

## 2. GeoAI 分层模型、本体与神经符号概念

| 英文原术语 | 简体中文标准译法 | 保留缩写 / 代号 |
| :--- | :--- | :--- |
| Geospatial-Aware VLLM MoE Architecture | 地理空间感知视觉大语言模型混合专家架构 | `GAVLLM / GSLM / GNLM` / `MoE` |
| `GAVLLM` (Cloud Based) | 云端地理空间感知视觉大语言模型 | `GAVLLM` |
| `GSLM` (Mobile) | 移动端/战术边缘地理空间小语言模型 | `GSLM` |
| `GNLM` (Edge) | 嵌入式传感器边缘地理空间纳米语言模型 | `GNLM` |
| Sentinel Expert | 哨兵专家 | `GAVLLM-S (Sentinel)` |
| Deterministic Geodetic Kernel | 确定性大地测量内核 | — |
| Retrieval-Augmented Generation | 检索增强生成 | `RAG` |
| Foundation Data | 基础地理空间数据 | `Foundation Data` |
| Chessboard Analogy | 棋盘类比 | — |
| Geointelligence Spectrum | 地理空间情报谱系 | — |
| Decision Point | 决策点 | — |
| Definition Coverage Matrix | 定义覆盖矩阵 | — |
| Folksonomy / Controlled Vocabulary | 公众分类法 / 受控词表 | — |
| Taxonomy / Data Model / Semantic Model | 分类体系 / 数据模型 / 语义模型 | — |
| Ontology (TBox: Terminological Box) | 本体（术语框 `TBox`） | `TBox` |
| Knowledge Graph (ABox: Assertional Box) | 知识图谱（断言框 `ABox`） | `ABox` |
| Open-World Assumption | 开放世界假设 | `OWA` |
| Closed-World Assumption | 封闭世界假设 | `CWA` |
| Neuro-symbolic AI | 神经符号人工智能 | — |
| Geospatial-aware vision models | 地理空间感知视觉模型 | — |

## 3. 反地理空间情报、条令、情报学科与标准术语

| 英文原术语 | 简体中文标准译法 | 保留缩写 / 代号 |
| :--- | :--- | :--- |
| Geospatial jamming | 地理空间干扰 | — |
| Deepfake geography | 深度伪造地理 | — |
| OSINT bot poisoning / bot-trolling | 开源情报机器人投毒 / 机器人恶意诱导 | `OSINT` |
| Activity-Based Intelligence | 基于活动的情报 | `ABI` |
| Object-Based Production | 基于对象的生产 | `OBP` |
| Structured Observation Management | 结构化观测管理 | `SOM` |
| Collateral Damage Estimation | 附带毁伤评估 | `CDE` |
| Joint Target List / Restricted Target List / No-Strike List | 联合目标清单 / 限制目标清单 / 禁打清单 | `JTL` / `RTL` / `NSL` |
| Desired Mean Point of Impact | 期望平均弹着点 | `DMPI` |
| Rules of Engagement | 交战规则 | `ROE` |
| Law of Armed Conflict / International Humanitarian Law | 武装冲突法 / 国际人道法 | `LOAC/IHL` |
| Responsibility Assignment Matrix | 责任分配矩阵 | `RACI` |
| Size, Weight, and Power | 体积、重量与功耗 | `SWaP` |
| Denied, Degraded, Intermittent, and Limited | 拒止、降级、间歇与受限 | `DDIL` |
| Global Geodetic Reference Frame | 全球大地测量参考框架 | `GGRF` |
| 14 Global Fundamental Geospatial Data Themes | 14 项全球基础地理空间数据主题 | `UN-GGIM` |
| Battlefield environment support (*zhanchang huanjing baozhang*) | 战场环境保障（*zhanchang huanjing baozhang*） | — |
| Reconnaissance-fire delivery system / reconnaissance-strike complexes | 侦察-火力打击系统 / 侦察-打击综合体 | — |
| Mass precision strike | 大规模精确打击 | — |

## 4. 原样保留之规范英文缩写、模型与标准代号

以下缩写与代号在全篇译文中保持英文原样：
`GEOINT`, `GeoAI`, `GAVLLM`, `GSLM`, `GNLM`, `GAVLLM-S (Sentinel)`, `D1`–`D7`, `H1`–`H5`, `TBox`, `ABox`, `OWA`, `CWA`, `OGC`, `ISO/TC 211`, `UN-GGIM`, `IHO`, `GGRF`, `ABI`, `OBP`, `SOM`, `JTL`, `RTL`, `NSL`, `CDE`, `DMPI`, `RACI`, `SWaP`, `DDIL`, `LOAC/IHL`, `PNT`, `SAR`, `EO/IR`, `GMTI`, `IMINT`, `SIGINT`, `HUMINT`, `OSINT`, `ConvLSTM`, `ViT`, `CNN`, `ViEWS`, `PRIO-GRID`。
