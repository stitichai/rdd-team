# rdd-team · 反向尽调专家团

> 求职者反向尽调公司/职位的系统化专家团。自包含，不依赖外部 skill 安装。

## 一句话定位

当求职者手握一个 Offer 或面试机会时，用五维框架 + 多源数据采集 + 结构化报告，
替代"刷脉脉问加班吗"的经验主义做法，做出基于证据的去/不去决策。

## 面向用户：五个问题

**① 这是什么？**
见上节。判一份公司/岗位值不值得去：五维框架（经济/政治/哲学/历史/军事）＋多源采集＋
账本式计分＋四档结论（值得去/去/谨慎去/不值得去），每条判定附证据链，零据不评分。

**② 输入要什么？**
- 必填两项：目标公司、目标职位（`orchestration.md` §输入确认要求；用户一句话快速提问时不为此追加交互轮次）。
- JD 原文与简历原文：有则**逐字原文**落盘 run_dir/input-original/（不改写、不摘要；缺失写明缺失并降级，
  不用画像填充）——规则见 `AGENTS.md` §输入原文落盘。
- 可选材料：猎头通话转录、用户口述画像。画像缺失时结论显式降级为相对判断（报告置信度节标注，不默默写软）。
- 格式：Markdown 纯文本直读，无预处理；固定输入库存与标记规则见 `inputs/README.md`。

**③ 怎么触发？**
- 触发条件（`AGENTS.md`/`orchestration.md` 现行条文）："这家公司怎么样""帮我查查XX公司""值不值得去"
  "要不要接Offer"、"背调公司""公司调查"、给出 JD 链接或表达入职前的犹豫。
- 宿主环境：真源直落——进入团队目录先读 `AGENTS.md`（治理入口），跑任务读 `orchestration.md`（编排入口）；
  `agents/` 目录不属于执行链。

**④ 产出长什么样？**
- Markdown 主报告：一页纸 TL;DR（四档结论）＋五维账本评分与逐维判断段＋翻转分析＋未验证盲区登记＋
  面试追问清单；章节规格真源＝`shared/output-spec.md`。
- HTML 决策报告：面向阅读者的渲染件，规格真源＝`shared/product-report-spec.md`；已封存卷的样例可在
  `evals/records/runs/` 各 run 的 deliverables/ 下查看（对外脱敏样例的选取与提供待发布边界拍板后落地）。

**⑤ 成本与限制？**
- 执行环境限制：见下节「执行环境限制」——境内平台不可达时口碑面空白属采集环境常态，
  不构成「公司无口碑」结论。
- 数据不足时走降级链路（闸门→Deepen 回环≤2 次→降级模式），降级模式下**禁止**给出值得去/不值得去类结论
  （`AGENTS.md` §降级策略）。
- 评测体系零第三方依赖、不需要联网（`evals/RUNBOOK.md` §环境前置）；跑任务全程不使用评测
  脚本——生产收尾自检属机制层（`tools/selfcheck.py`，规格见 `shared/selfcheck-spec.md`），
  评测脚本只在归档后核对时用。
- run_dir 绝对路径由调用方给出并落盘（`AGENTS.md` §工作轮目录），缺失时停下来索要、不自行编路径。

## 执行环境限制（能力边界）

采集面以公开可直读渠道为准：境内平台（脉脉/看准/裁判文书网等）本轮不可达，
口碑面结论受执行环境影响——口碑面空白是采集环境的常态，不构成「公司无口碑」的结论。

## 团队角色

| 角色 | 目录 | 职责 | 产出 |
|------|------|------|------|
| 编排入口 | `orchestration.md` | 触发、调度、关口、Deepen 回环、降级 | `user-input.md` |
| 数据采集员 | `skills/data-gatherer/` | TAM→SAM→SOM 分层采集，四维 + 日常描述 + 同行水位 | `raw-data/` 六个文件 |
| 评分员 | `skills/five-rater/` | 数据充分性闸门、五维评分（账本式计分）、四档判定、翻转分析 | `dimensions.md` |
| JD 解码员 | `skills/jd-decoder/` | JD 危险信号、SABC 象限、工作强度三维、人员拼图、个人利益分析 | `jd-analysis.md` |
| 撰写员 | `skills/report-writer/` | MECE 10 对、金字塔结构、一页纸 TL;DR、报告模板 | `deliverables/report.md` |

## 目录结构

