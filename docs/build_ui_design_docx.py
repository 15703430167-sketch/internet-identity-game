# -*- coding: utf-8 -*-
"""Generate Word doc: 游戏背景、UI 风格与界面设计（供 AI 生成 / 设计对齐）."""
from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "国民公会议员-UI设计说明.docx"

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

    h("《国民公会议员》— 游戏背景、UI 风格与界面设计说明", 0)
    p(
        "文档用途：向设计、前端与「文生 UI / 生图 AI」提供自包含 brief；"
        "与 MVP 策划、PRD、四分法模块化方案配套。生成日期见文件属性。"
    )
    doc.add_paragraph()

    h("一、游戏背景与世界观", 1)
    bullets(
        [
            "时代与地点：法国大革命时期国民公会语境；主线为恐怖制度化（革命法庭、嫌疑、特派员扩权、程序压缩、限价、相互检举、峰值法令等）。",
            "叙事尺度：严肃历史模拟；不写后世史评定评；前期弱化派系标签与具体名人；终局可涉及罗伯斯比尔被捕之夜一类事件。",
            "玩家身份：可自定义姓名的国民公会议员，在高压议会环境中表决与抉择。",
            "单局体验：竖屏、中文、偏短；无百科；情绪为压抑、紧张、道德与生存张力，非戏谑爽游。",
            "禁忌：避免现代 UI 玩笑梗、过度卡通化；避免将历史苦难娱乐化为 meme。",
        ]
    )

    h("二、整体 UI 风格", 1)
    bullets(
        [
            "历史严肃 + 克制现代：类似博物馆展陈或严肃数字档案—干净网格、充足留白、低饱和配色。",
            "避免：霓虹赛博、塑料渐变、重科幻 HUD 框体。",
            "可读优先：中文正文为主；高对比正文，次级信息降对比；兼顾弱光阅读。",
            "材质暗示：可选极淡纸纹、石版画边缘、铜版蚀刻肌理，低透明度，不干扰文字。",
            "动效：短、淡（约 0.3～0.6s），无炫技转场；强调稳定、庄重。",
        ]
    )

    h("三、色彩与字体建议", 1)
    h("3.1 色彩", 2)
    bullets(
        [
            "背景：深墨、炭黑、暖灰（示例色域 #1a1b1e～#2d2f36）。",
            "主文字：米白或冷白（示例 #e8e6e3）。",
            "强调色少用大面：暗酒红 / 铁锈红（危险、K、细警示）；冷青灰或深蓝灰（秩序、O）。",
            "点缀：暗金或暗黄仅用于极弱分隔或标题细饰，避免氪金手游式大金。",
            "R/O 可用极细色条或数字旁小点标示，避免大块高饱和红蓝对抗。",
        ]
    )
    h("3.2 字体与层级", 2)
    bullets(
        [
            "中文：思源宋体、霞鹜文楷、思源黑体等；标题偏宋/衬线，正文偏黑体以保证密度下可读。",
            "建立清晰字重与字号层级：标题 1～2 级、正文、辅助说明。",
        ]
    )

    h("四、信息架构与页面类型", 1)
    rows = [
        ("标题/开始页", "书名式标题 + 副标题 + 主按钮「开始」；整体静、少元素。"),
        ("游戏主壳", "开局二择、议案、中期事件共用同一布局；A10 仅两键、无弃权。"),
        ("终局演出", "可较主壳更满画面 + 更短文案；随后进入结局页。"),
        ("结局页", "结局标题 + 正文 + 返回/再玩；风格延续主壳。"),
    ]
    t = doc.add_table(rows=1 + len(rows), cols=2)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "页面"
    t.rows[0].cells[1].text = "说明"
    for i, (a, b) in enumerate(rows, start=1):
        t.rows[i].cells[0].text = a
        t.rows[i].cells[1].text = b
    p("")
    bullets(
        [
            "不做：大地图、社交列表、复杂背包、百科弹层（MVP）。",
        ]
    )

    h("五、游戏主壳 — 布局与组件", 1)
    p("自上而下固定四段式骨架（竖屏单手友好，预留刘海与底部安全区）：")
    bullets(
        [
            "顶区（约视口高度 8%～12%）：右上固定 R、O、K、W 四维属性；左上可选弱进度（如「第 n/11 条议案」或「事件」）。",
            "主图区（模式 A，约 28%～38% 视口高）：场域/会场压强图—人群剪影、公会建筑、烛光影、柱廊与旗帜的抽象化；"
            "非 Q 版主角自拍主视觉。随局势档位切换插图，建议交叉淡化 0.4～0.6s；不因悬停某一选项切换。",
            "K 高时可在主图上轻叠加：略压暗、细暗角、细颗粒。",
            "案文区：短标题一行 + 可滚动多段正文；与主图明确分隔；正文区独立滚动，主图与底栏尽量稳定。",
            "底部操作区：2～3 个大按钮纵向列表；每钮 = 小圆立场头像（约 32～44dp）+ 主文案（同意/反对/弃权）。",
            "交互：点击后短暂锁定，禁止连点；状态更新后再步进。",
        ]
    )

    h("5.1 选项头像与 billStance 映射", 2)
    p("按钮小头像表示「这一票的政治脸谱」，与主图场域解耦；由内容数据 billStance 与选项类型查表，与 domain 数值独立配置但须与策划一致。")
    bt = doc.add_table(rows=3, cols=4)
    bt.style = "Table Grid"
    hdr = ("billStance", "同意", "反对", "弃权")
    for j, x in enumerate(hdr):
        bt.rows[0].cells[j].text = x
    bt.rows[1].cells[0].text = "terror（激进侧议案）"
    bt.rows[1].cells[1].text = "激进头像"
    bt.rows[1].cells[2].text = "保守头像"
    bt.rows[1].cells[3].text = "中立头像"
    bt.rows[2].cells[0].text = "order（秩序侧议案）"
    bt.rows[2].cells[1].text = "保守头像"
    bt.rows[2].cells[2].text = "激进头像"
    bt.rows[2].cells[3].text = "中立头像"
    p("")
    bullets(
        [
            "A10：仅同意、反对两键及对应两头像；隐藏弃权与中立头像。",
            "W 仅统计议案弃权；与 UI 展示规则一致。",
            "若个别条目需覆盖默认映射，使用内容表 choiceAvatarOverride，不在组件内写死。",
        ]
    )

    h("六、美术资源分拆 Brief（给生图 AI）", 1)
    bullets(
        [
            "场域插图套图（3～5 档）：同一透视下的气氛渐变（更秩序 ↔ 更革命化 ↔ 中性），与全篇色彩系统一致。",
            "立场头像三套：激进、保守、中立；统一圆形裁切；可与场域图统一为版画/油画边缘处理。",
            "空状态：主图或头像缺失时的极简占位（几何 + 图标）。",
        ]
    )

    h("七、明确不要（Negative）", 1)
    bullets(
        [
            "Q 版大头主视觉占满屏、现代办公室风、赛博 HUD、花哨粒子、抽卡式按钮光效。",
            "MVP 主流程内史实百科长文、多语言切换、复杂粒子剧情系统。",
            "A10 出现弃权或中立头像。",
        ]
    )

    h("八、可选交付规格（给执行 AI 的一句指令）", 1)
    bullets(
        [
            "A：竖屏 360×800 或 390×844 的结构说明 + 色板 + 字体层级 + 组件清单。",
            "B：主壳 + 标题页 + 结局页各一帧静态 Mockup，中文占位文案，含 R/O/K/W 与三键带头像。",
            "文生图工具可注明画幅 9:19；若中文乱码可英文标 layer 后人工替换中文。",
        ]
    )

    h("九、与工程分层的关系（摘要）", 1)
    bullets(
        [
            "场域主图档位：由 domain 根据 R/O（及可选 K）输出 chamberMood 等枚举供 UI 选图。",
            "按钮头像：由 content 中该步 billStance（或 per-choice override）+ agree/oppose/abstain 决定；UI 不写具体数值。",
            "流程仍由 flow 驱动具体 id；本文仅约束壳内区域与交互。",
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
