# rdd-team · 发布规矩（PUBLISHING）

> **现行发布规矩唯一真源**（2026-11-22 起替代 `PUBLISHING-RULES.md`，旧文件退役保留历史档案）。
> 本文件回答三件事：仓内什么状态、公开导出什么、怎么导出。
> 「对外发布（GitHub 导出）」是独立动作，须教研方另行放行——本文件落地不构成任何对外发布。

---

## 一、口径现状与历史作废

| 事项 | 现行口径 | 旧口径与作废依据 |
|---|---|---|
| `evals/records/` 是否入库 | **全量入库**（2026-11-10 起冷归档改版；以 `.gitignore` 头注为准绳） | 旧规矩一「records 全排除」作废——改版 commit `17e44fd`/`3fc9e31` |
| 仓库结构 | 单仓（外层档案仓） | 旧规矩四「双仓分工」作废——内层团队仓 2026-11-01 整体退役（归档 `D:\_retired-rdd-team-skeleton-git-20261101`，HEAD `52622fa`；退役注记见旧文件文末） |
| 三物分离、清理自检 | **现行效力并入本文件 §五** | 原 PUBLISHING-RULES 规矩二/规矩三（内容不变，真源换位） |
| 发布物边界与导出 | 本文件 §二/§三/§四 | 旧规矩一的「对外发布」指向由本文件接替 |

**核心关系：仓内入库 ≠ 公开导出。** 仓内按 `.gitignore` 实测全量跟踪（含 records/，冻结层证据链完整是仓内宣称的基础）；公开导出按 §二 白名单过滤，只发生在导出动作中，不触碰仓内任何文件。

## 二、发布物边界（D1 裁定：骨架白名单导出）

### 出仓白名单（逐项）

| 类别 | 内容 |
|---|---|
| 主文档 | `AGENTS.md`、`orchestration.md`、`README.md`、`PUBLISHING.md` |
| 许可 | `LICENSE`（代码 MIT）、`LICENSE-DOCS`（文档 CC BY-SA 4.0） |
| skills/ | `skills/data-gatherer/SKILL.md`、`skills/data-gatherer/STEP0-company-identification.md`、`skills/five-rater/SKILL.md`、`skills/jd-decoder/SKILL.md`、`skills/report-writer/SKILL.md`（各 vendor 子目录排除） |
| shared/ | `data-package-spec.md`、`output-spec.md`、`decision-standard.md`、`product-report-spec.md`、`selfcheck-spec.md` |
| 附带 | `agents/README.md`（预留目录说明） |

> 裁定留痕（2026-12-20 用户裁定）：`avatars/` 移出白名单、不再出仓——设计资产非机制内容，公开仓不承载；线上已存快照经 `git filter-repo` 从全部历史提交中抹除并 force-push 重写历史（一次性明示授权，§十「不改写历史」常规破例），本地真源 avatars/ 目录一并删除。

### 一律不出仓

| 内容 | 缘由 |
|---|---|
| `inputs/`（README 导航除外） | 用户原始材料，含简历原件（PII） |
| `evals/records/`（全部 12 子目录） | 运行记录与真实实体叙事（run 产出件、判定、审计、案例） |
| `evals/`（评测层全量，不出仓） | eval/RSI 外置拍板（D4 §3.2；§3.1 物理位置回迁 `rdd-team/evals/`）：机制仓不发布评测资产 |
| `CHANGELOG.md` | 内部溯源账，含历史事故叙事与时间线（见 §七） |
| `skills/*/market-research/`、`in-depth-research/`、`mckinsey-research/` | vendor 语料，版权未确认（见 §六） |
| `__pycache__/`、`_tmp*`、`_*.py` 等缓存与临时件 | 非仓库结构内容 |

**INPUT-NN-\<slug\> 库存编号说明**：主文档中以 `INPUT-01`~`INPUT-06` 编号＋目录 slug 指代固定输入库存；导出时随骨架出仓的只是这些编号 token，其指向的材料本体（原文/简历/转录/画像）一律不出仓。若教研方要求 token 也抽象化（去 slug 化），另立改写轮执行，不在本规矩默认范围。

## 三、records 已入库与「公开导出时再过滤」的关系

1. 仓内现状：`evals/records/` 自 2026-11-10 起全量入库（`17e44fd`），`FROZEN.md` 正常跟踪、封存不需要 `add -f`；冻结层完整性（篡改 0/缺失 0/未登记 0）是仓内一切宣称的证据基础。
2. 导出过滤：白名单机制只作用于导出打包（§四），产出的公开仓不含 records/；**仓内文件不因导出边界而改写、删除或降权**——删仓内文件来「准备发布」是禁手。
3. 矛盾消除：旧规矩一把「records 不出仓」写成了「records 不入库」，与冷归档改版冲突；本文件把两者拆开——**入库看 `.gitignore`，出仓看本文件白名单**。

