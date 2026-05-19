# -*- coding: utf-8 -*-
"""Generate Word doc: MVP UI/UX 方案（线性局、五结局各一图）."""
from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "国民公会议员-MVP-UI-UX方案.docx"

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

    h("《国民公会议员》MVP — UI / UX 方案", 0)
    p(
        "文档版本：1.0.0 | 状态：已定稿（MVP 范围）"
        " | 配套：MVP 策划、MVP-PRD、UI 设计说明、四分法与模块化方案。"
    )
    doc.add_paragraph()

    h("一、文档目的", 1)
    p(
        "将 MVP 界面范围、视觉规范、分屏交互与工程映射固化为可执行 brief，"
        "供设计对齐、前端实现与 AI 生成代码使用。"
        "视觉气质与《国民公会议员-UI设计说明》一致；"
        "色彩在用户提供的设计稿基础上做克制化调整。"
    )

    h("二、MVP 范围决策（已确认）", 1)
    h("2.1 包含", 2)
    bullets(
        [
            "标题/开始页、游戏主壳、终局短演出、结局页（五结局各一图）、设置页。",
            "线性单局流程；无底栏多 Tab。",
        ]
    )
    h("2.2 不包含", 2)
    bullets(
        [
            "SECRET LIST（秘密名单）、DOSSIER PERSONNEL（个人档案）。",
            "全局底栏导航、多语言切换、大地图/社交/百科。",
        ]
    )
    h("2.3 单局路径", 2)
    p("标题/开始 → 开局 → [议案|中期事件]×N → 终局演出 → 结局页 → 再玩/回首页")

    h("三、页面清单", 1)
    pages = [
        ("P0 标题/开始", "/", "主按钮「开始」；右上齿轮→设置"),
        ("P1 游戏主壳", "/play", "顶栏 R/O/K/W + 主图 + 案文 + 选项；flow 共用"),
        ("P2 终局演出", "/finale", "Hero 更高、文案更短；底部「继续」"),
        ("P3 结局页", "/ending", "五结局之一：专属图+标题+正文+再玩/回首页"),
        ("P4 设置", "/settings", "音量、字号、清档、关于"),
    ]
    pt = doc.add_table(rows=1 + len(pages), cols=3)
    pt.style = "Table Grid"
    pt.rows[0].cells[0].text = "页面"
    pt.rows[0].cells[1].text = "路由"
    pt.rows[0].cells[2].text = "说明"
    for i, row in enumerate(pages, start=1):
        for j, x in enumerate(row):
            pt.rows[i].cells[j].text = x

    h("四、视觉规范（Design Tokens）", 1)
    h("4.1 色彩", 2)
    colors = [
        ("bg-base", "#121214", "页面主背景"),
        ("bg-elevated", "#1e2024", "卡片、浮层"),
        ("text-primary", "#eceae6", "标题、正文"),
        ("text-secondary", "#9a9690", "辅助说明"),
        ("accent-primary", "#8b2e2e", "主按钮、关键强调"),
        ("accent-strong", "#a33a3a", "终局/危险（少用大面）"),
        ("overlay-vignette", "rgba(0,0,0,0.35)", "K 高时主图暗角"),
    ]
    ct = doc.add_table(rows=1 + len(colors), cols=3)
    ct.style = "Table Grid"
    ct.rows[0].cells[0].text = "Token"
    ct.rows[0].cells[1].text = "色值"
    ct.rows[0].cells[2].text = "用途"
    for i, row in enumerate(colors, start=1):
        for j, x in enumerate(row):
            ct.rows[i].cells[j].text = x
    p("")
    bullets(
        [
            "原则：红色仅用于按钮与细警示；避免霓虹、塑料渐变、抽卡光效。",
            "界面文案仅中文；顶栏可保留一行弱对比 CONVENTION NATIONALE 作氛围。",
        ]
    )
    h("4.2 布局", 2)
    bullets(
        [
            "画布：390×844（主）、360×800（兼容）；安全区 env(safe-area-inset-*)。",
            "页边距 16px；主按钮最小高度 48px；热区 ≥ 44px。",
        ]
    )

    h("五、P1 游戏主壳（四段式）", 1)
    bullets(
        [
            "顶区（8%～12%）：左上进度「第 n/11 条议案」；右上 R、O、K、W。",
            "主图区（28%～38vh）：chamberMood 场域图；交叉淡化 0.4～0.6s。",
            "K 高：主图压暗 + 细暗角 + 可选轻颗粒。",
            "案文区：标题一行 + 正文独立滚动。",
            "底栏：2～3 大按钮 = 圆头像(36～44dp) + 文案（同意/反对/弃权）。",
            "点击选项后锁定 400～600ms；不因悬停选项换主图。",
        ]
    )
    h("5.1 选项头像 billStance 映射", 2)
    bt = doc.add_table(rows=3, cols=4)
    bt.style = "Table Grid"
    hdr = ("billStance", "同意", "反对", "弃权")
    for j, x in enumerate(hdr):
        bt.rows[0].cells[j].text = x
    bt.rows[1].cells[0].text = "terror"
    bt.rows[1].cells[1].text = "激进"
    bt.rows[1].cells[2].text = "保守"
    bt.rows[1].cells[3].text = "中立"
    bt.rows[2].cells[0].text = "order"
    bt.rows[2].cells[1].text = "保守"
    bt.rows[2].cells[2].text = "激进"
    bt.rows[2].cells[3].text = "中立"
    p("")
    bullets(
        [
            "A10：仅同意、反对两键；隐藏弃权与中立头像。",
            "覆盖：content 字段 choiceAvatarOverride。",
        ]
    )

    h("六、P2 终局演出", 1)
    bullets(
        [
            "Hero 可提至 40%～45vh；文案 1～3 段短句。",
            "罗伯斯比尔被捕之夜尺度；不写后世定评。",
            "底部「继续」→ 结局解析；进入 fade-in 约 0.5～0.6s。",
        ]
    )

    h("七、P3 结局页（五结局 × 各一图）", 1)
    endings = [
        ("1", "W≥5 或 K≥60", "sacrifice", "牺牲品"),
        ("2", "R≥65 且 K≥40", "fallen_ally", "与倒台派牵连"),
        ("3", "O≥60 且 K≤45 且 W≤3", "thermidor", "热月侧存活"),
        ("4", "E3 等且 O≥50 且 R≥50", "scapegoat", "反噬/替罪"),
        ("5", "默认", "grey_buffer", "灰色缓冲"),
    ]
    et = doc.add_table(rows=1 + len(endings), cols=4)
    et.style = "Table Grid"
    et.rows[0].cells[0].text = "优先级"
    et.rows[0].cells[1].text = "条件"
    et.rows[0].cells[2].text = "endingId"
    et.rows[0].cells[3].text = "展示名"
    for i, row in enumerate(endings, start=1):
        for j, x in enumerate(row):
            et.rows[i].cells[j].text = x
    p("")
    bullets(
        [
            "每种结局各一张独立插图：assets/endings/{endingId}.webp。",
            "断头台视觉仅出现在对应结局，不共用万能结局图。",
            "底栏 sticky：再玩一次（主）、回首页（次）。",
            "判定在 domain；UI 读 endingCatalog。",
        ]
    )

    h("八、P4 设置", 1)
    bullets(["音量", "字号（可选）", "清除存档（二次确认）", "关于"])

    h("九、美术资源", 1)
    bullets(
        [
            "场域主图 3～5 档：assets/chamber/",
            "立场头像 3 套：assets/avatars/",
            "结局插图 5 张：assets/endings/",
            "缺失占位：几何+图标，不阻断流程。",
        ]
    )

    h("十、工程分层", 1)
    bullets(
        [
            "content → domain → ui → app；content/domain 禁止引用 React。",
            "chamberMood、endingId 由 domain 输出；UI 只映射插图与文案。",
            "技术：Vite + React + TypeScript 竖屏 PWA。",
        ]
    )

    h("十一、明确不要", 1)
    bullets(
        [
            "赛博 HUD、Q 版满屏、抽卡光效、百科长文、多语言。",
            "A10 弃权 UI；SECRET LIST；DOSSIER；底栏 Tab。",
        ]
    )

    h("十二、MVP UI 自检清单", 1)
    bullets(
        [
            "P1 在开局/议案/中期表现一致；A10 仅两键。",
            "主图仅随 chamberMood 变化；选项有防连点。",
            "五结局均可达且插图正确；图缺失有占位。",
            "无名单、档案、底栏 Tab。",
        ]
    )

    h("十三、执行指令（给 AI / 前端）", 1)
    p(
        "实现 MVP 线性局：P0～P4；五结局各一图；色彩用第四节 tokens；"
        "content→domain→ui 分层。不做名单、档案、底栏 Tab、多语言。"
    )

    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2.2)
        section.right_margin = Cm(2.2)

    doc.save(out_path)
    print(f"Wrote: {out_path}")


if __name__ == "__main__":
    main()
