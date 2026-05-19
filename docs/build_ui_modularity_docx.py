# -*- coding: utf-8 -*-
"""Generate Word doc: UI 模块化方案."""
from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "国民公会议员-UI模块化方案.docx"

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

    h("《国民公会议员》— UI 模块化方案", 0)
    p("文档版本：1.0.0 | 配套：四分法与模块化方案、MVP-PRD、MVP-UI-UX方案、UI 设计说明")
    doc.add_paragraph()

    h("一、文档目的", 1)
    p(
        "定义前端 UI 层的模块化拆分，与 content 内容拆分配套。"
        "目标：改文案/换图/调 flow 尽量不动框架组件；后期加页不破坏主壳；"
        "遵守 content → domain → ui → app 单向依赖。"
    )

    h("二、总原则（三条铁律）", 1)
    bullets(
        [
            "UI 不碰规则：数值与结局判定仅在 domain，UI 只消费 ViewModel。",
            "UI 不碰文案与 stance：仅在 content，UI 按 kind + id 取数。",
            "壳稳定、内容可插拔：P1 四段式固定，换步只换数据与 assetKey。",
        ]
    )

    h("三、工程分层", 1)
    bullets(
        [
            "content：flow、opening/bills/midEvents/finale、endingCatalog、assetManifest",
            "domain：reducer、selectors、resolveEnding（零 React）",
            "ui：tokens、primitives、layout、regions、screens、adapters、registries",
            "app：路由、GameRunner、持久化、PWA",
        ]
    )
    p("禁止 content、domain 引用 ui。")

    h("四、目录结构（摘要）", 1)
    bullets(
        [
            "ui/tokens — CSS 变量（色、字、间距、动效）",
            "ui/primitives — Button、ImageWithFallback、SafeArea 等",
            "ui/layout — GameShellLayout 四段式槽位壳",
            "ui/regions — StatBar、ChamberHero、BillPanel、ChoiceStack",
            "ui/screens — Title、GameShell、Finale、Ending、Settings",
            "ui/adapters — state/content → VM",
            "ui/registries — assetRegistry、stepRendererRegistry",
        ]
    )

    h("五、四层 UI 模块化", 1)
    layers = [
        ("L1 tokens", "设计系统变量", "改 CSS 变量全局生效"),
        ("L2 primitives", "无业务控件", "新增通用组件"),
        ("L3 layout+regions", "骨架与功能区", "调比例、加区域"),
        ("L4 screens+adapters", "整页与映射", "新路由、新 VM"),
    ]
    lt = doc.add_table(rows=1 + len(layers), cols=3)
    lt.style = "Table Grid"
    lt.rows[0].cells[0].text = "层级"
    lt.rows[0].cells[1].text = "职责"
    lt.rows[0].cells[2].text = "改动方式"
    for i, row in enumerate(layers, start=1):
        for j, x in enumerate(row):
            lt.rows[i].cells[j].text = x

    h("六、GameShellLayout（槽位壳）", 1)
    slots = [
        ("top", "ProgressLabel", "flow 进度文案"),
        ("topRight", "StatBar", "R/O/K/W"),
        ("hero", "ChamberHero", "chamberMood + 资源表"),
        ("body", "BillPanel", "标题+可滚动正文"),
        ("footer", "ChoiceStack", "选项+头像 key"),
    ]
    st = doc.add_table(rows=1 + len(slots), cols=3)
    st.style = "Table Grid"
    st.rows[0].cells[0].text = "槽位"
    st.rows[0].cells[1].text = "组件"
    st.rows[0].cells[2].text = "数据"
    for i, row in enumerate(slots, start=1):
        for j, x in enumerate(row):
            st.rows[i].cells[j].text = x
    p("")
    bullets(
        [
            "P1/P2 共用壳；终局用 variant 提高 hero 高度，不复制页面。",
            "ChamberHero：crossfade 0.4～0.6s；K 高时暗角。",
            "useChoiceLock：点击后 400～600ms 锁定。",
        ]
    )

    h("七、GameRunner + stepRendererRegistry", 1)
    bullets(
        [
            "flow 驱动当前步，UI 不写「第几步」。",
            "opening/bill/midEvent → GameShellScreen；finale → FinaleScreen。",
            "新 kind 只加 registry 一行 + content 包 + 可选 screen。",
        ]
    )

    h("八、Adapter（ViewModel）", 1)
    p("ShellVM：progress、stats、chamberMood、kLevel、title、body、choices。")
    p("EndingVM：endingId、title、body、imageKey。")
    bullets(
        [
            "改文案 → content；改规则 → domain；改展示逻辑 → adapter。",
            "A10 隐藏弃权：adapter 设 choice.hidden。",
        ]
    )

    h("九、资源注册表", 1)
    bullets(
        [
            "content/assetManifest：逻辑 key（chamber、avatars、endings）",
            "ui/assetRegistry：resolveAsset(key) → URL",
            "五结局各一图：只增 manifest 映射，不改 EndingScreen 结构。",
        ]
    )

    h("十、选项头像查表", 1)
    bt = doc.add_table(rows=3, cols=4)
    bt.style = "Table Grid"
    for j, x in enumerate(("billStance", "同意", "反对", "弃权")):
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
    bullets(["choiceAvatarOverride 可覆盖；表可逐步迁入 content。"])

    h("十一、与四分法对接", 1)
    quad = [
        ("① 初始", "opening/*", "P1 壳", "opening"),
        ("② 议案", "bills/*", "P1 壳", "bill"),
        ("③ 中期", "midEvents/*", "P1 壳", "midEvent"),
        ("④ 结尾", "finale+endings", "P2→P3", "finale"),
    ]
    qt = doc.add_table(rows=1 + len(quad), cols=4)
    qt.style = "Table Grid"
    qt.rows[0].cells[0].text = "四分法"
    qt.rows[0].cells[1].text = "content"
    qt.rows[0].cells[2].text = "UI"
    qt.rows[0].cells[3].text = "kind"
    for i, row in enumerate(quad, start=1):
        for j, x in enumerate(row):
            qt.rows[i].cells[j].text = x

    h("十二、测试策略", 1)
    bullets(
        [
            "domain：reducer、结局单测",
            "content：flow id 校验",
            "adapters：VM 映射单测",
            "regions：固定 VM 快照/Storybook",
        ]
    )

    h("十三、后期变更对照", 1)
    bullets(
        [
            "新议案 → content + flow",
            "换结局图 → assetManifest",
            "加名单页 → 新 ListScreen + 路由（不动主壳）",
            "换配色 → ui/tokens only",
        ]
    )

    h("十四、实施顺序", 1)
    bullets(
        [
            "1 tokens + primitives",
            "2 GameShellLayout + regions（假 VM）",
            "3 adapters + assetRegistry",
            "4 GameRunner + 一条议案",
            "5 EndingScreen + 五结局",
            "6 Title + Settings",
        ]
    )

    h("十五、明确边界", 1)
    bullets(
        [
            "禁止 UI 内 stepIndex 分支、数值计算、硬编码资源路径。",
            "MVP 不做 List/Dossier/底栏 Tab。",
        ]
    )

    h("十六、一句话总结", 1)
    p(
        "壳 + 区域 + 适配器 + 注册表拼装 UI；"
        "content 管数据、domain 管规则、flow 管顺序；"
        "换文案换图加页只动对应层。"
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
