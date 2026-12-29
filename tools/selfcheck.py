# -*- coding: utf-8 -*-
"""机制出口自检（selfcheck）——生产收尾第①步的机械文件核对。

规格真源：shared/selfcheck-spec.md（两处手写、同步修改，漂移即规格失真）。
范围（仅五项，不含断言判定语义——产出质量核对属评测层，归档后只读执行）：
  1. 文件白名单（在场/空文件/关键节/正文关键项）
  2. 盘点行形态（culture-reputation 标准机器可读行，状态三值枚举）
  3. 账本算术最小自检（加权分列可解析数值之和 vs 陈述起评/合计/最终分，容差 0.01）
  4. 输入原文目录在场且非空
  5. （并入 1）关键节与正文关键项

用法：
  python tools/selfcheck.py --run <run 目录路径> [--out <报告路径>]
  python tools/selfcheck.py --selftest          # 内置负例/正例（空输入自检）
退出码：全过 0 ／ 有不通过项 1 ／ 用法错误 2。
本工具对 run 目录零写入（只读）。
"""
import argparse
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# ---------------------------------------------------------------------------
# 文件白名单（与 shared/selfcheck-spec.md §二 同源——两处手写、同步修改）
# sections = 关键节（标题行须含关键词）；body_kws = 正文关键项（正则全文搜索）
# ---------------------------------------------------------------------------
REQUIRED_FILES = [
    {"path": "PROVENANCE.md", "src": "orchestration.md 全局 Step 1 第 0 项", "sections": []},
    {"path": "user-input.md", "src": "orchestration.md §输入确认",
     "body_kws": [r"实体锚", r"本轮必须交付|必交付三样"]},
    {"path": "input-original/", "src": "orchestration.md §输入原文落盘（强制）", "dir": True},
    {"path": "run-meta.md", "src": "AGENTS.md §工作轮目录（run-meta 四项）",
     "body_kws": [r"输入指纹", r"规则版本", r"模型", r"本轮唯一变量"]},
    {"path": "raw-data/_entity-anchor.md", "src": "orchestration.md §三项设定 第 3 条", "sections": []},
    {"path": "raw-data/_collection-checklist.md", "src": "orchestration.md §三项设定 第 3 条", "sections": []},
    {"path": "raw-data/hiring-signals.md", "src": "data-gatherer/SKILL.md §4a",
     "sections": ["时效性标注"]},
    {"path": "raw-data/culture-reputation.md", "src": "data-gatherer/SKILL.md §4b",
     "sections": ["时效性标注"]},
    {"path": "raw-data/personnel-data.md", "src": "data-gatherer/SKILL.md §4c",
     "sections": ["时效性标注"]},
    {"path": "raw-data/company-fundamentals.md", "src": "data-gatherer/SKILL.md §4d",
     "sections": ["时效性标注"]},
    {"path": "raw-data/daily-routine.md", "src": "data-gatherer/SKILL.md §4e（无 JD 记不适用）",
     "sections": ["时效性标注"]},
    {"path": "raw-data/peer-benchmark.md", "src": "data-gatherer/SKILL.md §4f",
     "sections": ["时效性标注"]},
    {"path": "evidence-table.md", "src": "five-rater/SKILL.md Step 3", "sections": []},
    {"path": "dimensions.md", "src": "five-rater/SKILL.md Step 4/6/6.5",
     "sections": ["数据充分性闸门", "五维", "账本", "四档判定"]},
    {"path": "jd-analysis.md", "src": "jd-decoder/SKILL.md Part 2.3/3/4/2.5",
     "sections": ["2.3", "人员拼图", "薪酬专项分析", "WLB 评估", "Part 2.5"]},
    {"path": "deliverables/report.md", "src": "output-spec.md 报告结构",
     "sections": ["TL;DR", "MECE", "五把尺子", "四问", "未验证盲区", "附录"]},
    {"path": "GAPS-CANONICAL.md", "src": "five-rater 盲区登记／report 盲区投影唯一事实源",
     "sections": []},
]

# 盘点行（格式定义真源＝skills/data-gatherer/SKILL.md §4b；状态三值枚举必填）
PAN_RE = re.compile(r"^盘点:\s*平台=(\S+)\s+正面=(\d+)\s+负面=(\d+)\s+状态=(\S+)\s*$")
PAN_STATUS = {"达标", "确认无该类样本", "门槛未达"}

DEC = r"-?\d+(?:\.\d+)?"


