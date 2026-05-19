# -*- coding: utf-8 -*-
"""Generate PRD Word document (国民公会议员 MVP)."""
from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "国民公会议员-MVP-PRD.docx"

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "微软雅黑"
    style.font.size = Pt(11)
    try:
        style._element.rPr.rFonts.set(
            "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia", "微软雅黑"
        )
    except Exception:
        pass

    def h(text: str, level: int = 1) -> None:
        doc.add_heading(text, level=level)

    def p(text: str) -> None:
        doc.add_paragraph(text)

    def bullets(items: list[str]) -> None:
        for it in items:
            doc.add_paragraph(it, style="List Bullet")

    h("国民公会议员（MVP）— 产品需求文档（PRD）", 0)
    p(
        "结构参考：VibeVibe《3.3 PRD 编写实战》"
        "（https://www.vibevibe.cn/Advanced/03-prd-doc-driven/03-prd-template-guide.html）。"
        "未讨论字段标 TBD。"
    )
    doc.add_paragraph()

    h("第 0 部分：文档信息", 1)
    h("文档状态", 2)
    t0 = doc.add_table(rows=4, cols=2)
    t0.style = "Table Grid"
    meta = [
        ("当前版本", "0.1.0（开发前定稿草案）"),
        ("当前阶段", "需求评审 → 开发"),
        ("核心干系人", "产品/策划：TBD；研发：TBD；设计：TBD"),
    ]
    t0.rows[0].cells[0].text = "项"
    t0.rows[0].cells[1].text = "内容"
    for i, (a, b) in enumerate(meta, start=1):
        t0.rows[i].cells[0].text = a
        t0.rows[i].cells[1].text = b
    h("更新记录", 2)
    t1 = doc.add_table(rows=2, cols=3)
    t1.style = "Table Grid"
    t1.rows[0].cells[0].text = "版本号"
    t1.rows[0].cells[1].text = "版本状态"
    t1.rows[0].cells[2].text = "更新内容"
    t1.rows[1].cells[0].text = "0.1.0"
    t1.rows[1].cells[1].text = "定稿草案"
    t1.rows[1].cells[2].text = "首版：整合 MVP 玩法、四分法模块化、流程与结局规则、前端分层与 PRD 五部分"

    h("第一部分：需求背景与目标", 1)
    h("1.1 项目概述", 2)
    p(
        "一款竖屏中文、严肃历史向的文字抉择小品：玩家扮演法国大革命时期国民公会议员"
        "（姓名自定义），在恐怖制度化主线下完成开局立场 → 11 条议案与 3 次中期事件"
        " → 被捕终局，通过可见属性（R/O/K/W）与集中式结局规则导向多结局。"
        "本版本 MVP 目标为验证玩法（表决节奏、弃权策略、数值与结局可达性）。"
    )
    h("1.2 核心问题", 2)
    bullets(
        [
            "目标用户：喜爱历史叙事与分支抉择的中文竖屏用户（碎片时间、单局偏短）；年龄段与付费：TBD。",
            "用户场景：通勤或睡前 15–25 分钟完成一局；无需百科即可理解公会表决与个人风险。",
            "核心痛点：验证「少选项、强反馈、数据可迭代」是否成立。",
        ]
    )
    h("1.3 用户故事", 2)
    bullets(
        [
            "作为一名想体验大革命议会压力的玩家，我想要通过同意/反对/弃权参与议案，以便于感受立场与后果的张力。",
            "作为一名重玩分支的用户，我想要看到属性变化与不同结局，以便于尝试不同策略（含弃权控温）。",
            "作为一名内容编辑/策划，我想要只改 YAML/JSON 与资源而不改核心代码，以便于快速迭代文案与数值。",
        ]
    )
    h("1.4 需求范围管理", 2)
    p("In-Scope（MVP 必做）：")
    bullets(
        [
            "与剧情无关的初始展示页（标题、开始游戏；继续游戏：TBD）。",
            "开局事件：路易十六是否处死（二选一）→ 初始派别与 R/O/K 偏移。",
            "11 条议案：同意/反对/弃权；A10 强制表决仅同意/反对；议案只通过 effects 影响属性。",
            "3 个中期事件：多选；影响属性 + flag/endingBias（可选）；E3_signed 等供终局规则。",
            "终局事件：罗伯斯比尔被捕短演出 → endings/rules 与 R/O/K/W 判定结局。",
            "属性展示 R、O、K、W；W 仅统计议案弃权；E2 称病是否与 W 同规则：TBD。",
            "竖屏布局、中文、无百科；内容模块化：flow + opening/bills/midEvents/finale + endings + assets。",
        ]
    )
    p("Out-of-Scope（明确不做）：")
    bullets(
        [
            "派系社交、大地图、战斗、限时 QTE、一次性错过即无的分支。",
            "史实百科、多语言（若仅中文则写死 Out）。",
            "联网排行、账号体系、内购（除非另开 PRD）。",
            "配音、复杂动画演出：TBD。",
        ]
    )
    h("1.5 需求列表与优先级", 2)
    req = [
        ("R001", "展示页", "标题/开始；与游戏状态解耦", "P0", "规划中"),
        ("R002", "开局", "路易十六二选一；写 state", "P0", "规划中"),
        ("R003", "Runner", "按 flow 驱动各步", "P0", "规划中"),
        ("R004", "议案 UI", "三键；A10 隐藏弃权", "P0", "规划中"),
        ("R005", "domain", "applyEffects、clamp、结局解析", "P0", "规划中"),
        ("R006", "内容包", "11+3+开局+flow+endings 数据", "P0", "规划中"),
        ("R007", "结局页", "展示结局标题与正文", "P0", "规划中"),
        ("R008", "校验", "Schema 或脚本校验 id", "P1", "TBD"),
        ("R009", "存档", "localStorage 或不做", "P2", "TBD"),
        ("R010", "埋点", "完成率/结局分布", "P2", "TBD"),
    ]
    tr = doc.add_table(rows=1 + len(req), cols=5)
    tr.style = "Table Grid"
    hdr = ("需求 ID", "模块", "描述", "优先级", "状态")
    for j, x in enumerate(hdr):
        tr.rows[0].cells[j].text = x
    for i, row in enumerate(req, start=1):
        for j, x in enumerate(row):
            tr.rows[i].cells[j].text = x

    h("第二部分：方案概述", 1)
    h("2.1 核心业务流程图（Mermaid 文本）", 2)
    p(
        "flowchart TD\n"
        "  A[初始展示页] --> B[开始游戏]\n"
        "  B --> C[开局事件]\n"
        "  C --> D{flow 时间线}\n"
        "  D -->|bill| E[议案页]\n"
        "  D -->|midEvent| F[中期事件页]\n"
        "  E --> G[更新 R/O/K/W flags]\n"
        "  F --> G\n"
        "  G --> H{是否还有步骤}\n"
        "  H -->|是| D\n"
        "  H -->|否| I[终局演出]\n"
        "  I --> J[结局规则解析]\n"
        "  J --> K[结局页]"
    )
    h("2.2 信息架构", 2)
    bullets(
        [
            "初始展示页：游戏标题、开始游戏；次要：设置、继续游戏 TBD。",
            "游戏页：属性条；标题+正文+可选插图；底部选项；进度展示 TBD。",
            "结局页：结局标题与正文、插图 TBD；返回首页/再玩 TBD。",
        ]
    )

    h("第三部分：细节方案", 1)
    h("3.1 页面与交互说明（摘要）", 2)
    bullets(
        [
            "展示页：点击开始 → 初始化 GameState，进入第一个 opening 步骤。",
            "议案页：A10 不展示弃权；点击选项 → applyChoice → 步进。",
            "中期事件：应用 effects 与 flagsSet → 步进。",
            "终局：演出后 resolveEnding；是否最后一选 TBD。",
            "结局页：展示 catalog；返回逻辑 TBD。",
        ]
    )
    h("3.2 结局判定（优先级短路）", 2)
    bullets(
        [
            "1. W≥5 或 K≥60 → 牺牲品",
            "2. 否则 R≥65 且 K≥40 → 与倒台派牵连",
            "3. 否则 O≥60 且 K≤45 且 W≤3 → 热月侧存活",
            "4. 否则 E3_signed 类且 O≥50 且 R≥50 → 反噬/替罪（若启用）",
            "5. 否则 → 灰色缓冲",
        ]
    )
    h("3.3 边缘情况处理", 2)
    bullets(
        [
            "快速连点：防抖直至状态更新完成。",
            "读档失败：提示重新开始；清脏数据 TBD。",
            "图片缺失：占位或隐藏图区。",
            "R/O 越界：domain 内 clamp。",
            "内容缺 id：开发期报错；生产降级 TBD。",
        ]
    )
    h("3.4 非功能性需求", 2)
    bullets(
        [
            "性能：首屏与单步切换目标 TBD。",
            "兼容：移动浏览器竖屏；最低系统版本 TBD。",
            "可维护：content 与 domain 分离；单测覆盖率 TBD。",
            "无障碍：字号、对比度、热区 TBD。",
        ]
    )

    h("第四部分：上线计划", 1)
    lp = doc.add_table(rows=5, cols=3)
    lp.style = "Table Grid"
    lp.rows[0].cells[0].text = "阶段"
    lp.rows[0].cells[1].text = "日期"
    lp.rows[0].cells[2].text = "说明"
    launch_rows = [
        ("需求评审", "TBD", "对齐 PRD 与 Out-of-Scope"),
        ("可玩原型（本地）", "TBD", "Runner + 占位美术 + 真实数值"),
        ("文案/数值定稿", "TBD", "11+3+开局+终局+结局正文"),
        ("内测/部署", "TBD", "静态托管或 PWA"),
    ]
    for i, (a, b, c) in enumerate(launch_rows, start=1):
        lp.rows[i].cells[0].text = a
        lp.rows[i].cells[1].text = b
        lp.rows[i].cells[2].text = c

    h("附录 A：四分法模块化（摘要）", 1)
    bullets(
        [
            "① opening：只定初始立场与属性。",
            "② bills：仅 effects，不含结局条件。",
            "③ midEvents：effects + flagsSet/endingBias。",
            "④ finale + endings/rules：演出 + 集中判定。",
            "flow：唯一编排；锚点语法是否 MVP 实现：TBD。",
        ]
    )
    h("附录 B：策划数值来源", 1)
    p("详细议案与事件数值见 docs/build_mvp_docx.py 及已导出《国民公会议员_MVP策划.docx》；以数据 yaml 定稿为准。")

    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2.2)
        section.right_margin = Cm(2.2)

    doc.save(out_path)
    print(f"Wrote: {out_path}")


if __name__ == "__main__":
    main()
