# 本目录不属于执行链

**真源唯一的执行规格是这五处**：

```
AGENTS.md  →  orchestration.md  →  skills/*/SKILL.md  →  shared/*.md
```

具体来说：跑一次尽调时，读 `AGENTS.md`（治理与铁律）→ `orchestration.md`（Step 1–5 时序与自查门）
→ `skills/data-gatherer/` `skills/five-rater/` `skills/jd-decoder/` `skills/report-writer/` 的 `SKILL.md`
→ `shared/data-package-spec.md` 等格式定义。**没有第二入口。**

## 为什么这里空了

本目录曾经放过五个 agent 定义（`rdd-team-team-lead.md` 及四个成员）。
那份 `rdd-team-team-lead.md` 里有一套 `Phase 1–5` 的 SOP，和 `orchestration.md` 的 `Step 1–5`
**描述的是同一件事，却用了两套编号**，而且要求 `spawn` 子代理、`SendMessage` 回传——
真源直落跑时根本不加载它。结果是：**改它不生效，但看起来像执行依据**。

同一个词还撞了第三次：`skills/data-gatherer/STEP0-company-identification.md` 里的
`Phase 1–5` 指的是**公司识别**（属性提取→候选推断→JD比对→锁定→流转 TAM），
和主理人 SOP 的 `Phase 1`（输入确认）含义完全不同。

因此该目录已清空。历史内容在 git 里可查（`git log -- agents/`）。

## 如果确实要用插件形态

agent 定义维护在插件市场源，**不在本仓库**。若将来要在本仓库维护，
必须先做到三条，否则不要放进来：

1. 编号与 `orchestration.md` 的 `Step` 对齐，不另起一套 `Phase`
2. 文件头写死"派生文件，规则源头是 `orchestration.md` 与 `skills/*/SKILL.md`，此处不得新增规则"
3. 内容只保留派发指令，不重复 SKILL.md 已有的方法论

判断一份文件是不是执行依据，看 `AGENTS.md` §文件四类的表格：
**功能文档 = `skills/**`、`shared/*.md`、`orchestration.md`、`AGENTS.md`、`README.md`。不在这个清单里的，都不是。**