```
rdd-team/
├── AGENTS.md                ← 团队治理入口（核心原则、角色、数据流转、质量标准）
├── orchestration.md         ← 编排入口（触发条件、执行时序、关口规则、Deepen 回环）
├── CHANGELOG.md             ← 修订溯源账（各锚点归宿；不随公开导出）
├── PUBLISHING.md            ← 发布规矩（唯一现行真源：边界/导出步骤/许可/登记通道）
├── PUBLISHING-RULES.md      ← 旧发布规矩（已退役，历史档案）
├── LICENSE                  ← 代码许可（MIT，*.py）
├── LICENSE-DOCS             ← 文档许可（CC BY-SA 4.0，*.md）
├── agents/                  ← 预留目录（不属于执行链，仅存 README）
├── avatars/                 ← 团队图标（仅设计资产，不参与执行）
├── inputs/                  ← 标准输入库：六份用户真实提供的岗位材料（原样冻结）
│   ├── README.md            ← 库存、标记规则、运行清单、怎么用（零代码）
│   ├── INPUT-01-xianzhi/    ← 案例 A（成长型科技）JD＋截图＋简历（A 级）
│   ├── INPUT-02-astrazeneca/ ← 案例 B（跨国制药）JD＋猎头转录＋简历＋口述画像（A 级，材料最全）
│   ├── INPUT-03-zhiyuan/    ← 案例 C（前沿科技初创）仅摘录（C 级，不可作基线）
│   ├── INPUT-04-yongzhuo/   ← 案例 D（制造控股集团）JD＋简历（A 级，缺口见其 meta）
│   ├── INPUT-05-moqi/       ← 案例 E（具身智能初创）JD 链接逐字抓取（B 级，公司名反查推定）
│   └── INPUT-06-zhiwei/     ← 案例 F（精密光学企业）JD 截图转写（B 级，简历未提供）
├── skills/
│   ├── data-gatherer/       ← 数据采集员
│   │   ├── SKILL.md
│   │   ├── STEP0-company-identification.md
│   │   └── market-research/ ← 方法论语料（vendor 副本，不参与执行）
│   ├── five-rater/          ← 评分员（完整信号项定义 C1/C2/C3 + 计分规则 + 封顶/地板）
│   │   ├── SKILL.md
│   │   └── in-depth-research/ ← 方法论语料（vendor 副本，不参与执行）
│   ├── jd-decoder/         ← JD 解码员
│   │   └── SKILL.md
│   └── report-writer/      ← 撰写员
│       ├── SKILL.md
│       └── mckinsey-research/ ← 方法论语料（vendor 副本，不参与执行）
├── shared/
│   ├── data-package-spec.md ← 四个 skill 之间的数据传递格式
│   ├── output-spec.md       ← 报告章节规格（report-writer 的权威源）
│   ├── decision-standard.md ← L3 决策标准（四档判定语义尺）
│   ├── product-report-spec.md ← HTML 决策报告渲染规格
├── tools/                   ← 机制出口自检（selfcheck.py；规格＝shared/selfcheck-spec.md）
└── evals/                   ← 评测层（不出仓，D4 §3.2）：RUN.md／RUNBOOK.md／evals.json／
                               verify_*.py／judge/／records/（12 子目录，runs/ 为 FROZEN 冻结层只读）
```

### 三个 vendor 副本：溯源存档，不参与执行

`market-research/`、`in-depth-research/`、`mckinsey-research/` 是 CatPaw 源 skill 的完整副本，
定位是**溯源存档（provenance）**——回答"这套方法从哪来"，**不回答"这次怎么做"**。判据三条：

1. **上游口径与 rdd 实质冲突**。最硬的一条是证据分级：上游
   `skills/data-gatherer/market-research/evidence-grading.md`
   按 High/Medium/Low 分，把 *press releases*、*founder claims* 判为 Low 且"never as the core conclusion"；
   而 rdd 按一手 1.0 / 二手 0.7（**含 PR 稿**）/ 三手 0.3 + 可核身份计权，PR 稿是要进账本计分的。
   同一份材料两套相反用法，作为执行语料会让 agent 收到互斥指令。
2. **父级 SKILL.md 自足**。信号项、账本、封顶、MECE 10 对、章节规格全部在父级，rdd 场景不需要回查上游。
3. **运行时读不到**。主理人 spawn 只注入父级 SKILL.md 的绝对路径，子目录不在注入清单。

**结论：`evals.json` 对这 3 个文件零覆盖是正确的，不是缺陷，不补 citation 断言。**
三个父级 SKILL.md 的 description 与正文已写明"溯源存档、不参与执行，冲突时以本文件为准"。

## 三个检查环