## 四、导出操作步骤（放行后执行）

> 本节是操作定义，不触发执行。实际创建远端并 push 属独立放行动作。

1. **建 staging**：从 rdd-team 白名单子集直接 archive，不需独立 staging 目录（D5 撤销「仓库外新建独立目录」形态）；archive 输出落系统临时目录即可，解包后按第 3 步电池扫描。
2. **白名单提取**（显式路径打包；未跟踪件——vendor 副本、inputs/、缓存——自动排除）：

   ```bash
   git -C "D:/AI-Assets-Archive" archive --format=tar -o "<staging>/export.tar" HEAD -- \
     02-Expert-Teams/Teams/rdd-team/AGENTS.md \
     02-Expert-Teams/Teams/rdd-team/orchestration.md \
     02-Expert-Teams/Teams/rdd-team/README.md \
     02-Expert-Teams/Teams/rdd-team/PUBLISHING.md \
     02-Expert-Teams/Teams/rdd-team/LICENSE \
     02-Expert-Teams/Teams/rdd-team/LICENSE-DOCS \
     02-Expert-Teams/Teams/rdd-team/agents \
     02-Expert-Teams/Teams/rdd-team/shared \
     02-Expert-Teams/Teams/rdd-team/skills/data-gatherer/SKILL.md \
     02-Expert-Teams/Teams/rdd-team/skills/data-gatherer/STEP0-company-identification.md \
     02-Expert-Teams/Teams/rdd-team/skills/five-rater/SKILL.md \
     02-Expert-Teams/Teams/rdd-team/skills/jd-decoder/SKILL.md \
     02-Expert-Teams/Teams/rdd-team/skills/report-writer/SKILL.md \
   ```

   解包后以 `02-Expert-Teams/Teams/rdd-team/` 层为公开仓根；`git ls-files`（在公开仓 init 后）与 §二 清单逐项核对一致。
3. **导出前扫描电池**（对 staging 全目录跑，应零命中；命中即停、逐条裁定后重扫）：

   ```bash
   # 真实实体名（中/拉丁），含历史事故涉名与全部库存实体
   # 多义词收窄为全名防子串误报：字节→字节跳动（「字节数/逐字节」类技术用语误报，F1）；
   # 赢合→赢合科技、智元→智元机器人（理论碰撞形态「双赢合并」「智能单元」类，防御性收窄）。
   # 美团保持原词：全名即二字，无法延长；理论碰撞形态（「北美团购」类）骨架内零命中，
   # 出现时走裁定留痕。本行自身含实体名属已知自匹配，裁定为登记级例外。
   grep -rEn "先导智能|阿斯利康|赢合科技|智元机器人|Stripe|美团|字节跳动|宫晨瑜|何爱彬|J17190|永卓|墨奇|致微|万益特|Accelleron" "<staging>/" || echo "实体名扫描：零命中"
   # PII：手机号 / 邮箱
   grep -rEn "1[3-9][0-9]{9}|[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}" "<staging>/" || echo "PII 扫描：零命中"
   # 日期戳叙事抽查（同 verify_specs C9 族）
   grep -rEn "2026-1[0-9]-[0-9]{2}" "<staging>/" --include="*.md" || echo "日期戳抽查：零命中"
   ```

   登记级例外（许可文件中的年份、§二 INPUT-NN slug token 等）须在导出轮报告中逐条裁定留痕，不得静默放行。
4. **公开仓成形**：staging 内 `git init`＋首笔 commit；`git log` 首笔提交信息只写事实（不含内部事故叙事）。
5. **远端与 push**：创建 GitHub 仓并 push＝教研方另行明示授权的独立动作；未授权前 staging 仅存本地。

## 五、三物分离与清理自检（沿用原规矩二/三效力）