def check_files(run_dir: Path):
    problems, rows = [], []
    for item in REQUIRED_FILES:
        rel, src = item["path"], item["src"]
        if item.get("dir"):
            d = run_dir / rel
            if not d.is_dir():
                problems.append(f"缺目录 {rel}（{src}）")
                rows.append((rel, "缺失", src))
            elif not any(d.iterdir()):
                problems.append(f"空目录 {rel}（{src}）")
                rows.append((rel, "空目录", src))
            else:
                rows.append((rel, f"存在（{len(list(d.iterdir()))} 个文件）", src))
            continue
        p = run_dir / rel
        if not p.exists():
            problems.append(f"缺文件 {rel}（{src}）")
            rows.append((rel, "缺失", src))
            continue
        try:
            txt = p.read_text(encoding="utf-8")
        except Exception as e:
            problems.append(f"读取失败 {rel}：{e}")
            rows.append((rel, "读取失败", src))
            continue
        if not txt.strip():
            problems.append(f"空文件 {rel}（{src}）")
            rows.append((rel, "空文件", src))
            continue
        missing_secs = [kw for kw in item.get("sections", [])
                        if not any(kw in l for l in txt.splitlines() if l.strip().startswith("#"))]
        missing_body = [kw for kw in item.get("body_kws", [])
                        if not any(re.search(kw, l) for l in txt.splitlines())]
        if missing_secs and missing_body:
            problems.append(f"{rel} 缺关键节：{'；'.join(missing_secs)}；缺正文关键项：{'；'.join(missing_body)}")
            rows.append((rel, f"缺关键节 {'；'.join(missing_secs)}；缺正文关键项 {'；'.join(missing_body)}", src))
        elif missing_secs:
            problems.append(f"{rel} 缺关键节：{'；'.join(missing_secs)}")
            rows.append((rel, f"缺关键节 {'；'.join(missing_secs)}", src))
        elif missing_body:
            problems.append(f"{rel} 缺正文关键项：{'；'.join(missing_body)}")
            rows.append((rel, f"缺正文关键项 {'；'.join(missing_body)}", src))
        else:
            rows.append((rel, "存在且关键节齐", src))
    return problems, rows


def check_pan_line(run_dir: Path):
    """口碑盘点行形态核对（机制层：只核标准行形态与状态枚举）。"""
    problems, rows = [], []
    p = run_dir / "raw-data" / "culture-reputation.md"
    if not p.exists():
        rows.append(("口碑盘点行", "SKIP：文件缺失（白名单核对另报）", "selfcheck-spec §一.4"))
        return problems, rows
    txt = p.read_text(encoding="utf-8")
    lines = [l.rstrip() for l in txt.splitlines() if l.strip()]
    pan = [l for l in lines if l.startswith("盘点:")]
    if not pan:
        problems.append("culture-reputation.md 无标准盘点行（每平台小节末行必填，散文式收口不构成收口）")
        rows.append(("口碑盘点行", "FAIL：无标准行", "selfcheck-spec §一.4"))
        return problems, rows
    for l in pan:
        m = PAN_RE.match(l)
        if not m:
            problems.append(f"盘点行形态不合规（缺状态字段或格式漂移）：{l}")
            rows.append(("口碑盘点行", f"FAIL：形态不合规——{l}", "selfcheck-spec §一.4"))
            continue
        status = m.group(4)
        if status not in PAN_STATUS:
            problems.append(f"盘点行状态枚举外：{status}（三值：达标/确认无该类样本/门槛未达）")
            rows.append(("口碑盘点行", f"FAIL：状态枚举外 {status}", "selfcheck-spec §一.4"))
    if not problems:
        rows.append(("口碑盘点行", f"标准行齐（{len(pan)} 行，状态枚举合法）", "selfcheck-spec §一.4"))
    return problems, rows


def _ledger_blocks(dim_txt: str):
    """按 ### 标题切账本块（含校正记录节内的经济账本）。"""
    blocks, cur, name = [], None, None
    for l in dim_txt.splitlines():
        if l.startswith("###") and "账本" in l:
            if cur is not None:
                blocks.append((name, cur))
            name, cur = l.strip().lstrip("#").strip(), []
        elif cur is not None:
            cur.append(l)
    if cur is not None:
        blocks.append((name, cur))
    return [(n, ls) for n, ls in blocks if n]