| 环 | 工具 | 回答的问题 | 跑法 |
|---|---|---|---|
| ① 规则 | `evals/verify_rules.py` | 四档判定算得对不对 | `python verify_rules.py` |
| ② 条文 | `evals/verify_specs.py` | 条文自己有没有写错、有无坏链、**正文有没有自带禁用词** | `python verify_specs.py` |
| ③ 产出 | `evals/verify_assertions.py` | 这一轮产出满足哪些断言 | `python verify_assertions.py --case 12 --run <run_dir>` |

环③ 是三态判定：`PASS` / `FAIL` / `NEEDS_HUMAN`（语义项，脚本不代判）+ `SKIP`（前提不成立）。
**判定者必须先跑它，再人工读**——大量断言若全靠人眼，机械可查的缺陷会反复跨轮复发。

### 环③ 自身的自测：`verify_fixtures.py`

环③ 里的 C 类检查器（`c_peer_comparison` / `c_bias_rules` / `c_blindspot` / `c_flip_path` /
`c_t5` / `c_gate_and_evidence` …）是**语义启发式正则**，靠字面猜产出者的意思。这类检查器最危险的
失效不是报错，是**该 FAIL 的地方静悄悄 PASS**——它不报，人就不会去看。

`verify_fixtures.py` 用最小样本把每个检查器的三态各钉一个锚（221 项锚点），并做两件结构审计：

| 项目 | 内容 |
|------|------|
| 负例/正例锚点 | 每个检查器三态各钉一个锚，合计 **221 项锚点**（违背 0 为通过线），锁定已知失效类型 |
| 死代码检测 | `def c_*` 未被 `CHECKS` 引用即报错——避免留下账本算术已作为断言被机械判定的错觉 |
| 覆盖率披露 | `evals.json` 214 条断言中 187 条有机械检查器（`CHECKS` 注册表 70 项），其余 27 条是语义类，运行时落 `NEEDS_HUMAN`。这是**如实披露**不是缺陷，但不能让它悄悄膨胀 |

跑法：`python evals/verify_fixtures.py`（退出码 1 = 有违背）。**改了环③ 的正则就必须重跑**。
夹具写在内存里、运行时落临时目录，绝不碰 `evals/records/runs/`。

> 修订溯源：见 `CHANGELOG.md §c-class-fixture-anchor`

## 面向迭代者：北极星与护栏

### 北极星指标（定稿）

**主指标：证据可溯源率**——每条评分与判定都能回溯到冻结层证据行。它是候选四度量中唯一被判定门禁**逐轮机械强制**的度量：每条 verdict 结论必须携带 {file, line, quote} 且引文逐字回读命中，否则判定无效（`evals/judge/JUDGE.md`、`evals/verify_verdicts.py`）。回答「rdd-team 变好了吗」的第一问永远是：结论是否仍然可查证。

**护栏副指标（三项，防主指标失真）**：

| 护栏 | 回答的问题 | 现行机制落点 |
|---|---|---|
| 判定翻转率 | 结论变化是随证据还是随口径漂移 | `evals/verify_verdicts.py` 翻转归因（evidence-differs / standard-drifted / standard-version-changed）与复发聚合 |
| 评分噪声带宽 | 同一证据重评分的分差是否收敛 | 评分方差分解记录（records 内 DECOMP 报告）与后续复测专项 |
| L3 决策有用性回放 | 尺子对历史结论有没有真实约束力 | `evals/acceptance-standard.md` §二 L3（改档 ≥1/3 才算有约束力）＋ 回放报告（`evals/records/cases/`） |

宣称纪律：引用主指标或护栏的对外表述，读数只能来自有效判定或已入库记录，不得手写数字（同 `evals/records/iterations/case-status.md` 状态列口径）。

### Invariants 总表（每条一行＋真源锚点，不复制全文）

| 不变量 | 真源锚点 |
|---|---|
| 不是从造船，是组网 | `AGENTS.md` §核心原则 |
| 先深后广 | `AGENTS.md` §核心原则 |
| 零据不评分（铁律） | `AGENTS.md` §核心原则 |
| 证据先行 | `AGENTS.md` §核心原则 |
| 深度优先于广度 | `AGENTS.md` §核心原则 |
| 缺口诚实标注 | `AGENTS.md` §核心原则 |
| 报告跟着证据走 | `AGENTS.md` §核心原则 |
| 分析什么，就用什么信息（铁律） | `AGENTS.md` §核心原则 |
| 三权分立：判定者≠产出者≠派发者 | `AGENTS.md` §三条红线 ＋ `evals/RUNBOOK.md` §八 硬约束 3 |
| 记录只增不改 | `AGENTS.md` §三条红线 ＋ `evals/RUNBOOK.md` §八 硬约束 7 |
| 不得通过改尺子消除 FAIL | `AGENTS.md` §三条红线 ＋ `evals/RUNBOOK.md` §路径 C 改口径纪律 |
| 冻结层只读 | `evals/records/runs/FROZEN.md` 头注 ＋ `evals/RUNBOOK.md` §环境前置 |

