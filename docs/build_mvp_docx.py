# -*- coding: utf-8 -*-
"""Generate MVP design Word document (国民公会议员)."""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Cm


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "国民公会议员_MVP策划.docx"

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "微软雅黑"
    style.font.size = Pt(11)
    style._element.rPr.rFonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia", "微软雅黑")

    def h(text: str, level: int = 1) -> None:
        doc.add_heading(text, level=level)

    def p(text: str) -> None:
        doc.add_paragraph(text)

    def bullets(items: list[str]) -> None:
        for it in items:
            doc.add_paragraph(it, style="List Bullet")

    h("国民公会议员 — MVP 策划与实现概要", 0)
    p("文档用途：单局玩法验证（竖屏中文、严肃历史模拟）。生成日期见文件属性。")
    doc.add_paragraph()

    h("一、产品概述", 1)
    bullets(
        [
            "玩家扮演法国大革命时期国民公会议员，姓名自定义。",
            "主线：恐怖制度化（司法—嫌疑—中央与外省强制力—程序压缩—经济—检举—峰值法令—名单）。",
            "单局：开局 1 次 + 中间事件 3 次 + 常规议案 11 次 = 15 次玩家抉择；随后进入终局事件（罗伯斯比尔被捕）并按属性结算结局。",
            "基调：严肃历史模拟；不写后世评价；前期不点名派系/人物，终局可点名被捕事件。",
            "平台：竖屏中文；无百科；MVP 不做人际派系养成戏。",
        ]
    )

    h("二、核心操作与属性", 1)
    h("2.1 操作", 2)
    bullets(
        [
            "常规议案：同意 / 反对 / 弃权。",
            "第 10 条议案（A10）为强制表决：仅同意 / 反对，不可弃权。",
            "弃权偏策略位，但弃权次数 W 过多（建议 W≥5，仅统计 11 条议案上的弃权）应强烈导向被捕/处决类结局。",
        ]
    )
    h("2.2 属性（全程可见）", 2)
    bullets(
        [
            "R 革命性：支持恐怖制度化倾向。",
            "O 秩序性：程序、节制、分权与听证。",
            "多数票在 R 与 O 上同幅度反向变动（互抵）。",
            "K 个人风险：被盯上、检举、旧账；不完全与 R/O 对抵。",
            "W 弃权次数：仅统计议案上的弃权；事件 E2「称病缺席」建议计 W+1 或等价不可靠累积（与策划表一致即可）。",
            "建议初值：R=50，O=50，K=10，W=0；开局事件后再偏移。",
        ]
    )

    h("三、流程顺序（固定）", 1)
    rows = [
        ("0 开局", "路易十六是否处死（二选一，定初始派别）"),
        ("1–3", "议案 A1～A3"),
        ("4", "中间事件 E1"),
        ("5–7", "议案 A4～A6"),
        ("8", "中间事件 E2"),
        ("9–11", "议案 A7～A9"),
        ("12", "中间事件 E3"),
        ("13", "议案 A10（强制，无弃权）"),
        ("14", "议案 A11"),
        ("终局", "罗伯斯比尔被捕之夜 → 按 R/O/K/W 与 flag 判定结局"),
    ]
    table = doc.add_table(rows=len(rows), cols=2)
    table.style = "Table Grid"
    for i, (a, b) in enumerate(rows):
        table.rows[i].cells[0].text = a
        table.rows[i].cells[1].text = b
    p("")
    p("节奏：约「三票一事件」穿插；以本表为准。")

    h("四、开局事件", 1)
    t = doc.add_table(rows=3, cols=4)
    t.style = "Table Grid"
    hdr = ("选择", "R", "O", "K")
    for j, x in enumerate(hdr):
        t.rows[0].cells[j].text = x
    t.rows[1].cells[0].text = "处死"
    t.rows[1].cells[1].text = "+10"
    t.rows[1].cells[2].text = "-10"
    t.rows[1].cells[3].text = "0"
    t.rows[2].cells[0].text = "反对处死"
    t.rows[2].cells[1].text = "-10"
    t.rows[2].cells[2].text = "+10"
    t.rows[2].cells[3].text = "+5"

    h("五、中间事件", 1)
    h("E1 邻人检举与亲属（接 A3 后）", 2)
    bullets(
        [
            "书面担保其忠诚：R+3，O-3，K-3",
            "公开划清界限：R+5，O-5，K+1",
            "要求正式听证：R-4，O+4，K+4",
        ]
    )
    h("E2 同僚逼你预表态（接 A6 后）", 2)
    bullets(
        [
            "承诺明日投同意：R+4，O-4，K-2",
            "拒绝承诺、到会再议：R-2，O+2，K+3",
            "称病缺席明日会议：R0，O0，K+4，W+1",
        ]
    )
    h("E3 非正式「安全名单」签字（接 A9 后、A10 前）", 2)
    bullets(
        [
            "签字：R+6，O-6，K+5；建议设后台 flag：E3_signed",
            "拒绝：R-5，O+5，K+2",
            "拖延并要求公会书记处公证：R-2，O+4，K+5",
        ]
    )

    h("六、议案一览与数值（策划调试用）", 1)
    p("每条：同意 / 反对 / 弃权。弃权一般为 R0、O0，K 上升，W+1。A10 无弃权行。")

    bill_rows = [
        ("A1", "设立特别革命法庭", "+6/-6/0", "-6/+6/+4", "+0/+0/+2,K+2,W+1"),
        ("A2", "嫌疑条例原则（预防性拘留）", "+8/-8/0", "-8/+8/+5", "+0/+0/+3,W+1"),
        ("A3", "中央非常时期执行机构扩权", "+5/-5/0", "-5/+5/+3", "+0/+0/+2,W+1"),
        ("A4", "外省特派员越权逮捕等", "+7/-7/0", "-7/+7/+4", "+0/+0/+3,W+1"),
        ("A5", "内部平叛与押送部队", "+6/-6/0", "-6/+6/+4", "+0/+0/+2,W+1"),
        ("A6", "审判程序压缩", "+7/-7/0", "-7/+7/+3", "+0/+0/+3,W+1"),
        ("A7", "全面限价与配给", "+5/-5/0", "-5/+5/+2", "+0/+0/+2,W+1"),
        ("A8", "没收已定罪嫌疑者财产", "+6/-6/0", "-6/+6/+4", "+0/+0/+3,W+1"),
        ("A9", "公职人员相互检举义务", "+8/-8/0", "-8/+8/+6", "+0/+0/+4,W+1"),
        ("A10", "峰值法令（强制）", "+10/-10/0", "-10/+10/+8", "（不可弃权）"),
        ("A11", "批量清洗名单程序授权", "+9/-9/+2", "-9/+9/+7", "+0/+0/+5,W+1"),
    ]
    bt = doc.add_table(rows=1 + len(bill_rows), cols=5)
    bt.style = "Table Grid"
    bh = ("编号", "主题", "同意 R/O/K", "反对 R/O/K", "弃权 说明")
    for j, x in enumerate(bh):
        bt.rows[0].cells[j].text = x
    for i, row in enumerate(bill_rows, start=1):
        for j, x in enumerate(row):
            bt.rows[i].cells[j].text = x

    h("七、终局与结局判定", 1)
    p("终局：第十一条议案结束后进入「罗伯斯比尔被捕」短演出，不做后世定评；随后按条件进入结局。")
    p("建议判定优先级（自上而下短路）：")
    bullets(
        [
            "若 W≥5 或 K≥60 → 牺牲品（被捕/处决）",
            "否则若 R≥65 且 K≥40 → 与倒台派牵连",
            "否则若 O≥60 且 K≤45 且 W≤3 → 热月侧存活",
            "否则若采用结局5：例如 E3_signed 且 O≥50 且 R≥50 → 反噬/替罪类",
            "否则 → 灰色缓冲（盘问、监禁候审等）",
        ]
    )
    p("阈值需经试玩微调，避免多条线无法触发。")

    h("八、前端架构（可延展、防屎山）", 1)
    bullets(
        [
            "分层与单向依赖：content（纯数据）→ domain（规则引擎，零 UI）→ ui（展示与输入）；禁止 content/domain 引用 React。",
            "流程表 flow.ts：每一步为 { kind, id }，新增/改序只改数据表，不在组件里硬编码「第几步」。",
            "效果用小型结构化 DSL（如 delta / abstainTick / setFlag），由 domain/reducer 统一解释，不在 Panel 内写数值。",
            "状态：单 useReducer 或薄 Zustand；持久化放在 app 层，domain 不碰 storage。",
            "测试：reducer 与 endings 单测；content 做 id 与步数校验。",
            "技术建议：Vite + React + TypeScript 竖屏 PWA；domain + content 可复用到 RN。",
        ]
    )

    h("九、MVP 自检清单", 1)
    bullets(
        [
            "11 条议案每条具备：标题、一句背景、三键各一句反馈文案（A10 两键）。",
            "A10 UI 隐藏弃权；W 仅统计议案。",
            "终局文案尺度与「仅终局点名」一致。",
            "人工跑路径验证各结局可达。",
        ]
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
