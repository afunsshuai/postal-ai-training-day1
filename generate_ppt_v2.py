#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安康邮政AI培训 Day1 v2 生成器
"""

import os
import sys
from pathlib import Path
from pptx.util import Inches, Pt, Emu, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

DAY1_DIR = Path('/Users/shuaishi/Desktop/进行中项目/邮政AI培训课程/Day1')
OUT_DIR = Path('/Users/shuaishi/.workbuddy/postal_day1_output')
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ── 复用原脚本的全部 slide（不执行其末尾的 save）──
# 读源码 → 截掉 "SAVE" 分隔符后的所有代码 → exec
src_path = DAY1_DIR / 'generate_ppt.py'
src = src_path.read_text(encoding='utf-8')
cut = src.find('# ═══════════════════════════════════════════\n# SAVE')
if cut > 0:
    src = src[:cut]
# 准备一个 v2 专用 globals（注入 Inches/PP_ALIGN 等）
from pptx.util import Inches as _Inches, Pt as _Pt, Emu as _Emu, Cm as _Cm
from pptx.dml.color import RGBColor as _RGBColor
from pptx.enum.text import PP_ALIGN as _PPA, MSO_ANCHOR as _MSA
from pptx.enum.shapes import MSO_SHAPE as _MSO_SHAPE
v2_globals = {
    '__name__': '__v2_main__',
    'Inches': _Inches, 'Pt': _Pt, 'Emu': _Emu, 'Cm': _Cm,
    'RGBColor': _RGBColor,
    'PP_ALIGN': _PPA, 'MSO_ANCHOR': _MSA, 'MSO_SHAPE': _MSO_SHAPE,
    'OUTPUT_PATH': str(OUT_DIR / '安康邮政AI培训_Day1_v2.pptx'),
}
exec(compile(src, str(src_path), 'exec'), v2_globals)

# 把原脚本的 prs / 工具函数 / 计数器注入到本模块
prs = v2_globals['prs']
ASSETS_DIR = v2_globals['ASSETS_DIR']
ns = v2_globals['ns']
sld = v2_globals['sld']
bg = v2_globals['bg']
rect = v2_globals['rect']
rrect = v2_globals['rrect']
circle = v2_globals['circle']
chevron = v2_globals['chevron']
arrow_r = v2_globals['arrow_r']
tb = v2_globals['tb']
mtb = v2_globals['mtb']
img = v2_globals['img']
pn = v2_globals['pn']
footer = v2_globals['footer']
mhdr = v2_globals['mhdr']
ctitle = v2_globals['ctitle']
card = v2_globals['card']
callout = v2_globals['callout']
accent_bar = v2_globals['accent_bar']
step_flow = v2_globals['step_flow']
two_col = v2_globals['two_col']
C = v2_globals['C']
W = v2_globals['W']
H = v2_globals['H']

# ═══════════════════════════════════════════
# v2 专属新页函数（13 张）
# ═══════════════════════════════════════════

def slide_break_am():
    """上午茶歇过渡页"""
    s = sld(); bg(s, C['green_l'])
    rect(s, Inches(0), Inches(0), W, Inches(0.06), fill=C['green'])
    rect(s, Inches(0), Inches(7.44), W, Inches(0.06), fill=C['green'])
    # 大图标
    circle(s, Inches(5.66), Inches(1.8), Inches(2), fill=C['green'])
    tb(s, Inches(5.66), Inches(2.0), Inches(2), Inches(1.6), '☕', size=80, color=C['white'], align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(4.2), Inches(11.3), Inches(0.8), '茶歇时间', size=48, color=C['green_d'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(5.1), Inches(11.3), Inches(0.6), '09:55 - 10:10  |  15 分钟', size=24, color=C['green'], align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(5.9), Inches(11.3), Inches(0.5), '请大家回座位时打开手机，准备好豆包APP', size=18, color=C['gray'], align=PP_ALIGN.CENTER)
    pn(s); ns()

def slide_lunch():
    """午餐过渡页"""
    s = sld(); bg(s, C['orange_l'])
    rect(s, Inches(0), Inches(0), W, Inches(0.06), fill=C['orange'])
    rect(s, Inches(0), Inches(7.44), W, Inches(0.06), fill=C['orange'])
    circle(s, Inches(5.66), Inches(1.8), Inches(2), fill=C['orange'])
    tb(s, Inches(5.66), Inches(2.0), Inches(2), Inches(1.6), '🍱', size=80, color=C['white'], align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(4.2), Inches(11.3), Inches(0.8), '午  餐', size=48, color=C['orange'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(5.1), Inches(11.3), Inches(0.6), '11:30 - 13:00  |  90 分钟', size=24, color=C['orange'], align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(5.9), Inches(11.3), Inches(0.5), '13:00 准时回到教室，下午实操见！', size=18, color=C['gray'], align=PP_ALIGN.CENTER)
    pn(s); ns()

def slide_break_pm():
    """下午茶歇过渡页"""
    s = sld(); bg(s, C['blue_l'])
    rect(s, Inches(0), Inches(0), W, Inches(0.06), fill=C['blue'])
    rect(s, Inches(0), Inches(7.44), W, Inches(0.06), fill=C['blue'])
    circle(s, Inches(5.66), Inches(1.8), Inches(2), fill=C['blue'])
    tb(s, Inches(5.66), Inches(2.0), Inches(2), Inches(1.6), '🥤', size=80, color=C['white'], align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(4.2), Inches(11.3), Inches(0.8), '短茶歇', size=48, color=C['blue'], bold=True, align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(5.1), Inches(11.3), Inches(0.6), '14:20 - 14:30  |  10 分钟', size=24, color=C['blue'], align=PP_ALIGN.CENTER)
    tb(s, Inches(1), Inches(5.9), Inches(11.3), Inches(0.5), '回来后进入"智能体设计卡"环节', size=18, color=C['gray'], align=PP_ALIGN.CENTER)
    pn(s); ns()

def slide_deepseek_compare():
    """S18b DeepSeek vs 豆包 对比演示"""
    s = sld(); ctitle(s, '现场演示：豆包 vs DeepSeek 对比', '同一任务，看两位"AI 同事"各自的强项')
    # 任务说明
    rrect(s, Inches(0.5), Inches(1.5), Inches(12.3), Inches(0.8), fill=C['blue_l'], border=C['blue'])
    tb(s, Inches(0.8), Inches(1.6), Inches(12), Inches(0.6),
       '🎯 演示任务：让两个 AI 同时写一份"安康邮政端午节活动通知"，对比产出差异',
       size=15, color=C['blue'], bold=True)
    # 对比表
    headers = ['维度', '豆包', 'DeepSeek']
    rows = [
        ['生成速度', '⭐⭐⭐⭐⭐ 3-5 秒', '⭐⭐⭐ 8-12 秒'],
        ['文风亲切度', '⭐⭐⭐⭐⭐ 接地气', '⭐⭐⭐ 偏正式'],
        ['结构严谨度', '⭐⭐⭐ 一般', '⭐⭐⭐⭐⭐ 逻辑清晰'],
        ['长文本处理', '⭐⭐⭐ 中等', '⭐⭐⭐⭐⭐ 擅长长文'],
        ['事实严谨度', '⭐⭐⭐ 需人工核', '⭐⭐⭐⭐⭐ 幻觉更少'],
        ['最适场景', '朋友圈/海报/话术', '公文/汇报/制度'],
    ]
    col_x = [0.5, 2.6, 6.7]
    col_w = [2.0, 4.0, 6.1]
    for j,(h,x,w) in enumerate(zip(headers, col_x, col_w)):
        rrect(s, Inches(x), Inches(2.5), Inches(w), Inches(0.55), fill=C['blue'] if j==0 else (C['green'] if j==1 else C['purple']))
        tb(s, Inches(x+0.1), Inches(2.55), Inches(w-0.2), Inches(0.5), h, size=15, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    for i,row in enumerate(rows):
        y = Inches(3.05 + i*0.5)
        for j,(cell,x,w) in enumerate(zip(row, col_x, col_w)):
            clr = C['white'] if i % 2 == 0 else C['bg']
            rrect(s, Inches(x), y, Inches(w), Inches(0.5), fill=clr, border=C['gray'])
            tb(s, Inches(x+0.1), y+Inches(0.05), Inches(w-0.2), Inches(0.4), cell, size=12, color=C['dark'], align=PP_ALIGN.LEFT if j>0 else PP_ALIGN.CENTER, bold=(j==0))
    callout(s, '💡 结论：日常用豆包出草稿，专业公文让 DeepSeek 二次打磨——两个 AI 配对，效果翻倍', C['green'])
    footer(s); pn(s); ns()

def slide_deepseek_gongwen():
    """S21b DeepSeek 在公文润色中的角色"""
    s = sld(); ctitle(s, 'DeepSeek 在公文润色中的角色', '你写初稿，AI 帮你"精装修"——专业文档的最佳拍档')
    # 三步流程
    steps = [
        ('① 豆包出草稿', '用豆包快速生成\n公文初稿/汇报框架', C['green'], '5 分钟'),
        ('② DeepSeek 精加工', '复制草稿 → DeepSeek 润色\n强化逻辑、修正表达', C['blue'], '3 分钟'),
        ('③ 人工把关定稿', '核事实/核数据/核口径\n最终签字发出', C['orange'], '5 分钟'),
    ]
    for i,(t,desc,clr,tm) in enumerate(steps):
        x = Inches(0.5 + i*4.3)
        rrect(s, x, Inches(1.6), Inches(4.0), Inches(2.8), fill=C['white'], border=clr)
        rrect(s, x, Inches(1.6), Inches(4.0), Inches(0.6), fill=clr)
        tb(s, x+Inches(0.2), Inches(1.7), Inches(3.6), Inches(0.4), t, size=18, color=C['white'], bold=True)
        tb(s, x+Inches(0.2), Inches(2.4), Inches(3.6), Inches(1.6), desc, size=14, color=C['dark'])
        # 时间标签
        rrect(s, x+Inches(1.3), Inches(4.0), Inches(1.4), Inches(0.4), fill=clr)
        tb(s, x+Inches(1.3), Inches(4.05), Inches(1.4), Inches(0.3), tm, size=12, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
        if i < 2:
            arrow_r(s, Inches(4.4 + i*4.3), Inches(2.8), Inches(0.5), Inches(0.4), fill=C['gray'])
    # 适用场景
    rrect(s, Inches(0.5), Inches(4.7), Inches(12.3), Inches(1.6), fill=C['orange_l'], border=C['orange'])
    tb(s, Inches(0.8), Inches(4.85), Inches(12), Inches(0.5), '🎯 适合用 DeepSeek 精加工的文档', size=18, color=C['orange'], bold=True)
    mtb(s, Inches(0.8), Inches(5.4), Inches(12), Inches(0.9), [
        {'text':'• 上级汇报材料（管理类、政企类）　• 制度/办法/方案（需严谨表述）　• 调研报告/讲话稿（需逻辑递进）',
         'size':14, 'color':C['dark'], 'mt':3}
    ])
    callout(s, '⚠️ 注意：DeepSeek 不能直接编造数据，请把所有素材都贴给它', C['red'])
    footer(s); pn(s); ns()

def slide_agent_card_intro():
    """S66b 智能体设计卡 - 场景介绍"""
    s = sld(); ctitle(s, '实操三：智能体设计卡', '不写代码，也能设计出你的第一个智能体')
    # 三个候选场景
    scenarios = [
        ('A', '任务督办智能体', '场景：领导布置了 5 项工作\n→ 智能体每天发提醒\n→ 收截止后自动催办\n→ 周末汇总完成率', C['green']),
        ('B', '客户邀约智能体', '场景：网点有 200 位老客户\n→ 输入"寄递业务"一键生成\n→ 个性化邀约话术 + 优惠\n→ 记录客户反馈', C['blue']),
        ('C', '公文助手智能体', '场景：办公室每天写简报\n→ 粘贴素材一键成稿\n→ 自动匹配公文格式\n→ 校对数据一致性', C['orange']),
    ]
    for i,(tag,name,desc,clr) in enumerate(scenarios):
        x = Inches(0.5 + i*4.3)
        rrect(s, x, Inches(1.5), Inches(4.0), Inches(4.5), fill=C['white'], border=clr)
        rrect(s, x, Inches(1.5), Inches(4.0), Inches(0.7), fill=clr)
        tb(s, x+Inches(0.2), Inches(1.6), Inches(0.6), Inches(0.5), tag, size=24, color=C['white'], bold=True)
        tb(s, x+Inches(0.9), Inches(1.65), Inches(3.0), Inches(0.5), name, size=18, color=C['white'], bold=True)
        tb(s, x+Inches(0.2), Inches(2.5), Inches(3.6), Inches(3.3), desc, size=13, color=C['dark'])
    # 任务说明
    rrect(s, Inches(0.5), Inches(6.2), Inches(12.3), Inches(0.7), fill=C['purple_l'], border=C['purple'])
    tb(s, Inches(0.8), Inches(6.32), Inches(12), Inches(0.5),
       '📋 任务：每组选 1 个场景，填写"智能体设计卡"，然后上台讲 2 分钟',
       size=16, color=C['purple'], bold=True)
    footer(s); pn(s); ns()

def slide_agent_card_template():
    """S66c 智能体设计卡 模板"""
    s = sld(); ctitle(s, '智能体设计卡 · 模板', '用六问法，让你的智能体从"概念"变成"可落地"')
    # 6 个问题卡片
    questions = [
        ('① 触发场景', '什么时候启动这个智能体？\n（用户主动发起？定时触发？）', C['green']),
        ('② 输入内容', '用户给智能体什么信息？\n（文字？图片？语音？表单？）', C['blue']),
        ('③ 处理逻辑', '智能体要做什么处理？\n（查知识？调工具？走流程？）', C['orange']),
        ('④ 输出结果', '智能体交付什么成果？\n（文字？表格？提醒？邮件？）', C['purple']),
        ('⑤ 护栏机制', '什么不能做？\n（涉密？虚假？超权限？）', C['red']),
        ('⑥ 效果评估', '怎么知道做得好？\n（用时？满意度？差错率？）', C['teal']),
    ]
    for i,(q,desc,clr) in enumerate(questions):
        x = Inches(0.4 + (i%3)*4.3)
        y = Inches(1.5 + (i//3)*2.7)
        rrect(s, x, y, Inches(4.1), Inches(2.4), fill=C['white'], border=clr)
        rrect(s, x, y, Inches(4.1), Inches(0.55), fill=clr)
        tb(s, x+Inches(0.2), y+Inches(0.05), Inches(3.7), Inches(0.45), q, size=16, color=C['white'], bold=True)
        tb(s, x+Inches(0.2), y+Inches(0.7), Inches(3.7), Inches(1.6), desc, size=12, color=C['dark'])
    callout(s, '📝 各组用大白纸填写 6 问，5 分钟设计 → 5 分钟互评 → 2 分钟展示', C['green'])
    footer(s); pn(s); ns()

def slide_agent_card_demo():
    """S66d 智能体设计卡 - 案例参考"""
    s = sld(); ctitle(s, '案例参考：任务督办智能体', '看看别人是怎么填这 6 问的')
    rows = [
        ['① 触发场景', '每周一上午 9:00 自动触发；也可手动指定任务'],
        ['② 输入内容', '领导布置的任务（文字/截图/语音转写）'],
        ['③ 处理逻辑', '拆解任务 → 匹配责任人 → 排期 → 加入提醒队列'],
        ['④ 输出结果', '每日 17:00 推送待办提醒；周末生成周报'],
        ['⑤ 护栏机制', '不发送涉密信息；人工确认后才发出'],
        ['⑥ 效果评估', '任务按时完成率 ≥ 85%；员工满意度 ≥ 4/5'],
    ]
    y = 1.6
    for label, content in rows:
        rrect(s, Inches(0.5), Inches(y), Inches(2.2), Inches(0.7), fill=C['green'])
        tb(s, Inches(0.6), Inches(y+0.1), Inches(2.0), Inches(0.5), label, size=15, color=C['white'], bold=True)
        rrect(s, Inches(2.7), Inches(y), Inches(10.1), Inches(0.7), fill=C['white'], border=C['gray'])
        tb(s, Inches(2.9), Inches(y+0.1), Inches(9.8), Inches(0.5), content, size=14, color=C['dark'])
        y += 0.75
    callout(s, '🎯 关键：6 问填完，这个智能体就"长出来"了——扣子上传知识库+配工作流就能跑', C['blue'])
    footer(s); pn(s); ns()

def slide_action_card_lesson():
    """S69a 30 天行动卡 - 课上版"""
    s = sld(); ctitle(s, '课后 30 天行动卡 · 课上填写', '写下你回去要落地的第一个 AI 场景')
    # 三栏填空
    cols = [
        ('🎯 我的 30 天目标', '我想用 AI 解决 ＿＿＿＿＿\n场景是 ＿＿＿＿＿＿＿\n每周投入 ＿＿＿＿＿\n', C['green']),
        ('📅 第 1 周任务', '用 AI 完成 1 篇公文/汇报\n   截图发到课程群\n   ', C['blue']),
        ('📅 第 2-3 周任务', '用豆包+即梦做 1 套宣传物料\n用扣子搭 1 个简单智能体\n   ', C['orange']),
    ]
    for i,(t,body,clr) in enumerate(cols):
        x = Inches(0.5 + i*4.3)
        rrect(s, x, Inches(1.5), Inches(4.0), Inches(4.5), fill=C['white'], border=clr)
        rrect(s, x, Inches(1.5), Inches(4.0), Inches(0.6), fill=clr)
        tb(s, x+Inches(0.2), Inches(1.6), Inches(3.6), Inches(0.4), t, size=15, color=C['white'], bold=True)
        tb(s, x+Inches(0.2), Inches(2.3), Inches(3.6), Inches(3.5), body, size=14, color=C['dark'])
    rrect(s, Inches(0.5), Inches(6.2), Inches(12.3), Inches(0.7), fill=C['gold'], border=C['orange'])
    tb(s, Inches(0.8), Inches(6.32), Inches(12), Inches(0.5),
       '⭐ 承诺：30 天后回到群里发 200 字心得 — 说说"我用了 AI 之后发生了什么变化"',
       size=16, color=C['dark'], bold=True)
    footer(s); pn(s); ns()

def slide_action_week1():
    """S69b 第 1 周：用 AI 写一篇公文/汇报"""
    s = sld(); ctitle(s, '30 天行动 · 第 1 周', '用 AI 写一篇公文/汇报（截图发群）')
    # 任务卡
    rrect(s, Inches(0.5), Inches(1.5), Inches(6.0), Inches(5.0), fill=C['white'], border=C['green'])
    rrect(s, Inches(0.5), Inches(1.5), Inches(6.0), Inches(0.6), fill=C['green'])
    tb(s, Inches(0.7), Inches(1.6), Inches(5.6), Inches(0.4), '📋 任务清单', size=18, color=C['white'], bold=True)
    tasks = [
        '✅ 选 1 份本周真实公文/汇报（脱敏）',
        '✅ 用五要素法写提示词',
        '✅ 豆包出初稿 → DeepSeek 润色',
        '✅ 人工核事实/核数据',
        '✅ 截图发课程群（带 200 字心得）',
    ]
    y = 2.4
    for t in tasks:
        tb(s, Inches(0.7), Inches(y), Inches(5.6), Inches(0.5), t, size=15, color=C['dark'])
        y += 0.55
    # 安康本地化提示
    rrect(s, Inches(6.8), Inches(1.5), Inches(6.0), Inches(5.0), fill=C['white'], border=C['orange'])
    rrect(s, Inches(6.8), Inches(1.5), Inches(6.0), Inches(0.6), fill=C['orange'])
    tb(s, Inches(7.0), Inches(1.6), Inches(5.6), Inches(0.4), '💡 安康本地化场景', size=18, color=C['white'], bold=True)
    local = [
        '🍵 紫阳富硒茶/平利绞股蓝推介',
        '📦 旺季寄递业务调度汇报',
        '🏪 端午节社区活动简报',
        '📊 经营分析周报/月报',
        '🤝 政企客户走访汇报',
    ]
    y = 2.4
    for t in local:
        tb(s, Inches(7.0), Inches(y), Inches(5.6), Inches(0.5), t, size=15, color=C['dark'])
        y += 0.55
    callout(s, '⏰ 截止：第 2 周上课前截图发群 → 讲师随机点评', C['red'])
    footer(s); pn(s); ns()

def slide_action_week2():
    """S69c 第 2 周：用豆包+即梦做一套宣传物料"""
    s = sld(); ctitle(s, '30 天行动 · 第 2 周', '用豆包+即梦做一套宣传物料（截图发群）')
    # 物料包构成
    rrect(s, Inches(0.5), Inches(1.5), Inches(6.0), Inches(5.0), fill=C['white'], border=C['blue'])
    rrect(s, Inches(0.5), Inches(1.5), Inches(6.0), Inches(0.6), fill=C['blue'])
    tb(s, Inches(0.7), Inches(1.6), Inches(5.6), Inches(0.4), '🎨 一套物料包 = 3 件', size=18, color=C['white'], bold=True)
    items = [
        '🖼️ 1 张宣传海报（即梦）',
        '✍️ 1 段朋友圈文案（豆包）',
        '📞 1 段客户邀约话术（豆包）',
    ]
    y = 2.4
    for t in items:
        tb(s, Inches(0.7), Inches(y), Inches(5.6), Inches(0.6), t, size=15, color=C['dark'])
        y += 0.65
    # 三步流程
    rrect(s, Inches(6.8), Inches(1.5), Inches(6.0), Inches(5.0), fill=C['white'], border=C['purple'])
    rrect(s, Inches(6.8), Inches(1.5), Inches(6.0), Inches(0.6), fill=C['purple'])
    tb(s, Inches(7.0), Inches(1.6), Inches(5.6), Inches(0.4), '🪜 三步流程', size=18, color=C['white'], bold=True)
    flow = [
        '① 明确业务目标（引流？转化？）',
        '② 豆包写文案（五要素法）',
        '③ 即梦做海报（描述+风格）',
    ]
    y = 2.4
    for t in flow:
        tb(s, Inches(7.0), Inches(y), Inches(5.6), Inches(0.6), t, size=15, color=C['dark'])
        y += 0.65
    callout(s, '💡 主题建议：安康富硒茶/端午助农/网点宣传/寄递推广', C['green'])
    footer(s); pn(s); ns()

def slide_action_week3_summary():
    """S69d 第 3 周+总结"""
    s = sld(); ctitle(s, '30 天行动 · 第 3 周 + 总结', '用扣子搭一个简单智能体 + 30 天心得分享')
    # 第 3 周
    rrect(s, Inches(0.5), Inches(1.5), Inches(6.0), Inches(2.8), fill=C['white'], border=C['orange'])
    rrect(s, Inches(0.5), Inches(1.5), Inches(6.0), Inches(0.6), fill=C['orange'])
    tb(s, Inches(0.7), Inches(1.6), Inches(5.6), Inches(0.4), '🛠️ 第 3 周：用扣子搭智能体', size=18, color=C['white'], bold=True)
    week3 = [
        '✅ 注册扣子 → 创建智能体',
        '✅ 填六问设计卡（场景/输入/逻辑/输出/护栏/评估）',
        '✅ 上传知识库（5-10 条常见问答）',
        '✅ 截图发群',
    ]
    y = 2.3
    for t in week3:
        tb(s, Inches(0.7), Inches(y), Inches(5.6), Inches(0.45), t, size=14, color=C['dark'])
        y += 0.45
    # 总结
    rrect(s, Inches(6.8), Inches(1.5), Inches(6.0), Inches(2.8), fill=C['white'], border=C['green'])
    rrect(s, Inches(6.8), Inches(1.5), Inches(6.0), Inches(0.6), fill=C['green'])
    tb(s, Inches(7.0), Inches(1.6), Inches(5.6), Inches(0.4), '📝 30 天总结分享', size=18, color=C['white'], bold=True)
    summary = [
        '✅ 200 字心得（带截图）',
        '✅ 说说 3 周做下来发生了什么变化',
        '✅ 遇到什么困难、怎么解决的',
        '✅ 下一步打算怎么用 AI',
    ]
    y = 2.3
    for t in summary:
        tb(s, Inches(7.0), Inches(y), Inches(5.6), Inches(0.45), t, size=14, color=C['dark'])
        y += 0.45
    # 群打卡模板
    rrect(s, Inches(0.5), Inches(4.5), Inches(12.3), Inches(2.0), fill=C['blue_l'], border=C['blue'])
    tb(s, Inches(0.8), Inches(4.65), Inches(12), Inches(0.5), '📱 微信群打卡模板', size=18, color=C['blue'], bold=True)
    mtb(s, Inches(0.8), Inches(5.2), Inches(12), Inches(1.3), [
        {'text':'【安康邮政AI 30天挑战 · 第__周】部门：＿＿ 姓名：＿＿', 'size':14, 'color':C['dark'], 'bold':True, 'mt':3},
        {'text':'本周任务：○公文汇报 ○宣传物料 ○智能体', 'size':13, 'color':C['dark'], 'mt':5},
        {'text':'完成情况：○完成 ○部分完成（卡点：＿＿＿）', 'size':13, 'color':C['dark'], 'mt':3},
        {'text':'心得：＿＿＿＿＿＿＿＿（50-200 字）', 'size':13, 'color':C['dark'], 'mt':3},
    ])
    callout(s, '🎁 鼓励：完成 3 周打卡+总结的学员，下次复训可优先报名', C['orange'])
    footer(s); pn(s); ns()

def slide_groupie_closing():
    """S73 合影寄语页"""
    s = sld(); bg(s, C['dark_bg'])
    # 装饰圆
    for i in range(3): circle(s, Inches(-1+i*5), Inches(8-i*3), Inches(3+i), fill=C['green_d'])
    rect(s, Inches(0), Inches(0), W, Inches(0.06), fill=C['gold'])
    rect(s, Inches(0), Inches(7.2), W, Inches(0.3), fill=C['gold'])
    tb(s, Inches(0.5), Inches(7.2), Inches(5), Inches(0.3), '安康邮政 · AI赋能实战培训', size=10, color=C['green_d'], bold=True)
    # 标题
    tb(s, Inches(1.5), Inches(1.5), Inches(10.5), Inches(1.0), '从今天起，让 AI 成为你的同事', size=44, color=C['white'], bold=True, align=PP_ALIGN.CENTER)
    rect(s, Inches(5.5), Inches(2.7), Inches(2.3), Inches(0.03), fill=C['gold'])
    tb(s, Inches(2), Inches(3.0), Inches(9.5), Inches(0.8), 'AI 不会取代人，但会用 AI 的人会取代不会用 AI 的人', size=22, color=RGBColor(0xCC,0xEE,0xCC), align=PP_ALIGN.CENTER)
    # 三句寄语
    mtb(s, Inches(2), Inches(4.5), Inches(9.5), Inches(2.0), [
        {'text':'🌱 30 天后，我们看一个"用 AI 之后的变化"', 'size':18, 'color':C['white'], 'mt':15, 'align':PP_ALIGN.CENTER},
        {'text':'🤝 课程群永远开放，有问题随时抛', 'size':18, 'color':C['white'], 'mt':10, 'align':PP_ALIGN.CENTER},
        {'text':'📷 合影留念，把今天的热情带回去', 'size':18, 'color':C['white'], 'mt':10, 'align':PP_ALIGN.CENTER},
    ])
    tb(s, Inches(2), Inches(6.7), Inches(9.5), Inches(0.5), '安康邮政 · 2026年', size=14, color=RGBColor(0xAA,0xAA,0xAA), align=PP_ALIGN.CENTER)
    pn(s); ns()


# ═══════════════════════════════════════════
# 追加 13 张 v2 新页（顺序按课程时间表）
# ═══════════════════════════════════════════

# 上午茶歇 (在 S18 互动练习之后、S20 模块三标题之前)
slide_break_am()

# S18b DeepSeek 对比演示 (在 S18 互动练习之后)
slide_deepseek_compare()

# S21b DeepSeek 公文 (在 S21 六步法之后、S22 Step 1-2 之前)
slide_deepseek_gongwen()

# 午餐 (在 S65/S66 之后、下午开场前)
slide_lunch()

# 下午茶歇 (在实操二 S64 之后、实操三 S66b 之前)
slide_break_pm()

# S66b/c/d 实操三：智能体设计卡
slide_agent_card_intro()
slide_agent_card_template()
slide_agent_card_demo()

# S69a-d 30 天行动卡
slide_action_card_lesson()
slide_action_week1()
slide_action_week2()
slide_action_week3_summary()

# S73 合影寄语
slide_groupie_closing()


# ═══════════════════════════════════════════
# 保存
# ═══════════════════════════════════════════

OUTPUT_PPTX = str(OUT_DIR / '安康邮政AI培训_Day1_v2.pptx')
prs.save(OUTPUT_PPTX)
print(f'\n✅ PPT 生成完成: {OUTPUT_PPTX}')
print(f'   总页数: {len(prs.slides)}')
print(f'   v2 新增: 13 张（茶歇×2、DeepSeek×2、午餐×1、智能体卡×3、行动卡×4、合影×1）')