### 迭代工作流入口

| 想做什么 | 入口 |
|---|---|
| 只看现状、体系有没有坏 | `evals/RUNBOOK.md` 路径 A |
| 验收一份新产出 | `evals/RUNBOOK.md` 路径 B（机械层→独立判定→门禁→回填状态表） |
| 把语义缺陷沉淀成检查器 | `evals/RUNBOOK.md` 路径 C（四道关：复现→函数→锚点→变异） |
| 改规则条文或产出规格 | `AGENTS.md` §权限矩阵 ＋ `evals/RUNBOOK.md` 路径 D（新 run＋历史回放双验证） |
| 固定输入复跑 | `evals/RUNBOOK.md` 路径 E（三固定，一变化） |
| 产出封存 | `orchestration.md` §产出完成三步 ＋ `evals/judge/dispatch.md` §1（追加登记＋档案仓 commit 锚定，两步缺一不可） |

### Known Limitations 与 Roadmap（不涉密版，只写条目与状态）

| 条目 | 状态 |
|---|---|
| 单平台输入专项：用例 11 的 single-platform-downgraded 断言缺单平台输入的端到端覆盖 | 待构造输入＋生产 run＋独立判定（缺口登记见 `evals/records/iterations/case-status.md`） |
| 评分者方差复测：同语料双盲重评分实验已记录单维方差存在；计分锚点化后是否收敛待验证 | 待另立双盲/三重评分复测专项 |
| 机械覆盖上限：214 条断言中 187 条机械可判、27 条语义类落 NEEDS_HUMAN | 如实披露口径，随语义→机械闭环逐轮收敛 |
| 一次性执行产线约束（MC-065）回归覆盖 | 条文已建立，专项回归待补强 |

## 真源声明

**本目录（`Teams/rdd-team/`）是 rdd-team 的唯一真源**，所有修改直接在本目录进行。

> 修订溯源：见 `CHANGELOG.md §truth-source-decision`

## 分发形态：仅真源

**本目录是唯一存在形态。插件形态已卸载，不再维护。**

- 宿主机上不再有 rdd-team 插件：
  - 市场源 `plugins/rdd-team/` — 已删除
  - 缓存 `cache/my-experts/rdd-team/` — 已删除
  - `installed_plugins.json` 与 `marketplace.json` 的对应条目 — 已移除
  - 同市场下另外三个插件（`ai-insight-team` / `deep-research-expert` / `knowledge-director`）未受影响
- 6 个图标 png 已拷回本目录 `avatars/`，**仅设计资产，不参与执行**

**为什么废弃**：真源直落跑是唯一实际用法，插件形态从未被调用过。而且插件包长期缺 `orchestration.md`，
包内 `AGENTS.md` 多处引用它——**编排入口指向一个不存在的文件，本来就跑不通**。
维护两套的唯一结果是：每次改动都要记得同步，漏同步就漂移，且没有任何检查能发现漂移。

**将来若要恢复插件形态**，从本目录重新打包，必须满足两条：
1. 补齐插件清单文件与 marketplace 条目
2. **逐条核对 `AGENTS.md` 引用的文件都在包内**

> `inputs/`（含简历，涉隐私）与 `evals/`（评测资产）**不随包分发**，
> 这是 `AGENTS.md` 已定的边界，与插件是否存在无关。

## 自包含状态

本目录已完成自包含改造：
- 三个 CatPaw 源 skill 的完整副本已收入各自 skill 目录下
- 不依赖外部 CatPaw skill 安装即可独立运行
- `orchestration.md` 声明："自包含、可交付、不需要外部 skill 依赖"

## 评测

`evals/records/runs/` 为 FROZEN 只读证据层。详见 `evals/records/runs/FROZEN.md`。

## License

- 代码（`*.py` 脚本）：MIT —— 见 `LICENSE`
- 文档（`*.md` 规则、规格、判据、手册）：CC BY-SA 4.0 —— 见 `LICENSE-DOCS`
- 不随公开导出的内容（白名单边界与导出步骤见 `PUBLISHING.md`）：`inputs/`（用户原始材料，含 PII）、
  `evals/records/`（运行记录与真实实体叙事）、`CHANGELOG.md`（内部溯源账）、
  三个 vendor 方法论语料（版权未确认，维持排除）
