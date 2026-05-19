# -*- coding: utf-8 -*-
"""Generate Word doc: 四分法 + 模块化方案（总结）."""
from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "四分法与模块化方案.docx"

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

    h("四分法 + 模块化方案（总结）", 0)
    p("本文档概括游戏内容四分结构与数据/工程拆分方式，便于策划与程序对齐。")
    doc.add_paragraph()

    h("一、四分法（游戏内容结构）", 1)
    rows = [
        ("部分", "职责", "对状态的影响"),
        (
            "① 初始事件",
            "如路易十六是否处死等，可多条",
            "定初始派别/立场、初始 R/O/K/W（及可选 flag）",
        ),
        (
            "② 时间线议案",
            "按时间推进的表决",
            "只改属性（同意/反对/弃权 → effects），不写结局分支",
        ),
        (
            "③ 中期事件",
            "叙事 + 多选",
            "改属性 + 写入结局相关信号（flag、endingBias 等），不直接写「进某结局」",
        ),
        (
            "④ 结尾事件",
            "如热月政变：演出 +（可选）最后一选",
            "结算：读最终属性 + ③ 留下的信号，在集中式结局规则表里匹配结局",
        ),
    ]
    t = doc.add_table(rows=len(rows), cols=3)
    t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            t.rows[i].cells[j].text = cell
    p("")
    p("说明：初始展示页/标题页与剧情无关，只负责进入游戏并挂载后续 Runner。")

    h("二、模块化（怎么拆文件、怎么弱依赖）", 1)
    bullets(
        [
            "独立内容包（四类目录）：opening/* →①；bills/* →②；midEvents/* →③；finale/* 与 endings/rules.* →④（展示与判定可分两文件）。",
            "薄流程编排 flow：只列顺序与插入点（opening: [id…]；timeline 内 bill / midEvent 交错；最后 finale）。用稳定 id 引用；插入点尽量用「在某条 bill 之后」等锚点，避免「第 N 步」易碎编号。",
            "统一效果语言：①②③（及④里若有选项）共用 effects DSL（如 delta、setFlag、abstainTick），由 domain/reducer 执行；UI 不写数值。",
            "资源横切：各块只写 imageId / assetKey，由 assets 映射表解析路径；换图换表，不改组件。",
            "依赖方向：①②③④ 互不引用，只被 flow 与引擎消费；结局条件集中在 endings/rules，读 GameState 与 flags，不把结局逻辑散进每条议案数据。",
        ]
    )

    h("三、一句话", 1)
    p(
        "四块内容各管一摊数据；一条 flow 串顺序；引擎统一算属性与终局；"
        "改文案、数值、图只动对应包与规则表，不必改框架代码。"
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