def check_ledger_arithmetic(run_dir: Path):
    """账本算术最小自检（陈述层）：逐陈述行核「起评＋加减合计＝最终分」；行级加总复算属评测层。
    两种在卷形态均兼容：①「起评 A ＋ 加减合计 B ＝ C」（真卷陈述行）；
    ②「加减合计（X）= B ｜ 起评 A ｜ 最终分 C」（合成/分列形态）。
    解析不了记 SKIP（不产生假 FAIL）。"""
    problems, rows = [], []
    p = run_dir / "dimensions.md"
    if not p.exists():
        rows.append(("账本算术", "SKIP：dimensions.md 缺失（白名单核对另报）", "selfcheck-spec §一.5"))
        return problems, rows
    txt = p.read_text(encoding="utf-8")
    num = r"[-+\u2212]?\d+(?:\.\d+)?"
    for name, lines in _ledger_blocks(txt):
        checked = False
        for l in lines:
            # 形态①：三值同行陈述
            m = re.search(r"起评\s*(" + num + r")\s*[＋+]\s*加减合计\s*(" + num + r")\s*[＝=]\s*(" + num + ")", l)
            if m:
                checked = True
                a, b, c = (float(x.replace("\u2212", "-").replace("+", "")) for x in m.groups())
                if abs(a + b - c) > 0.01:
                    problems.append(f"账本算术失步：{name}——「{l.strip()[:60]}」"
                                    f"（起评 {a}＋合计 {b}≠最终分 {c}）")
                    rows.append((f"账本算术·{name}", "FAIL：算术失步", "selfcheck-spec §一.5"))
                else:
                    rows.append((f"账本算术·{name}", f"自洽（{a}＋{b}＝{c}）", "selfcheck-spec §一.5"))
        if not checked:
            # 形态②：分列陈述（合计行独立、起评/最终分同块他行）
            totals, qiping, final = [], [], []
            for l in lines:
                mm = re.search(r"加减合计\s*(?:（[^）]*）)?\s*[＝=]\s*(" + num + ")", l)
                if mm:
                    totals.append(float(mm.group(1).replace("\u2212", "-").replace("+", "")))
                mm = re.search(r"起评\s*(" + num + ")", l)
                if mm:
                    qiping.append(float(mm.group(1).replace("\u2212", "-")))
                mm = re.search(r"最终分\s*(" + num + ")", l)
                if mm:
                    final.append(float(mm.group(1).replace("\u2212", "-")))
            if totals and qiping and final:
                checked = True
                a, b, c = qiping[-1], sum(totals), final[-1]
                if abs(a + b - c) > 0.01:
                    problems.append(f"账本算术失步：{name}——起评 {a}＋Σ合计 {b:.2f}＝{a + b:.2f} ≠ 最终分 {c}")
                    rows.append((f"账本算术·{name}", "FAIL：算术失步", "selfcheck-spec §一.5"))
                else:
                    rows.append((f"账本算术·{name}", f"自洽（{a}＋{b:.2f}＝{c}）", "selfcheck-spec §一.5"))
        if not checked:
            rows.append((f"账本算术·{name}", "SKIP：可解析陈述行不足（行级加总复算属评测层）",
                         "selfcheck-spec §一.5"))
    if not any(r[0].startswith("账本算术") for r in rows):
        rows.append(("账本算术", "SKIP：未发现账本块", "selfcheck-spec §一.5"))
    return problems, rows


def run_check(run_dir: Path):
    problems, rows = [], []
    p1, r1 = check_files(run_dir)
    p2, r2 = check_pan_line(run_dir)
    p3, r3 = check_ledger_arithmetic(run_dir)
    problems = p1 + p2 + p3
    rows = r1 + r2 + r3
    return problems, rows


def render(run_dir: Path, problems, rows):
    ls = []
    ls.append("# 机制出口自检报告 · selfcheck")
    ls.append("")
    ls.append(f"> 对象：{run_dir}")
    ls.append(f"> 规格：shared/selfcheck-spec.md（机械文件核对五项；不含断言判定语义）")
    ls.append(f"> 结论：{'✅ 全过（机械文件层面齐备——不是产出合格证明）' if not problems else '❌ 不通过'}")
    ls.append("")
    if problems:
        ls.append("## 不通过项")
        ls.append("")
        for x in problems:
            ls.append(f"- {x}")
        ls.append("")
    ls.append("## 明细")
    ls.append("")
    ls.append("| 项 | 结果 | 来源 |")
    ls.append("|---|---|---|")
    for a, b, c in rows:
        ls.append(f"| {a} | {b} | {c} |")
    ls.append("")
    return "\n".join(ls)