- **R1 禁案例**：主规则文档禁止真实公司名/人名/岗位编号/绑死具体公司的财务数字——整段迁 `evals/records/cases/`，不做抽象化；个人身份信息整段删除、不入任何档案。唯一豁免：`evals/evals.json` 的 `prompt` 字段用抽象描述。
- **R2 禁历史叙事**：主规则文档只写「规则是什么＋机理」，日期戳标注、版本考古、事故叙事、修订记录块一律迁 `CHANGELOG.md` 对应锚点。功能性日期（生效日、退役注记）除外。
- **R3 关联引用**：迁出后在原位置写一行死链引用（案例→`evals/records/cases/<语义名>.md`；溯源→`CHANGELOG.md §<锚点名>`）——公开读者据此知道依据存在。
- **R4/R5 归宿与判别**：规则＋机理留主文档；实例化案例入 cases/；溯源入 CHANGELOG。一句话判别：「封顶取 0.65 因为 0.60 会自相矛盾」是机理，保留；「因为某日实测发现」是溯源，迁出。
- **R6 防漂移**：防漂移靠 `evals/evals.json` 断言＋verify_*.py 回归，不靠主文档堆案例。
- **清理自检（PR 前必过）**：真实实体名、PII、日期戳、历史叙事四类 grep 扫描（电池同 §四第 3 步）；任一不通过＝清理未完成，禁止提交。
- 原规矩二/三全文见退役文件（历史档案）；本节与其冲突时以本节为准。

## 六、vendor 语料处置（D2 裁定：排除）

- 三份 vendor 方法论副本（`market-research/`、`in-depth-research/`、`mckinsey-research/`）**维持 `.gitignore` 排除，不随发布物出仓**。
- 缘由：版权未确认；且上游证据分级与 rdd 口径直接互斥，三份副本本就不参与执行（见 `AGENTS.md` §三个 vendor 副本）。
- 将来若取得授权或原创重写：须先过 §四扫描电池，再修订本节与 README 对应节——均属新授权事项。

## 七、CHANGELOG 公开口径（D1 裁定：不出仓）

- `CHANGELOG.md` 含历史事故叙事与内部时间线，定性为内部档案：**仓内保留（只增不改），公开导出不含**。
- 主文档按 R3 写「修订溯源：见 CHANGELOG.md §锚点」死链引用；公开读者据此知道依据存在、但依据因含真实实体信息不随公开仓分发——这是制度诚实，不是缺陷。

## 八、登记通道与既知状态

- **封存两步**：`--seal` 追加登记＋档案仓 commit 锚定，缺一不可（判定侧依赖见 `evals/judge/dispatch.md` §1；产出完成三步与封存两步定义真源见 `orchestration.md`）。
- **补件登记**：渲染件等封存后落盘件走「补件登记段＋commit 锚定」；工具通道被封存前审计门（B6）拒绝时，须教研方**逐次授权**后手工追加并在 note 留痕（先例 commit `0cd218b`）。
- **既知状态（r3 卷）**：`20261117_rdde-yongzhuo-r3` 的 pre-seal-audit.md 为 B6 固定模板施行前的旧叙事格式（缺 ⑤/`auditor:` 两项），该卷**不可经 --seal/--reseal 工具通道重封**（2026-11-22 裁定：不改封存件、不改门禁）；该卷任何未来登记一律走手工补件授权通道。
- **流程纪律**：「提交信息声称的内容与实际 diff 一致」列为封存类提交的前置核对项（条文真源见 `orchestration.md` §产出完成三步→封存两步；溯源锚 `evals/records/audits/release-cleanup-20261122.md` §13 第 5 条）。

## 九、License 落地（D2 裁定）

| 对象 | 许可 | 文件 |
|---|---|---|
| 代码（`*.py` 脚本） | MIT | `LICENSE` |
| 文档（`*.md`：规则/规格/判据/手册） | CC BY-SA 4.0 | `LICENSE-DOCS` |

- 两许可互不冲突；README §License 节为对外映射表。
- 不出仓内容（§二）不随发布物分发，不在许可覆盖范围内；vendor 语料维持排除。

## 十、再导出（快照更新）

> 公开仓是机制白名单的**快照序列**，不是镜像：机制演进后按本节追加新一笔快照，历史快照不改写。

1. **触发条件**：§二 白名单内的机制文件实质演进，且对应验收卡通过后，方可再导出；纯 `evals/`／`rsi/`／records 演进不触发（白名单外——机制仓不发布评测资产，§二口径）。
2. **操作**：重跑 §四 第 2 步 archive 命令（白名单路径以 §二 现行清单为准）→ 第 3 步扫描电池零命中（登记级例外逐条裁定留痕）→ 在**既有公开仓**解包更新后**追加**一笔 commit，信息格式 `re-export <日期>`；公开仓保留快照序列——**不 force push、不改写历史**。
3. **授权边界**：private 快照的例行再导出，可由执行方在验收通过后执行；**可见性变更（private→public）与远端变更（新建/更换远端）仍属用户明示授权事项**——延续 §四 第 5 步「独立放行动作」精神，本节落地不构成任何此类授权。
4. **前后核对**：每次再导出前后各跑一次 `git ls-files` 对账（与 §二 清单逐项一致）；白名单本身增减属机制演进，须先修订 §二 再执行再导出。
