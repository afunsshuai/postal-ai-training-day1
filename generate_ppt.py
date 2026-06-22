#!/usr/bin/env python3
"""
安康邮政AI培训课程 - Day1 完整PPT生成器
生成精美全天培训课件（70页），上午理论 + 下午实操
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
import os

OUTPUT_PATH = '/Users/shuaishi/Desktop/进行中项目/邮政AI培训课程/Day1/安康邮政AI培训课程_Day1.pptx'
ASSETS_DIR = '/Users/shuaishi/Desktop/进行中项目/邮政AI培训课程/Day1/assets'

# ═══════════════════════════════════════════
# DESIGN SYSTEM
# ═══════════════════════════════════════════
C = {
    'green': RGBColor(0x2E, 0x7D, 0x32),
    'green_l': RGBColor(0xC8, 0xE6, 0xC9),
    'green_d': RGBColor(0x1B, 0x5E, 0x20),
    'blue': RGBColor(0x15, 0x65, 0xC0),
    'blue_l': RGBColor(0xBB, 0xDE, 0xFB),
    'orange': RGBColor(0xE6, 0x51, 0x00),
    'orange_l': RGBColor(0xFF, 0xE0, 0xB2),
    'purple': RGBColor(0x7B, 0x1F, 0xA2),
    'purple_l': RGBColor(0xE1, 0xBE, 0xE7),
    'red': RGBColor(0xD3, 0x2F, 0x2F),
    'red_l': RGBColor(0xFF, 0xCD, 0xD2),
    'dark_bg': RGBColor(0x0A, 0x1F, 0x0A),
    'bg': RGBColor(0xF5, 0xF5, 0xF5),
    'dark': RGBColor(0x33, 0x33, 0x33),
    'white': RGBColor(0xFF, 0xFF, 0xFF),
    'gray': RGBColor(0x66, 0x66, 0x66),
    'gold': RGBColor(0xFF, 0xD6, 0x00),
    'teal': RGBColor(0x00, 0x83, 0x8F),
    'black': RGBColor(0x00, 0x00, 0x00),
}
W = Inches(13.333)
H = Inches(7.5)

prs = Presentation()
prs.slide_width = W
prs.slide_height = H
BLANK = prs.slide_layouts[6]

slide_num = [0]  # mutable counter

# ═══════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════

def ns():
    slide_num[0] += 1
    return slide_num[0]

def sld():
    return prs.slides.add_slide(BLANK)

def bg(slide, color=C['bg']):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color

def rect(slide, l, t, w, h, fill=None, border=None, bw=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    s.line.fill.background()
    if fill: s.fill.solid(); s.fill.fore_color.rgb = fill
    if border: s.line.color.rgb = border; s.line.fill.solid()
    if bw: s.line.width = bw
    return s

def rrect(slide, l, t, w, h, fill=None, border=None, bw=None):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l, t, w, h)
    s.line.fill.background()
    if fill: s.fill.solid(); s.fill.fore_color.rgb = fill
    if border:
        s.line.fill.solid()
        s.line.color.rgb = border
    if bw: s.line.width = bw
    return s

def circle(slide, l, t, sz, fill=None):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, l, t, sz, sz)
    s.line.fill.background()
    if fill: s.fill.solid(); s.fill.fore_color.rgb = fill
    return s

def chevron(slide, l, t, w, h, fill=None):
    s = slide.shapes.add_shape(MSO_SHAPE.CHEVRON, l, t, w, h)
    s.line.fill.background()
    if fill: s.fill.solid(); s.fill.fore_color.rgb = fill
    return s

def arrow_r(slide, l, t, w, h, fill=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, l, t, w, h)
    s.line.fill.background()
    if fill: s.fill.solid(); s.fill.fore_color.rgb = fill
    return s

def tb(slide, l, t, w, h, text, size=18, color=C['dark'], bold=False, align=PP_ALIGN.LEFT, font='Microsoft YaHei', anchor=MSO_ANCHOR.TOP):
    txBox = slide.shapes.add_textbox(l, t, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font
    p.alignment = align
    return txBox

def mtb(slide, l, t, w, h, lines):
    """multi-text box. lines: list of {text,size,color,bold,align,mt,mb}"""
    txBox = slide.shapes.add_textbox(l, t, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ln.get('text', '')
        p.font.size = Pt(ln.get('size', 16))
        p.font.color.rgb = ln.get('color', C['dark'])
        p.font.bold = ln.get('bold', False)
        p.font.name = ln.get('font', 'Microsoft YaHei')
        p.alignment = ln.get('align', PP_ALIGN.LEFT)
        p.space_before = Pt(ln.get('mt', 0))
        p.space_after = Pt(ln.get('mb', 0))
    return txBox

def img(slide, name, l, t, w, h=None):
    path = os.path.join(ASSETS_DIR, name)
    if os.path.exists(path):
        if h: return slide.shapes.add_picture(path, l, t, w, h)
        else: return slide.shapes.add_picture(path, l, t, w)
    return None

def pn(slide):
    n = slide_num[0]
    tb(slide, Inches(12.2), Inches(7.05), Inches(0.9), Inches(0.3), str(n), size=10, color=C['gray'], align=PP_ALIGN.RIGHT)

def footer(slide):
    rect(slide, Inches(0), Inches(7.2), W, Inches(0.3), fill=C['green'])
    tb(slide, Inches(0.5), Inches(7.2), Inches(6), Inches(0.3), '安康邮政AI培训 · Day1', size=9, color=C['white'])

def mhdr(slide, num, title, sub=None):
    """Module header page"""
    bg(slide, C['green'])
    circle(slide, Inches(10.5), Inches(-1.5), Inches(6), fill=C['green_d'])
    circle(slide, Inches(-2), Inches(5), Inches(4), fill=C['green_d'])
    tb(slide, Inches(1), Inches(1.8), Inches(3), Inches(0.6), f'模块 {num}', size=20, color=RGBColor(0xAA, 0xDD, 0xAA), bold=True)
    tb(slide, Inches(1), Inches(2.5), Inches(11), Inches(1.2), title, size=44, color=C['white'], bold=True)
    if sub: tb(slide, Inches(1), Inches(3.9), Inches(11), Inches(0.8), sub, size=22, color=RGBColor(0xAA, 0xDD, 0xAA))
    footer(slide)

def ctitle(slide, title, sub=None):
    """Content page with top bar"""
    bg(slide, C['bg'])
    rect(slide, Inches(0), Inches(0), W, Inches(0.06), fill=C['green'])
    tb(slide, Inches(0.8), Inches(0.25), Inches(11), Inches(0.7), title, size=28, color=C['green'], bold=True)
    if sub: tb(slide, Inches(0.8), Inches(0.85), Inches(11), Inches(0.5), sub, size=15, color=C['gray'])

def card(slide, l, t, w, h, title, body, color, icon=None):
    """Content card"""
    rrect(slide, l, t, w, h, fill=C['white'], border=color)
    # header bar
    bar_h = Inches(0.5)
    rrect(slide, l, t, w, bar_h, fill=color)
    title_x = l + Inches(0.2)
    if icon:
        tb(slide, title_x, t + Inches(0.03), Inches(0.4), Inches(0.45), icon, size=20, align=PP_ALIGN.LEFT)
        title_x += Inches(0.35)
    tb(slide, title_x, t + Inches(0.05), w - Inches(0.6), Inches(0.45), title, size=15, color=C['white'], bold=True)
    if isinstance(body, str):
        tb(slide, l + Inches(0.2), t + Inches(0.6), w - Inches(0.4), h - Inches(0.75), body, size=12, color=C['dark'])
    elif isinstance(body, list):
        mtb(slide, l + Inches(0.2), t + Inches(0.6), w - Inches(0.4), h - Inches(0.75), body)

def callout(slide, text, color=C['orange'], l=Inches(0.8), w=Inches(11.7)):
    rrect(slide, l, Inches(6.4), w, Inches(0.55), fill=color)
    tb(slide, l + Inches(0.3), Inches(6.4), w - Inches(0.6), Inches(0.55), text, size=13, color=C['white'], bold=True)

def accent_bar(slide, l, t, w, color=C['green']):
    rect(slide, l, t, w, Inches(0.04), fill=color)

def step_flow(slide, steps, y=Inches(3.5)):
    """Horizontal step flow. steps: [(text, color), ...]"""
    n = len(steps)
    step_w = Inches(10.5 / n)
    start_x = Inches(1.5)
    for i, (text, color) in enumerate(steps):
        x = start_x + i * step_w
        rrect(slide, x, y + Inches(0.2), step_w - Inches(0.15), Inches(1.2), fill=color)
        tb(slide, x + Inches(0.1), y + Inches(0.35), step_w - Inches(0.35), Inches(0.9), text, size=14, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
        if i < n - 1:
            arr_x = x + step_w - Inches(0.1)
            arrow_r(slide, arr_x, y + Inches(0.55), Inches(0.15), Inches(0.5), fill=C['gray'])

def two_col(slide, l_title, l_body, l_color, r_title, r_body, r_color):
    """Two-column layout"""
    cw = Inches(5.3)
    # Left
    rrect(slide, Inches(0.8), Inches(1.6), cw, Inches(4.8), fill=C['white'], border=l_color)
    rrect(slide, Inches(0.8), Inches(1.6), cw, Inches(0.5), fill=l_color)
    tb(slide, Inches(1.0), Inches(1.65), cw - Inches(0.4), Inches(0.45), l_title, size=16, color=C['white'], bold=True)
    if isinstance(l_body, str):
        tb(slide, Inches(1.0), Inches(2.25), cw - Inches(0.4), Inches(3.8), l_body, size=13, color=C['dark'])
    else:
        mtb(slide, Inches(1.0), Inches(2.25), cw - Inches(0.4), Inches(3.8), l_body)
    # Right
    rx = Inches(7.2)
    rrect(slide, rx, Inches(1.6), cw, Inches(4.8), fill=C['white'], border=r_color)
    rrect(slide, rx, Inches(1.6), cw, Inches(0.5), fill=r_color)
    tb(slide, rx + Inches(0.2), Inches(1.65), cw - Inches(0.4), Inches(0.45), r_title, size=16, color=C['white'], bold=True)
    if isinstance(r_body, str):
        tb(slide, rx + Inches(0.2), Inches(2.25), cw - Inches(0.4), Inches(3.8), r_body, size=13, color=C['dark'])
    else:
        mtb(slide, rx + Inches(0.2), Inches(2.25), cw - Inches(0.4), Inches(3.8), r_body)


# ═══════════════════════════════════════════
# BUILD ALL SLIDES
# ═══════════════════════════════════════════

# ── PAGE 1: COVER ──
s = sld(); bg(s, C['dark_bg'])
for i in range(3): circle(s, Inches(-1+i*5), Inches(8-i*3), Inches(3+i), fill=C['green_d'])
rect(s, Inches(0), Inches(0), W, Inches(0.06), fill=C['gold'])
tb(s, Inches(1.5), Inches(1.8), Inches(10.5), Inches(1.0), 'AI赋能邮政基层工作', size=56, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
tb(s, Inches(2), Inches(3.0), Inches(9.5), Inches(0.8), '从工具认知到场景落地的一天实战课', size=30, color=RGBColor(0xAA,0xDD,0xAA), align=PP_ALIGN.CENTER)
rect(s, Inches(5.5), Inches(3.9), Inches(2.3), Inches(0.03), fill=C['gold'])
tb(s, Inches(2), Inches(4.3), Inches(9.5), Inches(0.6), '陕西省安康市邮政公司 · 2026年', size=20, color=RGBColor(0xBB,0xBB,0xBB), align=PP_ALIGN.CENTER)
tb(s, Inches(2), Inches(5.2), Inches(9.5), Inches(0.5), '培训讲师：__________    培训日期：__________', size=16, color=RGBColor(0x99,0x99,0x99), align=PP_ALIGN.CENTER)
rect(s, Inches(0), Inches(7.2), W, Inches(0.3), fill=C['gold'])
tb(s, Inches(0.5), Inches(7.2), Inches(5), Inches(0.3), '安康邮政 · AI赋能实战培训', size=10, color=C['green_d'], bold=True)
n1 = ns()

# ── PAGE 2: COURSE OBJECTIVES ──
s = sld(); ctitle(s, '课程核心目标', '构建"合规、高效、智能"的现代化办公新范式')
goals = [
    ("🚀", "效率飞跃", "极致提效", "将原本数小时的资料搜集、\n初稿撰写与数据整理，\n通过AI流程压缩至半小时内", C['green']),
    ("🛡️", "质量护航", "专业合规", "基于行业规范产出\n格式标准、逻辑严谨的\n专业公文与宣传物料", C['blue']),
    ("🎯", "能力赋能", "场景落地", "从会用工具进阶到会建流程\n沉淀适配本岗位的\n标准化作业SOP", C['orange']),
]
for i,(ico,title,sub,desc,clr) in enumerate(goals):
    x = Inches(0.8+i*4.1); y = Inches(1.6)
    rrect(s, x, y, Inches(3.8), Inches(4.8), fill=C['white'], border=clr)
    circle(s, x+Inches(1.2), y+Inches(0.4), Inches(1.4), fill=clr)
    tb(s, x+Inches(1.2), y+Inches(0.55), Inches(1.4), Inches(1.0), ico, size=40, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.3), y+Inches(2.1), Inches(3.2), Inches(0.5), title, size=24, color=clr, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.3), y+Inches(2.5), Inches(3.2), Inches(0.4), sub, size=14, color=C['gray'], align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.3), y+Inches(3.2), Inches(3.2), Inches(1.2), desc, size=13, color=C['dark'], align=PP_ALIGN.CENTER)
footer(s); pn(s); n1=ns()

# ── PAGE 3: COURSE OVERVIEW TIMELINE ──
s = sld(); ctitle(s, '全天课程总览', '上午理论认知 + 下午动手实操，环环相扣')
img(s, 'timeline.png', Inches(0.5), Inches(1.5), Inches(12.3), Inches(4.8))
callout(s, '💡 核心设计理念：先建立认知框架，再通过动手实操将知识转化为能力', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 4: PARTICIPANT PROFILE ──
s = sld(); ctitle(s, '课程面向对象', '覆盖邮政系统核心岗位，助力不同角色能力升级')
roles = [
    ("🏢", "管理层", "各级负责人\n掌握AI应用方向\n推动组织效能提升", C['green']),
    ("📝", "办公室/行政", "行政办公人员\n公文处理与汇报\n材料撰写提效", C['blue']),
    ("📊", "经营分析岗", "业务分析人员\n数据洞察与决策\n经营研判支撑", C['orange']),
    ("🏪", "一线网点", "网点员工\n宣传物料制作\n客户服务与沟通", C['purple']),
]
for i,(ico,role,desc,clr) in enumerate(roles):
    x = Inches(0.6+i*3.15); y = Inches(1.6)
    rrect(s, x, y, Inches(2.9), Inches(4.5), fill=C['white'], border=clr)
    circle(s, x+Inches(0.75), y+Inches(0.3), Inches(1.4), fill=clr)
    tb(s, x+Inches(0.75), y+Inches(0.45), Inches(1.4), Inches(1.0), ico, size=40, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(2.0), Inches(2.5), Inches(0.5), role, size=20, color=clr, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(2.6), Inches(2.5), Inches(1.5), desc, size=13, color=C['dark'], align=PP_ALIGN.CENTER)
footer(s); pn(s); n1=ns()

# ── PAGE 5: MODULE 1 HEADER ──
s = sld(); mhdr(s, '一', 'AI认知破冰', '建立正确的AI认知基线，了解工具边界与合规红线')
pn(s); n1=ns()

# ── PAGE 6: OPENING INTERACTION ──
s = sld(); ctitle(s, '开场互动：你觉得AI能帮你做什么？')
# Large question card
rrect(s, Inches(2), Inches(1.8), Inches(9.3), Inches(3.0), fill=C['white'], border=C['green'])
mtb(s, Inches(2.5), Inches(2.0), Inches(8.3), Inches(2.5), [
    {'text':'🤔 思考三个问题：', 'size':22, 'bold':True, 'color':C['green']},
    {'text':'', 'size':8},
    {'text':'❓ 你听说过哪些AI工具？是否亲自用过？', 'size':18, 'color':C['dark'], 'mt':10},
    {'text':'❓ 你最希望AI帮你解决工作中的什么痛点？', 'size':18, 'color':C['dark'], 'mt':15},
    {'text':'❓ 你对AI有什么期待？又有什么担心？', 'size':18, 'color':C['dark'], 'mt':15},
])
callout(s, '📋 请与身边同事讨论3分钟，每组选一位代表分享', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 7: AI CAPABILITY BOUNDARY ──
s = sld(); ctitle(s, 'AI的能力边界：能做什么 vs 不能做什么')
two_col(s,
    '✅ AI擅长的事', [{'text':'• 信息整理与分类汇总','size':14,'color':C['dark'],'mt':5},{'text':'• 文字内容快速生成与润色','size':14,'color':C['dark'],'mt':8},{'text':'• 基础数据分析与趋势识别','size':14,'color':C['dark'],'mt':8},{'text':'• 格式标准化与合规校验','size':14,'color':C['dark'],'mt':8},{'text':'• 多语言翻译与话术优化','size':14,'color':C['dark'],'mt':8},{'text':'• 图片生成与视觉设计辅助','size':14,'color':C['dark'],'mt':8},{'text':'• 知识快速检索与问答','size':14,'color':C['dark'],'mt':8}],
    C['green'],
    '❌ AI不擅长的事', [{'text':'• 代替人的业务判断与决策','size':14,'color':C['dark'],'mt':5},{'text':'• 保证100%事实准确（需复核）','size':14,'color':C['dark'],'mt':8},{'text':'• 理解未表达的隐含需求','size':14,'color':C['dark'],'mt':8},{'text':'• 处理涉密和敏感信息','size':14,'color':C['dark'],'mt':8},{'text':'• 创造性地解决全新问题','size':14,'color':C['dark'],'mt':8},{'text':'• 承担工作责任与后果','size':14,'color':C['dark'],'mt':8},{'text':'• 替代人际沟通与情感连接','size':14,'color':C['dark'],'mt':8}],
    C['red'])
callout(s, '🔑 核心理念：AI是提效工具，不是决策替代者——人是主导，AI是辅助', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 8: AI TOOLS OVERVIEW ──
s = sld(); ctitle(s, '主流AI工具一览', '每个工具各有所长，分工明确')
tools = [
    ("豆包", "全功能AI助手\n文字/图片/语音\n多模态处理", C['green'], "办公提效\n首选入口"),
    ("即梦AI", "视觉设计专家\n海报/宣传图\n风格化生成", C['orange'], "宣传物料\n制作利器"),
    ("DeepSeek", "深度推理引擎\n专业内容加工\n逻辑校验与润色", C['blue'], "专业文档\n深度分析"),
    ("扣子", "智能体搭建平台\n知识库+工作流\n流程自动化", C['purple'], "管理数字化\n流程落地"),
]
for i,(name,desc,clr,tag) in enumerate(tools):
    x = Inches(0.5+i*3.2); y = Inches(1.5)
    rrect(s, x, y, Inches(2.9), Inches(4.8), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(2.9), Inches(2.0), fill=clr)
    tb(s, x+Inches(0.2), y+Inches(0.3), Inches(2.5), Inches(0.6), name, size=28, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(1.0), Inches(2.5), Inches(0.5), tag, size=12, color=RGBColor(0xFF,0xFF,0x80), align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(2.3), Inches(2.5), Inches(2.2), desc, size=13, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '💡 今天重点学习豆包 + 即梦（人人可用），了解 DeepSeek + 扣子（认知拓展）', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 9: TOOL DIVISION ──
s = sld(); ctitle(s, '工具分工：让专业的AI做专业的事')
img(s, 'tools_quadrant.png', Inches(1.0), Inches(1.3), Inches(11.3), Inches(5.0))
callout(s, '📌 豆包 = 信息整合与呈现的加速器  |  DeepSeek = 专业内容深度加工的打磨器', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 10: COMPLIANCE RED LINES ──
s = sld(); ctitle(s, 'AI合规使用：不可逾越的四条红线', '安全合规是AI应用的生命线')
img(s, 'red_lines.png', Inches(0.3), Inches(1.3), Inches(12.7), Inches(4.0))
callout(s, '⚠️ 课堂金句：AI输出质量，不取决于你问得多长，而取决于你给没给清楚任务边界。', C['red'])
footer(s); pn(s); n1=ns()

# ── PAGE 11: MODULE 1 SUMMARY ──
s = sld(); ctitle(s, '模块一 小结', 'AI认知破冰')
summaries = [
    ("认知建立", "AI是强大的辅助工具，\n不是万能替代者", C['green']),
    ("工具定位", "不同AI各有所长，\n选对工具事半功倍", C['blue']),
    ("合规底线", "四条红线不可逾越，\n安全合规第一", C['red']),
    ("心态准备", "拥抱AI，主动学习，\n做AI的主人", C['orange']),
]
for i,(title,desc,clr) in enumerate(summaries):
    x = Inches(0.6+i*3.15); y = Inches(1.6)
    rrect(s, x, y, Inches(2.9), Inches(3.5), fill=C['white'], border=clr)
    circle(s, x+Inches(0.75), y+Inches(0.2), Inches(1.3), fill=clr)
    tb(s, x+Inches(0.2), y+Inches(1.7), Inches(2.5), Inches(0.5), title, size=18, color=clr, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(2.3), Inches(2.5), Inches(1.0), desc, size=13, color=C['dark'], align=PP_ALIGN.CENTER)
footer(s); pn(s); n1=ns()

# ── PAGE 12: MODULE 2 HEADER ──
s = sld(); mhdr(s, '二', '指挥AI的艺术', '掌握提示词五要素，让AI精准理解你的业务意图')
pn(s); n1=ns()

# ── PAGE 13: WHY PROMPT MATTERS ──
s = sld(); ctitle(s, '为什么清晰的指令至关重要？')
img(s, 'prompt_compare.png', Inches(0.3), Inches(1.3), Inches(12.7), Inches(4.5))
callout(s, '💡 给AI下达指令，就像给新员工布置任务——说得越清楚，结果越靠谱', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 14: FIVE ELEMENTS OVERVIEW ──
s = sld(); ctitle(s, '提示词五要素：给AI装上"任务导航"')
img(s, 'five_elements.png', Inches(0.3), Inches(1.2), Inches(12.7), Inches(5.0))
callout(s, '📌 口诀：角色定身份，任务定动作，材料定依据，标准定质量，边界定红线', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 15: ROLE + TASK DETAIL ──
s = sld(); ctitle(s, '要素详解（一）：角色 + 任务')
rrect(s, Inches(0.8), Inches(1.5), Inches(5.5), Inches(4.6), fill=C['white'], border=C['green'])
rrect(s, Inches(0.8), Inches(1.5), Inches(5.5), Inches(0.55), fill=C['green'])
tb(s, Inches(1.0), Inches(1.55), Inches(5.1), Inches(0.5), '① 角色 Role —— 明确AI的身份定位', size=18, color=C['white'], bold=True)
mtb(s, Inches(1.2), Inches(2.3), Inches(4.8), Inches(3.5), [
    {'text':'为什么重要？','size':16,'bold':True,'color':C['green']},
    {'text':'身份不同，AI的输出风格、知识范围、表达方式完全不同。','size':13,'color':C['dark'],'mt':5},
    {'text':'','size':5},
    {'text':'正确示范：','size':14,'bold':True,'color':C['green']},
    {'text':'"你是一名熟悉邮政网点营销宣传的文案助手"','size':13,'color':C['dark'],'mt':3},
    {'text':'"你是一名政企单位管理汇报助手"','size':13,'color':C['dark'],'mt':3},
    {'text':'','size':5},
    {'text':'错误示范：','size':14,'bold':True,'color':C['red']},
    {'text':'"你是一个专家"（太模糊）','size':13,'color':C['dark'],'mt':3},
])
rrect(s, Inches(7.0), Inches(1.5), Inches(5.5), Inches(4.6), fill=C['white'], border=C['blue'])
rrect(s, Inches(7.0), Inches(1.5), Inches(5.5), Inches(0.55), fill=C['blue'])
tb(s, Inches(7.2), Inches(1.55), Inches(5.1), Inches(0.5), '② 任务 Task —— 定义具体要做什么', size=18, color=C['white'], bold=True)
mtb(s, Inches(7.4), Inches(2.3), Inches(4.8), Inches(3.5), [
    {'text':'为什么重要？','size':16,'bold':True,'color':C['blue']},
    {'text':'动作越具体，AI的输出越精准。','size':13,'color':C['dark'],'mt':5},
    {'text':'','size':5},
    {'text':'正确示范：','size':14,'bold':True,'color':C['blue']},
    {'text':'"生成一份管理汇报框架"','size':13,'color':C['dark'],'mt':3},
    {'text':'"撰写助农产品宣传标题和海报文案"','size':13,'color':C['dark'],'mt':3},
    {'text':'','size':5},
    {'text':'错误示范：','size':14,'bold':True,'color':C['red']},
    {'text':'"帮我写个东西"（太模糊）','size':13,'color':C['dark'],'mt':3},
])
callout(s, '🎯 身份越精准，输出越专业；任务越明确，结果越可用', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 16: MATERIAL + STANDARD + BOUNDARY ──
s = sld(); ctitle(s, '要素详解（二）：材料 + 标准 + 边界')
for i,(num,title,desc,examples,clr) in enumerate([
    ('③','材料 Material','提供执⾏依据','"粘贴脱敏后的业务素材数据"\n"参考以下会议纪要..."',C['orange']),
    ('④','标准 Standard','设定质量要求','"语言正式、结构清晰、适合领导汇报"\n"通俗接地气、适合乡镇居民阅读"',C['purple']),
    ('⑤','边界 Boundary','划定执行红线','"不编造虚假数据"\n"不确定内容标注需核实"\n"不超出材料本身作确定性判断"',C['red']),
]):
    x = Inches(0.5+i*4.2); y = Inches(1.5)
    rrect(s, x, y, Inches(3.9), Inches(4.6), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(3.9), Inches(0.55), fill=clr)
    tb(s, x+Inches(0.2), y+Inches(0.05), Inches(3.5), Inches(0.5), f'{num} {title}', size=18, color=C['white'], bold=True)
    tb(s, x+Inches(0.2), y+Inches(0.7), Inches(3.5), Inches(0.4), desc, size=14, bold=True, color=clr)
    mtb(s, x+Inches(0.2), y+Inches(1.3), Inches(3.5), Inches(3.0), [
        {'text':e,'size':13,'color':C['dark'],'mt':8} for e in examples.split('\n')
    ])
callout(s, '🧩 五要素组合使用效果最佳：角色 + 任务 + 材料 + 标准 + 边界', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 17: BAD EXAMPLE ──
s = sld(); ctitle(s, '反面案例：模糊指令得到的模糊结果')
rrect(s, Inches(0.8), Inches(1.5), Inches(5.5), Inches(4.5), fill=C['red_l'], border=C['red'])
mtb(s, Inches(1.2), Inches(1.8), Inches(4.8), Inches(3.8), [
    {'text':'❌ 用户输入：', 'size':18, 'bold':True, 'color':C['red']},
    {'text':'"帮我做个汇报"', 'size':16, 'color':C['red'], 'mt':10},
    {'text':'', 'size':8},
    {'text':'AI输出的问题：', 'size':16, 'bold':True, 'color':C['dark'], 'mt':10},
    {'text':'• 不知道是什么汇报（经营？安全？培训？）', 'size':13, 'color':C['dark'], 'mt':5},
    {'text':'• 不知道给谁看（领导？同事？上级？）', 'size':13, 'color':C['dark'], 'mt':5},
    {'text':'• 不知道用什么素材（数据在哪？）', 'size':13, 'color':C['dark'], 'mt':5},
    {'text':'• 不知道格式要求（PPT？文档？）', 'size':13, 'color':C['dark'], 'mt':5},
    {'text':'• 结果：泛泛而谈，无法直接使用', 'size':13, 'color':C['dark'], 'mt':5},
])
rrect(s, Inches(7.0), Inches(1.5), Inches(5.5), Inches(4.5), fill=C['green_l'], border=C['green'])
mtb(s, Inches(7.4), Inches(1.8), Inches(4.8), Inches(3.8), [
    {'text':'✅ 正确输入（五要素法）：', 'size':18, 'bold':True, 'color':C['green']},
    {'text':'"请你作为政企单位管理汇报助手，\n根据以下脱敏材料，生成一份安康\n邮政管理工作汇报框架。要求：\n1. 语言正式、稳妥\n2. 结构清晰，适合领导汇报\n3. 不编造数据\n4. 不确定内容标注需核实\n5. 按"总体情况→主要问题→原因\n   分析→下一步措施"输出\n\n【粘贴脱敏材料】"', 'size':12, 'color':C['dark'], 'mt':5},
])
callout(s, '⚡ 对比：清晰指令一次性获得可用结果，模糊指令反复修改浪费时间', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 18: LIVE DEMO ──
s = sld(); ctitle(s, '现场演示：用豆包撰写一则活动通知', '看看清晰指令如何一次性产出高质量结果')
rrect(s, Inches(1.5), Inches(1.5), Inches(10.3), Inches(4.5), fill=C['white'], border=C['green'])
mtb(s, Inches(2.0), Inches(1.8), Inches(9.3), Inches(3.8), [
    {'text':'🎯 演示任务：为安康邮政XX网点撰写助农惠民活动通知', 'size':20, 'bold':True, 'color':C['green']},
    {'text':'', 'size':5},
    {'text':'操作步骤：', 'size':16, 'bold':True, 'color':C['blue']},
    {'text':'① 打开豆包 → ② 输入五要素提示词 → ③ 查看生成结果 → ④ 微调优化', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':5},
    {'text':'提示词包含：角色（网点宣传文案助手）+ 任务（生成活动通知+标题+朋友圈文案）\n+ 材料（活动时间/地点/产品信息）+ 标准（接地气、亲切、适合乡镇居民）\n+ 边界（不夸大福利、不承诺无法兑现的服务）', 'size':14, 'color':C['gray'], 'mt':5},
    {'text':'', 'size':5},
    {'text':'预期产出：① 活动主标题 ② 海报短文案 ③ 朋友圈宣传文 ④ 客户转发短文案', 'size':15, 'bold':True, 'color':C['orange']},
])
callout(s, '📱 请打开手机上的豆包APP，跟着一起操作！', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 19: INTERACTIVE EXERCISE ──
s = sld(); ctitle(s, '互动练习：请你来写提示词', '用五要素法完成一个真实场景练习')
rrect(s, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.5), fill=C['white'], border=C['blue'])
mtb(s, Inches(1.5), Inches(1.8), Inches(10.3), Inches(3.8), [
    {'text':'📝 练习任务', 'size':22, 'bold':True, 'color':C['blue']},
    {'text':'', 'size':5},
    {'text':'场景：你所在的安康邮政网点准备在端午节前做一场"包粽子·送安康"的社区活动，\n需要邀请周边居民参加，同时推广邮政储蓄和快递业务。', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':5},
    {'text':'请按五要素法撰写提示词：', 'size':16, 'bold':True, 'color':C['green'], 'mt':5},
    {'text':'① 角色：____________________    ② 任务：____________________', 'size':14, 'color':C['gray'], 'mt':8},
    {'text':'③ 材料：____________________    ④ 标准：____________________', 'size':14, 'color':C['gray'], 'mt':5},
    {'text':'⑤ 边界：____________________', 'size':14, 'color':C['gray'], 'mt':5},
])
callout(s, '⏱ 5分钟练习 → 小组互评 → 讲师点评最优提示词', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 20: MODULE 3 HEADER ──
s = sld(); mhdr(s, '三', 'AI辅助公文与汇报', '从零散素材到管理成果的AI赋能六步法')
pn(s); n1=ns()

# ── PAGE 21: SIX STEPS OVERVIEW ──
s = sld(); ctitle(s, '六步提效法：AI辅助办公核心工作流', '从零散信息到管理决策成果的全流程转化')
img(s, 'six_steps.png', Inches(0.3), Inches(1.3), Inches(12.7), Inches(2.5))
# Detailed steps
steps_detail = [
    ("① 先脱敏", "坚持涉密不上网\n敏感信息脱敏处理", C['red']),
    ("② 豆包整理", "多模态素材归集\n自动分类提炼", C['green']),
    ("③ AI分析", "深度经营分析\n精准定位问题", C['blue']),
    ("④ 生成汇报", "一键生成框架\n快速搭建结构", C['green']),
    ("⑤ 润色优化", "公文润色\n逻辑校验表达", C['blue']),
    ("⑥ 人工复核", "核事实/核数据\n核口径/核风险", C['orange']),
]
for i,(step,desc,clr) in enumerate(steps_detail):
    x = Inches(0.3+i*2.15); y = Inches(4.0)
    rrect(s, x, y, Inches(1.95), Inches(2.2), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(1.95), Inches(0.5), fill=clr)
    tb(s, x+Inches(0.1), y+Inches(0.05), Inches(1.75), Inches(0.45), step, size=14, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.1), y+Inches(0.65), Inches(1.75), Inches(1.3), desc, size=11, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '🔑 核心思想：人机协同——让AI做基础处理，让人做决策把关', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 22: STEPS 1-2 ──
s = sld(); ctitle(s, 'Step 1-2：脱敏 + 多模态素材一键整理', '先筑牢安全防线，再用豆包整合碎片信息')
accent_bar(s, Inches(0.8), Inches(3.5), Inches(11.7), C['red'])
tb(s, Inches(0.8), Inches(1.5), Inches(11), Inches(0.5), '🔒 Step 1: 先脱敏 —— 筑牢安全第一道防线', size=20, color=C['red'], bold=True)
mtb(s, Inches(1.2), Inches(2.1), Inches(11), Inches(1.2), [
    {'text':'• 涉密信息绝对禁止输入AI  • 敏感数据先做脱敏处理（替换真实数字、隐藏姓名身份证号等）', 'size':14, 'color':C['dark']},
    {'text':'• 核心经营数据做模糊化处理  • 客户隐私信息一律删除后再输入', 'size':14, 'color':C['dark'], 'mt':5},
])
accent_bar(s, Inches(0.8), Inches(3.7), Inches(11.7), C['green'])
tb(s, Inches(0.8), Inches(3.9), Inches(11), Inches(0.5), '📦 Step 2: 豆包整理 —— 全域素材一键归集', size=20, color=C['green'], bold=True)
mtb(s, Inches(1.2), Inches(4.5), Inches(11), Inches(1.8), [
    {'text':'支持的素材类型：', 'size':14, 'bold':True, 'color':C['dark']},
    {'text':'📝 网点反馈文字  📊 Excel/数据截图  📸 会议白板纪要  🎙 现场录音转写  💬 客户投诉工单  📱 工作群聊天截图', 'size':13, 'color':C['gray'], 'mt':5},
    {'text':'输出结果：按"经营发展、网点服务、客户投诉、存在问题、下一步建议"分类的结构化素材清单', 'size':14, 'color':C['dark'], 'mt':10},
])
callout(s, '⚡ 效率对比：传统人工整理2小时 → AI处理5分钟', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 23: STEP 3 ──
s = sld(); ctitle(s, 'Step 3：从素材到公文初稿', '豆包整理素材 → 生成结构化公文初稿')
# Flow
for i,(label,clr) in enumerate([('零散素材',C['red']),('豆包整理归类',C['green']),('结构化素材清单',C['blue']),('公文初稿',C['green'])]):
    x = Inches(0.5+i*3.2); y = Inches(2.0)
    rrect(s, x, y, Inches(2.7), Inches(1.8), fill=clr)
    tb(s, x+Inches(0.15), y+Inches(0.6), Inches(2.4), Inches(0.6), label, size=18, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    if i < 3: arrow_r(s, x+Inches(2.75), y+Inches(0.65), Inches(0.4), Inches(0.5), fill=C['gray'])
# Bottom example
rrect(s, Inches(0.8), Inches(4.3), Inches(11.7), Inches(2.0), fill=C['white'], border=C['green'])
mtb(s, Inches(1.2), Inches(4.5), Inches(11.0), Inches(1.6), [
    {'text':'📄 公文初稿示例（豆包生成，DeepSeek润色后）：', 'size':15, 'bold':True, 'color':C['green']},
    {'text':'"近期，部分网点在服务规范执行、客户诉求响应、现场管理等方面仍存在薄弱环节，客户投诉有所增加。\n下一步，应进一步加强员工培训，强化现场管理，压实服务质量管控责任，推动服务水平持续提升。"', 'size':13, 'color':C['dark'], 'mt':5},
])
callout(s, '💡 关键转变：从"从零撰写"变为"智能生成 + 人工优化"', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 24: BUSINESS ANALYSIS ──
s = sld(); ctitle(s, '经营分析快速掌握：五步分析法')
steps_flow = [("① 看趋势", C['green']), ("② 找异常", C['red']), ("③ 比结构", C['blue']), ("④ 挖原因", C['orange']), ("⑤ 提措施", C['purple'])]
step_flow(s, steps_flow, Inches(1.5))
# Detail cards
details = [
    (C['green'], "看趋势", "观察同比、环比变化\n了解业务发展动态"),
    (C['red'], "找异常", "识别明显升降或\n波动大的指标"),
    (C['blue'], "比结构", "分析问题集中在哪个\n区域、网点或业务线"),
    (C['orange'], "挖原因", "从多维度探究\n根本原因"),
    (C['purple'], "提措施", "制定短、中、长期\n多层次解决方案"),
]
for i,(clr,title,desc) in enumerate(details):
    x = Inches(0.5+i*2.5); y = Inches(3.5)
    rrect(s, x, y, Inches(2.3), Inches(2.5), fill=C['white'], border=clr)
    circle(s, x+Inches(0.65), y+Inches(0.2), Inches(1.0), fill=clr)
    tb(s, x+Inches(0.2), y+Inches(1.4), Inches(1.9), Inches(0.4), title, size=16, color=clr, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(1.9), Inches(1.9), Inches(1.0), desc, size=11, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '🎯 一份分析，多种用途：领导汇报版 / 整改清单版 / 基层执行版', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 25: STEPS 4-5 ──
s = sld(); ctitle(s, 'Step 4-5：一键生成汇报框架 + 内容优化', '从分析结论到规范化汇报成果')
two_col(s,
    '📊 豆包：快速搭建汇报框架',
    [{'text':'核心理念：先搭骨架，后填血肉','size':14,'bold':True,'color':C['green'],'mt':3},
     {'text':'','size':5},
     {'text':'① 设计汇报框架','size':14,'bold':True,'mt':5},
     {'text':'"生成《安康邮政管理工作汇报》\n框架，含总体情况、重点工作、\n主要问题、原因分析、下季度规划"','size':12,'color':C['gray'],'mt':3},
     {'text':'','size':5},
     {'text':'② 生成PPT提纲','size':14,'bold':True,'mt':5},
     {'text':'基于框架生成6-8页PPT提纲\n（含标题与核心观点）','size':12,'color':C['gray'],'mt':3},
     {'text':'','size':5},
     {'text':'③ 一键转PPT','size':14,'bold':True,'mt':5},
     {'text':'粘贴Markdown大纲至AI PPT工具\n自动生成完整PPT初稿','size':12,'color':C['gray'],'mt':3}],
    C['green'],
    '✍️ DeepSeek：公文润色与合规校验',
    [{'text':'优化方向：','size':14,'bold':True,'color':C['blue'],'mt':3},
     {'text':'','size':5},
     {'text':'🔤 语言优化','size':14,'bold':True,'mt':5},
     {'text':'口语化表达 → 正式公文语言\n保持原意不变，语言正式简洁','size':12,'color':C['gray'],'mt':3},
     {'text':'','size':5},
     {'text':'🔍 逻辑闭环','size':14,'bold':True,'mt':5},
     {'text':'确保因果关系完整\n问题→原因→措施 逻辑链条清晰','size':12,'color':C['gray'],'mt':3},
     {'text':'','size':5},
     {'text':'✅ 合规校验','size':14,'bold':True,'mt':5},
     {'text':'统一专业术语与口径\n识别并修正敏感表述','size':12,'color':C['gray'],'mt':3}],
    C['blue'])
callout(s, '💡 两种高效交付形态：结构化PPT提纲（详细汇报） + 一页纸决策汇报（快速传达）', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 26: STANDARDIZED TALK 1 ──
s = sld(); ctitle(s, '标准化话术（一）：对上汇报四步法', '效率与事实并重，体现专业的业务判断力')
rrect(s, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.5), fill=C['white'], border=C['green'])
mtb(s, Inches(1.5), Inches(1.8), Inches(10.3), Inches(3.8), [
    {'text':'黄金结构：先说结论 → 再说依据 → 客观说明问题 → 最后提出措施', 'size':22, 'bold':True, 'color':C['green']},
    {'text':'', 'size':8},
    {'text':'典型示例：', 'size':18, 'bold':True, 'color':C['blue'], 'mt':10},
    {'text':'', 'size':5},
    {'text':'"本月部分网点服务质量波动，客户投诉环比上升15%。"  ← 先说结论', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'"初步分析核心原因是新员工实操不熟练，重点集中在A、B、C三个片区。"  ← 再说依据', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'"下一步建议开展专项培训与带教整改，预计两周内完成。"  ← 最后提措施', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':8},
    {'text':'核心原则：结论先行 → 数据支撑 → 问题不回避 → 措施可落地', 'size':16, 'bold':True, 'color':C['orange'], 'mt':8},
])
callout(s, '🎯 用AI辅助：输入要点 → AI生成标准化汇报话术 → 人工复核调整', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 27: STANDARDIZED TALK 2 ──
s = sld(); ctitle(s, '标准化话术（二）：客户沟通四步法', '温度与边界平衡，建立客户信任')
rrect(s, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.5), fill=C['white'], border=C['blue'])
mtb(s, Inches(1.5), Inches(1.8), Inches(10.3), Inches(3.8), [
    {'text':'黄金结构：诚恳致歉 → 正视问题 → 说明流程 → 保留边界', 'size':22, 'bold':True, 'color':C['blue']},
    {'text':'', 'size':8},
    {'text':'典型示例：', 'size':18, 'bold':True, 'color':C['green'], 'mt':10},
    {'text':'', 'size':5},
    {'text':'"非常抱歉给您带来不佳体验。"  ← 诚恳致歉', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'"我们已记录您的问题，目前正按标准流程核查。"  ← 正视问题 + 说明流程', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'"处理结果确定后会第一时间反馈，同时我们也会优化流程避免同类问题。"  ← 保留边界 + 改进承诺', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':8},
    {'text':'核心原则：态度诚恳 → 流程透明 → 承诺适度 → 守住合规底线', 'size':16, 'bold':True, 'color':C['orange'], 'mt':8},
])
callout(s, '⚠️ 红线提醒：涉及赔付、重大投诉等敏感事项，AI仅供参考，必须人工处理', C['red'])
footer(s); pn(s); n1=ns()

# ── PAGE 28: MODULE 3 SUMMARY ──
s = sld(); ctitle(s, '模块三 小结', 'AI辅助公文与汇报')
items = [("六步提效法", "脱敏→整理→分析→汇报→优化→复核", C['green']),
         ("工具协作", "豆包整理+DeepSeek润色+豆包呈现", C['blue']),
         ("标准化话术", "对上汇报四步法 + 客户沟通四步法", C['orange'])]
for i,(t,d,c) in enumerate(items):
    x = Inches(0.8+i*4.1); y = Inches(2.0)
    rrect(s, x, y, Inches(3.8), Inches(3.0), fill=C['white'], border=c)
    circle(s, x+Inches(1.2), y+Inches(0.2), Inches(1.3), fill=c)
    tb(s, x+Inches(0.2), y+Inches(1.7), Inches(3.4), Inches(0.5), t, size=20, color=c, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(2.3), Inches(3.4), Inches(0.8), d, size=13, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '✅ 核心能力：从"写不出来"到"会建流程"，效率提升10倍', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 29: MODULE 4 HEADER ──
s = sld(); mhdr(s, '四', 'AI赋能网点宣传', '用豆包写文案 + 即梦做设计，一个人也能快速做出一套宣传物料')
pn(s); n1=ns()

# ── PAGE 30: PAIN POINTS ──
s = sld(); ctitle(s, '网点宣传的真实痛点', '为什么我们需要改变？')
img(s, 'pain_points.png', Inches(0.3), Inches(1.3), Inches(12.7), Inches(4.5))
callout(s, '💡 破局之道：构建"轻量化营销"体系——无需专业设备，无需高额预算', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 31: BREAKTHROUGH ──
s = sld(); ctitle(s, '破局之道：轻量化营销体系', '让每一位柜员都能成为宣传的主角')
rrect(s, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.5), fill=C['white'], border=C['green'])
mtb(s, Inches(1.5), Inches(1.8), Inches(10.3), Inches(3.8), [
    {'text':'核心理念', 'size':22, 'bold':True, 'color':C['green']},
    {'text':'把"我想做宣传但没人写、没人设计、没预算"的难题，\n变成"我一个人也能快速做出一套宣传物料"的新能力。', 'size':17, 'color':C['dark'], 'mt':8},
    {'text':'', 'size':8},
    {'text':'三大支柱', 'size':20, 'bold':True, 'color':C['blue'], 'mt':10},
    {'text':'', 'size':5},
    {'text':'📝 AI文案赋能：用豆包快速产出宣传文案、活动邀约及完整的活动策划方案', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'🎨 AI视觉设计：用即梦快速生成高质量海报、产品宣传图及活动预告图', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'🔄 全流程闭环：整合AI工具链，实现低成本、高效率生成一整套宣传物料', 'size':15, 'color':C['dark'], 'mt':5},
])
callout(s, '🎯 核心目标：从"难题"到"能力"的转变', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 32: TOOL DIVISION ──
s = sld(); ctitle(s, '工具分工：豆包写脑子，即梦画脸')
img(s, 'doubao_jimeng.png', Inches(0.3), Inches(1.3), Inches(12.7), Inches(5.0))
callout(s, '💡 文图双优：豆包负责"说什么"，即梦负责"长什么样"', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 33: BUSINESS GOAL FIRST ──
s = sld(); ctitle(s, '核心原则：先有业务目标，再有宣传内容', '宣传不是瞎发图，而是围绕业务目标实现引流、触达、转化')
questions = [
    ("🎯 这次宣传要推什么？", "聚焦具体产品与服务场景\n助农产品 / 节日营销 / 金融知识普及\n客户答谢 / 网点直播", C['green']),
    ("👥 宣传给谁看？", "精准定位客群，实现有效触达\n村镇居民 / 高净值老客户\n快递流动客群 / 线上直播观众", C['blue']),
    ("🎬 希望客户做什么动作？", "设计清晰转化路径\n到店咨询 / 参与活动 / 添加社群\n预约服务 / 转发宣传", C['orange']),
]
for i,(q,a,clr) in enumerate(questions):
    x = Inches(0.5+i*4.2); y = Inches(1.6)
    rrect(s, x, y, Inches(3.9), Inches(4.3), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(3.9), Inches(1.0), fill=clr)
    tb(s, x+Inches(0.2), y+Inches(0.1), Inches(3.5), Inches(0.8), q, size=16, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(1.3), Inches(3.5), Inches(2.5), a, size=13, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '⚡ 牢记：先回答这三个问题，再动手做物料，方向才不会偏', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 34: DOUBAO COPYWRITING ──
s = sld(); ctitle(s, '豆包实战：快速生成宣传文案的万能公式')
rrect(s, Inches(0.8), Inches(1.4), Inches(11.7), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(1.5), Inches(1.6), Inches(10.3), Inches(4.3), [
    {'text':'万能公式结构', 'size':22, 'bold':True, 'color':C['green']},
    {'text':'明确受众 + 贴合场景 + 突出优势 + 引导行动', 'size':18, 'color':C['blue'], 'mt':8},
    {'text':'', 'size':8},
    {'text':'实操提示词模板：', 'size':18, 'bold':True, 'color':C['orange'], 'mt':10},
    {'text':'', 'size':5},
    {'text':'"你是一名熟悉邮政网点营销宣传的文案助手，擅长撰写贴近居民生活的推广内容。\n现在需要为乡镇邮政网点撰写宣传文案，主题聚焦于"便民服务+助农产品推广"。\n目标客户为乡镇居民，语言要求通俗、接地气、可信赖。\n请按以下四点分别输出：① 宣传标题 ② 海报短文案 ③ 朋友圈宣传文案 ④ 客户转发短文案"', 'size':12, 'color':C['gray'], 'mt':5},
    {'text':'', 'size':8},
    {'text':'核心理念：一份指令，多份产出——不止于长文，更在于高效产出"短平快"文案', 'size':15, 'bold':True, 'color':C['green'], 'mt':8},
])
callout(s, '📝 豆包能力：标题/海报文案/朋友圈推文/客户转发语/直播脚本——一份指令全部搞定', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 35: INVITATION EXAMPLE ──
s = sld(); ctitle(s, '场景演示：客户邀约文案', '简短清晰，直击利益点，降低沟通门槛')
rrect(s, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.5), fill=C['white'], border=C['blue'])
mtb(s, Inches(1.5), Inches(1.8), Inches(10.3), Inches(3.8), [
    {'text':'撰写要点', 'size':20, 'bold':True, 'color':C['blue']},
    {'text':'', 'size':5},
    {'text':'✅ 简短清晰，直击利益点  ✅ 包含明确的行动指令（时间/地点/做什么）', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'✅ 语言亲切自然，避免过于官方  ✅ 核心目标：重点不是"文采"，而是"转化"', 'size':15, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':8},
    {'text':'AI生成示例：', 'size':18, 'bold':True, 'color':C['green'], 'mt':10},
    {'text':'"本周六上午9点，安康邮政XX网点开展助农惠民活动，现场有特色农产品展示、便民服务咨询\n及到店福利，欢迎到店了解参与。"', 'size':14, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':8},
    {'text':'可扩展产出：邀约话术（电话版）+ 微信群通知版 + 朋友圈海报配文版', 'size':14, 'bold':True, 'color':C['orange'], 'mt':8},
])
callout(s, '📱 实战：打开豆包，输入你的网点活动信息，30秒生成邀约文案', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 36: JIMENG POSTERS ──
s = sld(); ctitle(s, '即梦AI：把文案变成宣传图', '助农海报 + 节气海报 + 网点宣传图 + 直播预告图')
categories = [
    ('🌾 助农海报', '接地气，有共鸣\n突出产品卖点与活动信息\n打造"看得懂、愿意信、愿意来"', C['green']),
    ("🌸 节气海报", "高频次、实用性强\n营造节气氛围，融入邮政元素\n持续保持客户触达与连接", C['orange']),
    ("🏪 网点宣传图", "核心原则：信息一眼看明白\n清晰展示网点名称/服务/活动\n明确到店引导与时间地点", C['blue']),
    ("📺 直播预告图", "明确标注直播时间与主题\n突出直播亮点\n清晰指引进入方式", C['purple']),
]
for i,(title,desc,clr) in enumerate(categories):
    x = Inches(0.3+i*3.2); y = Inches(1.5)
    rrect(s, x, y, Inches(2.95), Inches(4.5), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(2.95), Inches(1.0), fill=clr)
    tb(s, x+Inches(0.15), y+Inches(0.15), Inches(2.65), Inches(0.7), title, size=16, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.15), y+Inches(1.3), Inches(2.65), Inches(2.5), desc, size=12, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '🎨 设计核心：重点不是"艺术感"，而是"信息清晰 + 促进行动"', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 37: LOW COST METHODS ──
s = sld(); ctitle(s, '低成本营销物料制作方法', '低成本 ≠ 低质量，而是少花钱、少依赖、高效率')
methods = [
    ("AI直接生成\n基础物料", "利用即梦等AI工具快速生成\n活动海报底图和宣传图\n无需外包设计\n大幅降低制作成本与周期", C['green']),
    ("旧图AI修复\n再利用", "将模糊、破损的旧照片进行\nAI清晰化修复和背景优化\n变废为宝，赋予旧素材\n全新的使用价值", C['blue']),
    ("一套内容\n多渠道复用", "围绕一个核心活动主题\n衍生出海报、朋友圈文案\n邀约话术、直播预告、社群通知\n实现内容价值最大化", C['orange']),
]
for i,(title,desc,clr) in enumerate(methods):
    x = Inches(0.5+i*4.2); y = Inches(1.6)
    rrect(s, x, y, Inches(3.9), Inches(4.3), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(3.9), Inches(1.2), fill=clr)
    tb(s, x+Inches(0.2), y+Inches(0.15), Inches(3.5), Inches(0.9), title, size=18, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(1.5), Inches(3.5), Inches(2.3), desc, size=13, color=C['dark'])
callout(s, '🔑 核心：一次策划，多次复用；一次生成，多端使用', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 38: MODULE 4 SUMMARY ──
s = sld(); ctitle(s, '模块四 小结', 'AI赋能网点宣传')
items = [("豆包写文案", "标题/海报配文/邀约话术\n活动方案/朋友圈推文", C['green']),
         ("即梦做设计", "助农海报/节气海报\n直播预告图/宣传图", C['orange']),
         ("低成本方法论", "AI生成+旧图修复+一材多用\n一个人也能快速做出一套物料", C['blue'])]
for i,(t,d,c) in enumerate(items):
    x = Inches(0.8+i*4.1); y = Inches(2.0)
    rrect(s, x, y, Inches(3.8), Inches(3.2), fill=C['white'], border=c)
    circle(s, x+Inches(1.2), y+Inches(0.2), Inches(1.3), fill=c)
    tb(s, x+Inches(0.2), y+Inches(1.7), Inches(3.4), Inches(0.5), t, size=20, color=c, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(2.3), Inches(3.4), Inches(0.9), d, size=13, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '✅ 从"不可能"到"可能"：让宣传变成一个人也能快速做、低成本做、持续做', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 39: MODULE 5 HEADER ──
s = sld(); mhdr(s, '五', '智能体认知', '理解智能体的价值——从会聊天的AI到能协助推进工作的数字助手')
pn(s); n1=ns()

# ── PAGE 40: WHAT IS AGENT ──
s = sld(); ctitle(s, '一句话理解智能体', '不拿工资、24小时在线、能够调用知识和流程的数字化管理助手')
# Central circle
circle(s, Inches(4.0), Inches(1.6), Inches(5.3), fill=C['green'])
tb(s, Inches(4.0), Inches(2.5), Inches(5.3), Inches(2.0),
    '把某类岗位经验、\n制度资料、业务流程\n和工具能力封装起来\n形成一个可反复调用的\nAI工作单元', size=20, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
img(s, 'agent_abilities.png', Inches(0.3), Inches(3.8), Inches(12.7), Inches(2.8))
callout(s, '💡 核心认知：智能体的好坏，取决于它对业务问题的解决程度，而非技术表现', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 41: THREE MODES COMPARISON ──
s = sld(); ctitle(s, '三种AI工作模式的本质区别')
img(s, 'agent_comparison.png', Inches(0.3), Inches(1.2), Inches(12.7), Inches(4.8))
callout(s, '🎯 价值跃迁：从AI"被动回答问题"→ 智能体"主动协助完成一整项工作"', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 42: CASE STUDY ──
s = sld(); ctitle(s, '案例对比：旺季生产调度的三种做法', '同一个场景，三种模式的价值差异一目了然')
cases = [
    ('问答式AI',
     '用户指令：\n《帮我写一篇双11\n旺季生产动员讲话》',
     '输出结果：\n生成一篇文采斐然的文字\n仅停留在文字产出\n实际调度未推进',
     C['gray'], '✗ 只写不动'),
    ('自动化工作流',
     '自动：\n定时抓取各网点数据\n→ 生成报表 → 发邮件',
     '输出结果：\n实现报表自动生成分发\n但缺乏风险识别和\n深度业务处理',
     C['blue'], '✗ 只传不处'),
    ('AI智能体',
     '全链路：\n识别积压风险→检索\n历史方案→生成应急建议\n→推送负责人→跟踪反馈',
     '最终价值：\n从风险识别到任务闭环\n全流程管理，真正达成\n《交办-督办-汇报》闭环',
     C['green'], '✓ 全流程闭环'),
]
for i,(mode,action,result,clr,tag) in enumerate(cases):
    x = Inches(0.3+i*4.3); y = Inches(1.5)
    rrect(s, x, y, Inches(4.0), Inches(4.8), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(4.0), Inches(0.6), fill=clr)
    tb(s, x+Inches(0.2), y+Inches(0.08), Inches(3.6), Inches(0.5), f'{mode}  {tag}', size=16, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(0.8), Inches(3.6), Inches(1.0), action, size=12, color=C['dark'])
    accent_bar(s, x+Inches(0.2), y+Inches(2.0), Inches(3.6), C['orange'])
    tb(s, x+Inches(0.2), y+Inches(2.2), Inches(3.6), Inches(1.5), result, size=12, color=C['dark'])
    if clr == C['green']:
        rrect(s, x+Inches(0.5), y+Inches(3.9), Inches(3.0), Inches(0.7), fill=C['green'])
        tb(s, x+Inches(0.7), y+Inches(3.95), Inches(2.6), Inches(0.6), '🏆 今天要学的目标', size=14, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
callout(s, '⚡ 价值跨越：从单一环节提效 → 全流程智能闭环管理', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 43: SCENE 1 - TASK SUPERVISION ──
s = sld(); ctitle(s, '离县区最近的场景一：任务督办智能体', '自动提取任务 → 明确责任 → 智能提醒 → 汇总反馈')
rrect(s, Inches(0.5), Inches(1.5), Inches(12.3), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(1.0), Inches(1.7), Inches(11.3), Inches(4.3), [
    {'text':'🎯 解决什么痛点？', 'size':20, 'bold':True, 'color':C['green']},
    {'text':'会议开了，任务布置了，但缺少跟踪；谁负责哪件事不清楚；到期了没人提醒；\n反馈材料要一个个催，汇总起来耗时费力——这是每个县区都面临的真实问题。', 'size':14, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':5},
    {'text':'🤖 智能体能做什么？', 'size':20, 'bold':True, 'color':C['blue'], 'mt':10},
    {'text':'', 'size':5},
    {'text':'从纪要提取任务 → 匹配责任部门 → 设置时间节点 → 到期智能提醒 → 自动汇总反馈 → 生成督办台账', 'size':15, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':5},
    {'text':'📊 落地价值', 'size':20, 'bold':True, 'color':C['orange'], 'mt':10},
    {'text':'会议纪要及时整理率提升50%  |  任务到期提醒及时率提升80%  |  反馈汇总时间减少70%', 'size':14, 'color':C['dark'], 'mt':3},
])
callout(s, '✅ 高频刚需、风险低、成效直观——最适合作为县区智能体落地第一站', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 44: SCENE 2 - MATERIAL UNIFICATION ──
s = sld(); ctitle(s, '离县区最近的场景二：物料统一智能体', '统一对外表达口径，高效生成各类公文与宣传物料')
rrect(s, Inches(0.5), Inches(1.5), Inches(12.3), Inches(4.8), fill=C['white'], border=C['blue'])
mtb(s, Inches(1.0), Inches(1.7), Inches(11.3), Inches(4.3), [
    {'text':'🎯 解决什么痛点？', 'size':20, 'bold':True, 'color':C['blue']},
    {'text':'通知、方案、总结反复撰写，格式口径不一；历史好材料散落各处，找不到也用不上；\n不同人写的材料风格差异大，领导要花大量时间改格式、统口径。', 'size':14, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':5},
    {'text':'🤖 智能体能做什么？', 'size':20, 'bold':True, 'color':C['green'], 'mt':10},
    {'text':'', 'size':5},
    {'text':'调用标准模板 → 复用优秀历史材料 → 自动生成符合规范的初稿 → 格式合规检查 → 人工审核定稿', 'size':15, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':5},
    {'text':'📊 覆盖范围', 'size':20, 'bold':True, 'color':C['orange'], 'mt':10},
    {'text':'通知 | 方案 | 总结 | 汇报 | 讲话稿 | 会议纪要 | 新闻稿 | 宣传文案 | 海报配文', 'size':14, 'color':C['dark'], 'mt':3},
])
callout(s, '✅ 统一格式、复用优质素材、守住合规口径——让每个人写的材料都像"一个单位出的"', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 45: SECURITY ──
s = sld(); ctitle(s, '智能体安全管控：六大护栏', '可控、可审、可追溯——让大家敢用、会用、规范用')
img(s, 'security_guards.png', Inches(0.2), Inches(1.2), Inches(12.9), Inches(4.0))
callout(s, '🛡️ 总原则：人能看什么，智能体才能查什么；人不能做的事，智能体也不能做', C['red'])
footer(s); pn(s); n1=ns()

# ── PAGE 46: MODULE 5 SUMMARY ──
s = sld(); ctitle(s, '模块五 小结', '智能体认知')
items = [("理解智能体", "不是聊天工具，而是\n能协助推进工作的数字助手", C['green']),
         ("三种模式区别", "问答式→工作流→智能体\n能力逐步升级", C['blue']),
         ("两大落地场景", "任务督办 + 物料统一\n县区最贴近的切入点", C['orange']),
         ("安全底线", "六大护栏确保\n可控、可审、可追溯", C['red'])]
for i,(t,d,c) in enumerate(items):
    x = Inches(0.35+i*3.2); y = Inches(2.0)
    rrect(s, x, y, Inches(2.95), Inches(3.2), fill=C['white'], border=c)
    circle(s, x+Inches(0.78), y+Inches(0.2), Inches(1.3), fill=c)
    tb(s, x+Inches(0.15), y+Inches(1.7), Inches(2.65), Inches(0.5), t, size=18, color=c, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.15), y+Inches(2.3), Inches(2.65), Inches(0.9), d, size=12, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '💡 核心认知：智能体就是把知识、流程和工具组合起来，形成能反复调用的AI工作单元', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 47: MORNING REVIEW ──
s = sld(); ctitle(s, '☀️ 上午内容回顾', '理论认知：从AI破冰到智能体认知，五大模块全覆盖')
modules_review = [
    ("一", "AI认知破冰", "能力边界\n工具定位\n合规红线", C['green']),
    ("二", "指挥AI的艺术", "提示词五要素\n清晰vs模糊对比\n互动练习", C['blue']),
    ("三", "公文与汇报", "六步提效法\n经营分析五步法\n标准化话术", C['green']),
    ("四", "网点宣传赋能", "豆包写文案\n即梦做设计\n低成本方法论", C['orange']),
    ("五", "智能体认知", "三种模式对比\n两大落地场景\n安全六大护栏", C['purple']),
]
for i,(num,title,desc,clr) in enumerate(modules_review):
    x = Inches(0.3+i*2.55); y = Inches(1.5)
    rrect(s, x, y, Inches(2.35), Inches(4.5), fill=C['white'], border=clr)
    circle(s, x+Inches(0.47), y+Inches(0.2), Inches(1.4), fill=clr)
    tb(s, x+Inches(0.47), y+Inches(0.4), Inches(1.4), Inches(1.0), num, size=40, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.1), y+Inches(1.8), Inches(2.15), Inches(0.5), title, size=16, color=clr, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.1), y+Inches(2.5), Inches(2.15), Inches(1.5), desc, size=12, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '🍜 午餐休息后，下午开始动手实操，把知识变成能力！', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 48: MODULE 6 HEADER ──
s = sld(); mhdr(s, '六', '工具准备', '注册登录、熟悉界面、准备实操环境')
pn(s); n1=ns()

# ── PAGE 49: REGISTRATION GUIDE ──
s = sld(); ctitle(s, '豆包/即梦 注册指南', '4步完成AI工具的环境准备')
img(s, 'register_guide.png', Inches(0.3), Inches(1.3), Inches(12.7), Inches(4.5))
callout(s, '📱 现在请拿出手机，跟着以下步骤完成注册——需要帮助请举手示意！', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 50: PROMPT TEMPLATE CARD ──
s = sld(); ctitle(s, '提示词模板卡', '预制5个高频场景的提示词模板，即拿即用')
templates = [
    ("📝 公文撰写", '"作为政企公文写作助手，根据\n以下素材生成一份工作简报。\n语言正式规范，结构按"总体\n情况-主要问题-下一步措施"\n输出。"', C['green']),
    ("📊 经营分析", '"作为经营分析助手，对以下脱敏\n数据进行分析。概括总体情况，\n找出主要异常，分析可能原因，\n提出改进建议。"', C['blue']),
    ("📢 宣传文案", '"作为网点宣传文案助手，针对\n助农产品推广撰写宣传标题、\n海报文案、朋友圈推文和客户\n转发短文案。语言接地气。"', C['orange']),
    ("💬 客户邀约", '"为XX活动撰写客户邀约文案，\n包含活动时间、地点、亮点，\n语言亲切自然，包含明确\n行动指引。"', C['purple']),
    ("📋 任务督办", '"从以下会议纪要中提取任务项，\n匹配责任部门与截止时间，\n生成督办清单与提醒通知。"', C['teal']),
]
for i,(title,prompt,clr) in enumerate(templates):
    x = Inches(0.2+i*2.6); y = Inches(1.4)
    rrect(s, x, y, Inches(2.4), Inches(4.8), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(2.4), Inches(0.7), fill=clr)
    tb(s, x+Inches(0.1), y+Inches(0.1), Inches(2.2), Inches(0.5), title, size=14, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.1), y+Inches(0.9), Inches(2.2), Inches(3.8), prompt, size=11, color=C['dark'])
callout(s, '💡 课上直接复制使用，课后打印出来贴在工位上', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 51: READINESS CHECKLIST ──
s = sld(); ctitle(s, '实操前准备检查清单', '确保每位学员都能顺利参与动手实操')
rrect(s, Inches(1.5), Inches(1.5), Inches(10.3), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(2.0), Inches(1.8), Inches(9.3), Inches(4.2), [
    {'text':'✅ 准备检查项', 'size':22, 'bold':True, 'color':C['green']},
    {'text':'', 'size':8},
    {'text':'□ ① 手机已安装"豆包"APP，并完成注册登录', 'size':18, 'color':C['dark'], 'mt':8},
    {'text':'□ ② 手机已安装"即梦"APP，并完成注册登录', 'size':18, 'color':C['dark'], 'mt':10},
    {'text':'□ ③ 网络连接正常（WiFi或4G/5G）', 'size':18, 'color':C['dark'], 'mt':10},
    {'text':'□ ④ 已领取"提示词模板卡"（纸质版或保存图片）', 'size':18, 'color':C['dark'], 'mt':10},
    {'text':'□ ⑤ 已加入课程微信交流群（课后答疑与素材分享）', 'size':18, 'color':C['dark'], 'mt':10},
    {'text':'', 'size':8},
    {'text':'如有任何问题，请举手示意，助教会逐一协助解决！', 'size':16, 'bold':True, 'color':C['orange'], 'mt':10},
])
footer(s); pn(s); n1=ns()

# ── PAGE 52: MODULE 7 HEADER ──
s = sld(); mhdr(s, '七', '实操任务一：公文与汇报实战', '分组完成一份工作简报初稿，体验AI辅助办公全流程')
pn(s); n1=ns()

# ── PAGE 53: TASK INSTRUCTION ──
s = sld(); ctitle(s, '实操任务说明', '目标明确，步骤清晰，产出可衡量')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.3), [
    {'text':'📋 任务：帮助安康邮政XX县区分公司完成一份季度工作简报初稿', 'size':18, 'bold':True, 'color':C['green']},
    {'text':'', 'size':5},
    {'text':'📦 提供的素材（见下页）：', 'size':16, 'bold':True, 'color':C['blue'], 'mt':8},
    {'text':'• 脱敏后的网点反馈文字  • 经营数据截图（模糊处理）  • 会议纪要片段  • 客户投诉摘要', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':5},
    {'text':'⚙️ 操作步骤：', 'size':16, 'bold':True, 'color':C['orange'], 'mt':8},
    {'text':'① 豆包整理素材（5分钟）→ ② 生成简报初稿（8分钟）→ ③ 优化定稿（5分钟）→ ④ 小组互评（5分钟）', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':5},
    {'text':'📊 产出标准：', 'size':16, 'bold':True, 'color':C['purple'], 'mt':8},
    {'text':'一份结构化简报，包含：总体情况概览 + 主要工作亮点 + 存在问题梳理 + 改进建议与下一步计划', 'size':14, 'color':C['dark'], 'mt':3},
])
callout(s, '⏱ 总时长：25分钟 | 分组方式：按县区分组，每组4-6人', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 54: MATERIALS PAGE ──
s = sld(); ctitle(s, '实操素材展示', '以下是模拟的各网点原始素材（已脱敏）')
rrect(s, Inches(0.3), Inches(1.3), Inches(12.7), Inches(5.0), fill=C['white'], border=C['blue'])
mtb(s, Inches(0.7), Inches(1.5), Inches(11.9), Inches(4.5), [
    {'text':'🔴 素材一：网点一线反馈', 'size':16, 'bold':True, 'color':C['red']},
    {'text':'"最近来办业务的人说排队时间太长，有些新员工业务不熟，一个号要等半小时。上周还有客户因为快递没及时送达而投诉。不过助农那块做得还行，尤其是富硒茶的宣传效果不错。"', 'size':12, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':3},
    {'text':'🔵 素材二：经营数据摘要（已脱敏）', 'size':16, 'bold':True, 'color':C['blue'], 'mt':8},
    {'text':'一季度：储蓄余额较年初增长8.2%，新增储蓄客户420户；快递业务量同比增长12%，但客户投诉率上升2.3个百分点；\n助农产品销售环比增长15%，其中茶叶、木耳销量突出；网点客户平均等待时间从12分钟上升至18分钟。', 'size':12, 'color':C['gray'], 'mt':3},
    {'text':'', 'size':3},
    {'text':'🟠 素材三：会议纪要摘要', 'size':16, 'bold':True, 'color':C['orange'], 'mt':8},
    {'text':'"二季度重点：① 加强新员工业务培训，缩短客户等待时间；② 持续推进助农产品推广，打造特色服务品牌；\n③ 优化网点服务流程，降低客户投诉率；④ 配合市公司开展夏季安全生产检查。"', 'size':12, 'color':C['gray'], 'mt':3},
])
callout(s, '📌 请将以上素材输入豆包，开始整理——记得检查信息已脱敏！', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 55: STEP BY STEP 1 ──
s = sld(); ctitle(s, '操作指引（一）：用豆包整理素材', '第一步：让AI帮你把零散素材变成结构化信息')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.3), [
    {'text':'📝 复制以下提示词到豆包（可微调）：', 'size':18, 'bold':True, 'color':C['green']},
    {'text':'', 'size':5},
    {'text':'"请将以下多模态素材整理为管理汇报素材。要求：\n1. 按"经营发展、网点服务、客户投诉、助农成效、存在问题、下一步建议"分类；\n2. 只提取材料中已有信息，不编造内容；\n3. 不确定内容标注"需核实"；\n4. 保留关键数据和问题现象；\n5. 输出为可用于后续写汇报的素材清单。"', 'size':13, 'color':C['gray'], 'mt':5},
    {'text':'', 'size':8},
    {'text':'💡 观察要点（讲师现场指导）：', 'size':16, 'bold':True, 'color':C['blue'], 'mt':8},
    {'text':'① 豆包如何自动分类？  →  ② 是否遗漏关键信息？  →  ③ 标注"需核实"的部分是否合理？', 'size':14, 'color':C['dark'], 'mt':5},
])
callout(s, '⏱ 用时约5分钟 | 完成后截图保存，用于下轮操作', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 56: STEP BY STEP 2 ──
s = sld(); ctitle(s, '操作指引（二）：生成简报初稿', '第二步：基于整理好的素材，让AI生成完整的工作简报')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['blue'])
mtb(s, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.3), [
    {'text':'📝 在豆包中继续对话（把上一步的素材清单作为输入）：', 'size':18, 'bold':True, 'color':C['blue']},
    {'text':'', 'size':5},
    {'text':'"请你作为政企单位工作简报撰写助手，根据以上结构化素材清单，生成一份规范的\n季度工作简报初稿。要求：1. 语言正式、简洁、稳妥；2. 结构按"总体情况概览\n→ 主要工作亮点 → 存在问题梳理 → 改进建议与下一步计划"输出；3. 使用邮政\n系统专业表达但避免过于晦涩；4. 数据引用保持原样不夸大；5. 建议要具体\n可执行。"', 'size':12, 'color':C['gray'], 'mt':5},
    {'text':'', 'size':8},
    {'text':'💡 检查要点：', 'size':16, 'bold':True, 'color':C['orange'], 'mt':8},
    {'text':'① 结构是否完整？ ② 数据引用是否准确？ ③ 语言是否正式规范？ ④ 问题分析是否客观？ ⑤ 建议是否可落地？', 'size':14, 'color':C['dark'], 'mt':5},
])
callout(s, '⏱ 用时约8分钟 | 生成后仔细阅读全文，标记需要修改的地方', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 57: STEP BY STEP 3 ──
s = sld(); ctitle(s, '操作指引（三）：优化定稿 + 小组互评', '第三步：人工优化 + 组内互评，打磨最终产出')
two_col(s,
    '🔧 优化定稿（5分钟）',
    [{'text':'① 通读全文，核验关键事实','size':14,'color':C['dark'],'mt':3},
     {'text':'② 调整不符合实际的表述','size':14,'color':C['dark'],'mt':8},
     {'text':'③ 补充AI遗漏的业务细节','size':14,'color':C['dark'],'mt':8},
     {'text':'④ 确定最终版本，准备展示','size':14,'color':C['dark'],'mt':8},
     {'text':'','size':5},
     {'text':'记住：AI只做初稿，\n最终质量由人把关！','size':14,'bold':True,'color':C['orange'],'mt':10}],
    C['green'],
    '👥 小组互评（5分钟）',
    [{'text':'每组代表展示简报（2分钟）','size':14,'color':C['dark'],'mt':3},
     {'text':'','size':3},
     {'text':'互评维度：','size':14,'bold':True,'mt':5},
     {'text':'⭐ 结构是否清晰完整','size':13,'color':C['gray'],'mt':3},
     {'text':'⭐ 数据引用是否准确','size':13,'color':C['gray'],'mt':3},
     {'text':'⭐ 语言是否正式规范','size':13,'color':C['gray'],'mt':3},
     {'text':'⭐ 建议是否具体可执行','size':13,'color':C['gray'],'mt':3},
     {'text':'⭐ 哪些地方还可以更好','size':13,'color':C['gray'],'mt':3}],
    C['blue'])
callout(s, '🎯 讲师点评：选出最佳简报，分析各组亮点与改进空间', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 58: OUTPUT STANDARD ──
s = sld(); ctitle(s, '实操任务一：产出标准与评分', '确保学有成果、评有标准')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.3), [
    {'text':'✅ 产出物清单（每组需提交）：', 'size':20, 'bold':True, 'color':C['green']},
    {'text':'', 'size':5},
    {'text':'📄 1份 结构化工作简报初稿（含四大模块）', 'size':16, 'color':C['dark'], 'mt':8},
    {'text':'📸 2张 豆包操作过程截图（素材整理 + 简报生成）', 'size':16, 'color':C['dark'], 'mt':5},
    {'text':'📝 1份 小组互评记录（对其他组简报的点评要点）', 'size':16, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':8},
    {'text':'评分维度（满分10分）：', 'size':18, 'bold':True, 'color':C['blue'], 'mt':10},
    {'text':'结构完整性（3分）+ 数据准确性（2分）+ 语言规范性（2分）+ 建议可执行性（2分）+ 整体可用性（1分）', 'size':15, 'color':C['dark'], 'mt':5},
])
callout(s, '🏆 得分最高的小组将获得"AI应用先锋团队"称号！', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 59: MODULE 8 HEADER ──
s = sld(); mhdr(s, '八', '实操任务二：宣传物料包制作', '用豆包+即梦，产出一整套网点宣传物料')
pn(s); n1=ns()

# ── PAGE 60: TASK INSTRUCTION ──
s = sld(); ctitle(s, '实操任务说明：宣传物料包制作', '一组产出3件宣传物料，体验完整的AI宣传制作流程')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.3), [
    {'text':'🎨 任务：为所在县区网点制作一套宣传物料包', 'size':18, 'bold':True, 'color':C['green']},
    {'text':'', 'size':5},
    {'text':'所需产出（3件）：', 'size':16, 'bold':True, 'color':C['orange'], 'mt':6},
    {'text':'① 一张助农/业务宣传海报（用即梦生成）  ② 一段客户邀约文案（用豆包生成）  ③ 一条朋友圈宣传文案（用豆包生成）', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':5},
    {'text':'工具：豆包（写文案）+ 即梦（做海报）', 'size':16, 'bold':True, 'color':C['blue'], 'mt':6},
    {'text':'', 'size':5},
    {'text':'流程：明确业务目标（3分钟）→ 豆包写文案（8分钟）→ 即梦做海报（8分钟）→ 组内互评（5分钟）', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':5},
    {'text':'选题参考（任选其一）：', 'size':16, 'bold':True, 'color':C['purple'], 'mt':6},
    {'text':'A. 助农产品推广（富硒茶/木耳/腊肉等）  B. 端午节社区活动  C. 邮政储蓄业务推广  D. 快递寄递优惠活动', 'size':14, 'color':C['dark'], 'mt':3},
])
callout(s, '⏱ 总时长：25分钟 | 记住：先回答三个问题——推什么？给谁看？要什么动作？', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 61: BUSINESS GOAL SETTING ──
s = sld(); ctitle(s, '第一步：明确业务目标（3分钟）', '宣传不是瞎发图，先想清楚这三个问题')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(1.5), Inches(1.6), Inches(10.3), Inches(4.3), [
    {'text':'请每组在开始前明确写下：', 'size':20, 'bold':True, 'color':C['green']},
    {'text':'', 'size':8},
    {'text':'🎯 这次宣传要推什么？', 'size':20, 'bold':True, 'color':C['green'], 'mt':10},
    {'text':'（具体产品/服务/活动名称）', 'size':14, 'color':C['gray'], 'mt':3},
    {'text':'', 'size':8},
    {'text':'👥 宣传给谁看？', 'size':20, 'bold':True, 'color':C['blue'], 'mt':10},
    {'text':'（目标客群画像：年龄段、居住地、消费习惯）', 'size':14, 'color':C['gray'], 'mt':3},
    {'text':'', 'size':8},
    {'text':'🎬 希望客户做什么动作？', 'size':20, 'bold':True, 'color':C['orange'], 'mt':10},
    {'text':'（到店咨询？添加社群？预约服务？转发宣传？购买产品？）', 'size':14, 'color':C['gray'], 'mt':3},
])
callout(s, '✏️ 请将答案写在纸上或手机备忘录——这将是后续写提示词的依据', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 62: DOUBAO PRACTICE ──
s = sld(); ctitle(s, '第二步：用豆包写文案（8分钟）', '使用万能公式，生成宣传标题+邀约文案+朋友圈文案')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['green'])
mtb(s, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.3), [
    {'text':'📝 提示词模板（替换【】中内容）：', 'size':18, 'bold':True, 'color':C['green']},
    {'text':'', 'size':5},
    {'text':'"你是一名熟悉邮政网点营销宣传的文案助手，擅长撰写贴近居民生活的推广内容。\n现在需要为【你的网点名称】撰写宣传文案，主题聚焦于"【你的活动/产品主题】"。\n目标客户为【你的目标客群】，语言要求【接地气/亲切自然/专业可信】。\n请按以下四点分别输出：① 宣传标题 ② 海报短文案 ③ 朋友圈宣传文案 ④ 客户转发短文案。"', 'size':12, 'color':C['gray'], 'mt':5},
    {'text':'', 'size':8},
    {'text':'💡 加分技巧：', 'size':16, 'bold':True, 'color':C['blue'], 'mt':8},
    {'text':'• 增加具体利益点（优惠/福利/特色）  • 加入时间地点等行动指引  • 适当加入安康地方特色元素', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'• 不满意可以追加指令修改，如"第二条再接地气一点，增加方言韵味"', 'size':14, 'color':C['dark'], 'mt':3},
])
callout(s, '⏱ 8分钟 | 生成后复制文案，准备下一步做海报', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 63: JIMENG PRACTICE ──
s = sld(); ctitle(s, '第三步：用即梦做海报（8分钟）', '将文案转化为视觉宣传图，让AI帮你设计')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['orange'])
mtb(s, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.3), [
    {'text':'🎨 即梦操作步骤：', 'size':18, 'bold':True, 'color':C['orange']},
    {'text':'', 'size':5},
    {'text':'① 打开即梦APP → 点击"AI生图" → 选择"文生图"', 'size':14, 'color':C['dark'], 'mt':5},
    {'text':'② 输入画面描述（将豆包生成的海报文案+视觉效果描述组合）：', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'   示例："安康乡村丰收场景，新鲜富硒茶叶特写，清新自然色调，海报设计风格，\n   留白区域适合添加文字，画面温暖有生活气息，16:9比例"', 'size':12, 'color':C['gray'], 'mt':3},
    {'text':'③ 选择风格/比例（建议16:9横版，适合朋友圈传播）', 'size':14, 'color':C['dark'], 'mt':5},
    {'text':'④ 生成后可在图片上叠加热门文案标题（使用手机自带编辑功能或美图秀秀等工具）', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'', 'size':8},
    {'text':'💡 海报设计核心：不是追求艺术感，而是"信息一眼看明白，有行动欲望"', 'size':14, 'bold':True, 'color':C['blue'], 'mt':8},
])
callout(s, '⏱ 8分钟 | 生成2-3个版本，选出最佳的一张作为最终海报', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 64: PEER REVIEW ──
s = sld(); ctitle(s, '第四步：组内互评与优化（5分钟）', '互相欣赏，互相学习，共同提升')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['blue'])
mtb(s, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.3), [
    {'text':'👥 互评流程：', 'size':20, 'bold':True, 'color':C['blue']},
    {'text':'', 'size':5},
    {'text':'① 每组将3件产出展示出来（海报图片+文案截图）', 'size':15, 'color':C['dark'], 'mt':8},
    {'text':'② 其他组用2分钟打分并写一句话点评', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'③ 讲师巡回指导，重点关注：', 'size':15, 'color':C['dark'], 'mt':5},
    {'text':'', 'size':5},
    {'text':'互评维度：', 'size':18, 'bold':True, 'color':C['orange'], 'mt':8},
    {'text':'', 'size':5},
    {'text':'⭐ 文案吸引力（是否让人想看？）  ⭐ 视觉质量（海报是否专业美观？）', 'size':14, 'color':C['gray'], 'mt':3},
    {'text':'⭐ 信息清晰度（一眼看明白吗？）  ⭐ 行动引导性（看完知道做什么吗？）', 'size':14, 'color':C['gray'], 'mt':3},
    {'text':'⭐ 整体协调性（文案+海报风格统一吗？）  ⭐ 合规性（是否夸大宣传/泄露隐私？）', 'size':14, 'color':C['gray'], 'mt':3},
])
callout(s, '💡 互相学习：看看其他组的创意，思考"这个思路我回去也可以用"', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 65: OUTPUT STANDARD ──
s = sld(); ctitle(s, '实操任务二：产出标准', '确保每组的宣传物料包完整可用')
rrect(s, Inches(0.5), Inches(1.4), Inches(12.3), Inches(4.8), fill=C['white'], border=C['green'])
# Three output cards
outputs = [
    ("🖼️ 宣传海报", "即梦生成\n画面清晰、主题突出\n适合朋友圈传播", C['orange']),
    ("💬 邀约文案", "豆包生成\n亲切自然、包含行动指引\n适合微信群/电话邀约", C['green']),
    ("📱 朋友圈文案", "豆包生成\n简短有力、吸引点击\n适合客户转发", C['blue']),
]
for i,(title,desc,clr) in enumerate(outputs):
    x = Inches(0.7+i*4.2); y = Inches(1.6)
    rrect(s, x, y, Inches(3.7), Inches(3.8), fill=C['white'], border=clr)
    rrect(s, x, y, Inches(3.7), Inches(0.8), fill=clr)
    tb(s, x+Inches(0.2), y+Inches(0.15), Inches(3.3), Inches(0.55), title, size=22, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.3), y+Inches(1.2), Inches(3.1), Inches(2.0), desc, size=14, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '🏆 每组最佳作品将在大屏幕上展示，讲师逐一点评', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 66: GROUP SHOWCASE ──
s = sld(); ctitle(s, '各组展示区', '分享成果，互相学习')
rrect(s, Inches(0.5), Inches(1.3), Inches(12.3), Inches(4.9), fill=C['white'], border=C['green'])
# Placeholder boxes for groups
groups = ['第一组', '第二组', '第三组', '第四组', '第五组', '第六组']
for i,g in enumerate(groups):
    row = i // 3
    col = i % 3
    x = Inches(0.8+col*4.1)
    y = Inches(1.5+row*2.3)
    rrect(s, x, y, Inches(3.8), Inches(2.0), fill=C['bg'], border=C['green'])
    tb(s, x+Inches(0.2), y+Inches(0.6), Inches(3.4), Inches(0.5), f'{g} 展示区', size=20, color=C['green'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(1.1), Inches(3.4), Inches(0.4), '海报 + 邀约文案 + 朋友圈文案', size=12, color=C['gray'], align=PP_ALIGN.CENTER)
callout(s, '📸 请各组将最终作品截图发到课程微信群，讲师实时投屏点评', C['blue'])
footer(s); pn(s); n1=ns()

# ── PAGE 67: MODULE 9 HEADER ──
s = sld(); mhdr(s, '九', '总结与行动', '课程回顾 + 课后30天行动卡 + 持续支持')
pn(s); n1=ns()

# ── PAGE 68: COURSE SUMMARY ──
s = sld(); ctitle(s, '课程核心要点回顾', '一张图记住一天的精华')
img(s, 'summary.png', Inches(0.3), Inches(1.3), Inches(12.7), Inches(3.5))
# Bottom key takeaways
key_points = [
    ("🚀", "效率提升", "六步提效法\n让办公效率提升10倍", C['green']),
    ("🎯", "精准表达", "五要素提示词法\n让AI听懂你的需求", C['blue']),
    ("🎨", "视觉赋能", "豆包+即梦组合\n一个人搞定宣传物料", C['orange']),
    ("🤖", "智能进化", "理解智能体价值\n为数字化管理铺路", C['purple']),
]
for i,(ico,title,desc,clr) in enumerate(key_points):
    x = Inches(0.35+i*3.2)
    y = Inches(5.0)
    rrect(s, x, y, Inches(2.95), Inches(1.3), fill=clr)
    tb(s, x+Inches(0.1), y+Inches(0.1), Inches(2.75), Inches(0.5), f'{ico} {title}', size=16, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.1), y+Inches(0.6), Inches(2.75), Inches(0.6), desc, size=12, color=C['white'], align=PP_ALIGN.CENTER)
footer(s); pn(s); n1=ns()

# ── PAGE 69: 30-DAY ACTION CARD ──
s = sld(); ctitle(s, '课后30天行动卡', '培训不是终点，行动才是——写下你回去要落地的第一个AI场景')
img(s, 'action_card.png', Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.2))
callout(s, '📌 填写后拍照发到课程群，30天后我们一起复盘！', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 70: CONTINUOUS SUPPORT ──
s = sld(); ctitle(s, '持续支持：你不是一个人在战斗')
support_items = [
    ("📱", "课程微信群", "课后答疑\n经验分享\n素材共享", C['green']),
    ("📦", "电子资料包", "课件PDF\n提示词模板卡\n操作演示录屏", C['blue']),
    ("🔄", "30天打卡", "每周分享一次\nAI使用心得\n互相监督进步", C['orange']),
    ("📞", "讲师答疑", "课后两周内\n群内答疑\n典型问题集中回复", C['purple']),
]
for i,(ico,title,desc,clr) in enumerate(support_items):
    x = Inches(0.5+i*3.2); y = Inches(1.6)
    rrect(s, x, y, Inches(2.9), Inches(4.0), fill=C['white'], border=clr)
    circle(s, x+Inches(0.7), y+Inches(0.3), Inches(1.5), fill=clr)
    tb(s, x+Inches(0.7), y+Inches(0.45), Inches(1.5), Inches(1.2), ico, size=48, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(2.1), Inches(2.5), Inches(0.5), title, size=20, color=clr, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x+Inches(0.2), y+Inches(2.7), Inches(2.5), Inches(1.5), desc, size=13, color=C['dark'], align=PP_ALIGN.CENTER)
callout(s, '💬 扫码入群 | 群名：安康邮政AI赋能交流群', C['green'])
footer(s); pn(s); n1=ns()

# ── PAGE 71: Q&A ──
s = sld(); ctitle(s, '现场答疑与交流', '任何疑问，欢迎随时提出')
rrect(s, Inches(2), Inches(1.8), Inches(9.3), Inches(4.0), fill=C['white'], border=C['green'])
mtb(s, Inches(2.5), Inches(2.2), Inches(8.3), Inches(3.2), [
    {'text':'💬 常见问题', 'size':24, 'bold':True, 'color':C['green']},
    {'text':'', 'size':8},
    {'text':'Q: AI工具需要付费吗？', 'size':16, 'bold':True, 'color':C['blue'], 'mt':8},
    {'text':'A: 豆包和即梦的基础功能均免费，足够满足日常使用。', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'Q: AI生成的内容可以直接用吗？', 'size':16, 'bold':True, 'color':C['blue'], 'mt':10},
    {'text':'A: 建议AI生成初稿后人工复核优化，特别是涉及数据和合规的内容。', 'size':14, 'color':C['dark'], 'mt':3},
    {'text':'Q: 回去后忘了怎么用怎么办？', 'size':16, 'bold':True, 'color':C['blue'], 'mt':10},
    {'text':'A: 电子资料包里有操作指南和提示词模板，群里也可以随时问。', 'size':14, 'color':C['dark'], 'mt':3},
])
callout(s, '🙋 还有问题？请举手或在群里留言！', C['orange'])
footer(s); pn(s); n1=ns()

# ── PAGE 72: CLOSING ──
s = sld(); bg(s, C['dark_bg'])
for i in range(3): circle(s, Inches(-1+i*5), Inches(8-i*3), Inches(3+i), fill=C['green_d'])
rect(s, Inches(0), Inches(0), W, Inches(0.06), fill=C['gold'])
tb(s, Inches(1.5), Inches(2.0), Inches(10.5), Inches(1.2), '感谢聆听', size=64, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
tb(s, Inches(2), Inches(3.5), Inches(9.5), Inches(0.8), '让AI成为每一位邮政人的超级助手', size=28, color=RGBColor(0xAA,0xDD,0xAA), align=PP_ALIGN.CENTER)
rect(s, Inches(5.5), Inches(4.5), Inches(2.3), Inches(0.03), fill=C['gold'])
tb(s, Inches(2), Inches(5.0), Inches(9.5), Inches(0.6), '交流研讨 · 共同进步', size=20, color=RGBColor(0xBB,0xBB,0xBB), align=PP_ALIGN.CENTER)
tb(s, Inches(2), Inches(5.8), Inches(9.5), Inches(0.5), '安康邮政AI赋能实战培训 · Day1', size=16, color=RGBColor(0x99,0x99,0x99), align=PP_ALIGN.CENTER)
rect(s, Inches(0), Inches(7.2), W, Inches(0.3), fill=C['gold'])
tb(s, Inches(0.5), Inches(7.2), Inches(5), Inches(0.3), '安康邮政 · AI赋能实战培训', size=10, color=C['green_d'], bold=True)
pn(s); n1=ns()


# ═══════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════
output_path = OUTPUT_PATH
prs.save(output_path)
print(f"✅ PPT generated successfully!")
print(f"   File: {output_path}")
print(f"   Total slides: {slide_num[0]}")
print(f"   Modules: 9")