def selftest():
    """空输入自检：空目录/缺目录必须响亮失败；合成好样例必须全过；算术失步必须被抓。"""
    import tempfile
    ok = True

    # 1) 空目录 → 必须大量 FAIL，不得判全过
    with tempfile.TemporaryDirectory() as td:
        problems, _ = run_check(Path(td))
        if len(problems) < 5:
            print(f"✗ 空输入自检失败：空目录仅报 {len(problems)} 项（应≥5）——「没有东西可查」被当成了全过")
            ok = False
        else:
            print(f"✓ 空目录 → 报 {len(problems)} 项不通过（响亮失败）")

    # 2) 不存在的目录 → 用法层失败
    with tempfile.TemporaryDirectory() as td:
        problems, _ = run_check(Path(td) / "nope")
        if not problems:
            print("✗ 缺目录自检失败：不存在目录未报错")
            ok = False
        else:
            print("✓ 不存在目录 → 报缺文件群（响亮失败）")

    # 3) 合成最小好样例 → exit 0；算术失步变体 → 必须被抓
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        for rel in [i["path"] for i in REQUIRED_FILES if not i.get("dir")]:
            p = base / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            body = "\n".join(f"## {kw} 占位" for kw in next(
                i for i in REQUIRED_FILES if i["path"] == rel).get("sections", [])) or "占位\n"
            if rel == "user-input.md":
                body = "实体锚：占位\n本轮必须交付：三样\n"
            elif rel == "run-meta.md":
                body = "输入指纹: ab/cd\n规则版本: test\n模型: t\n本轮唯一变量: 无\n"
            p.write_text(body, encoding="utf-8")
        (base / "input-original").mkdir(exist_ok=True)
        (base / "input-original" / "jd.md").write_text("x", encoding="utf-8")
        (base / "raw-data" / "culture-reputation.md").write_text(
            "## 时效性标注 占位\n### 平台：K\n盘点: 平台=K 正面=1 负面=0 状态=达标\n", encoding="utf-8")
        (base / "dimensions.md").write_text(
            "## 数据充分性闸门 占位\n## 五维评分 占位\n## 四档判定 占位\n### A-1 政治维度评分账本（校正记录节）\n\n"
            "| 组 | 信号项 | 判定 | 证据摘要 | 加权分 |\n|---|---|---|---|---|\n"
            "| A | A1 汇报线 | 命中 | 公开信息 | 0.05 |\n\n"
            "加减合计（A）= 0.05 ｜ 起评 0.50 ｜ 最终分 0.55\n", encoding="utf-8")
        problems, _ = run_check(base)
        if problems:
            print(f"✗ 好样例自检失败：{problems}")
            ok = False
        else:
            print("✓ 合成好样例 → 全过（exit 0 口径）")
        # 算术失步变体
        (base / "dimensions.md").write_text(
            "## 数据充分性闸门 占位\n## 五维评分 占位\n## 四档判定 占位\n### A-1 政治维度评分账本（校正记录节）\n\n"
            "| 组 | 信号项 | 判定 | 证据摘要 | 加权分 |\n|---|---|---|---|---|\n"
            "| A | A1 汇报线 | 命中 | 公开信息 | 0.05 |\n\n"
            "加减合计（A）= 0.05 ｜ 起评 0.50 ｜ 最终分 0.67\n", encoding="utf-8")
        problems, _ = run_check(base)
        if not any("算术失步" in x for x in problems):
            print("✗ 算术失步自检失败：失步未被抓")
            ok = False
        else:
            print("✓ 算术失步变体 → 被抓（FAIL）")
    print("自检结果：" + ("全部符合预期" if ok else "有漏网"))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description="机制出口自检（规格＝shared/selfcheck-spec.md）")
    ap.add_argument("--run", help="run 目录路径（只读）")
    ap.add_argument("--out", help="报告落点（可选；不得写进 run 目录）")
    ap.add_argument("--selftest", action="store_true", help="内置负例/正例自检")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if not args.run:
        print("用法：python tools/selfcheck.py --run <run 目录路径>（或 --selftest）")
        return 2
    run_dir = Path(args.run)
    problems, rows = run_check(run_dir)
    report = render(run_dir, problems, rows)
    print(report)
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report + "\n", encoding="utf-8")
        print(f"报告已写 {out}")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
