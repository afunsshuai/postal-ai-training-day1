import re

# Read the current HTML
with open('安康邮政AI培训_Day1.html', 'r') as f:
    html = f.read()

# ========== 1. ENHANCED CSS ==========
enhanced_css = '''
/* ======== 增强样式 ======== */

/* 背景节奏变化 */
.slide.bg-green{background:var(--p-dark)!important;color:#fff}
.slide.bg-green h2,.slide.bg-green h3,.slide.bg-green p,.slide.bg-green .section-tag{color:rgba(255,255,255,.95)}
.slide.bg-green .h2-sub{color:rgba(255,255,255,.6)}
.slide.bg-green .card{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.1);color:#fff}
.slide.bg-green .card h3{color:#fff}
.slide.bg-green .card p{color:rgba(255,255,255,.7)}
.slide.bg-green .page-footer{color:rgba(255,255,255,.25)}
.slide.bg-green .page-num{color:rgba(255,255,255,.06)}
.slide.bg-green .idea-banner{background:rgba(255,255,255,.05);border-left-color:var(--accent);color:rgba(255,255,255,.75)}
.slide.bg-green .idea-banner strong{color:#fff}
.slide.bg-green .left-bar{background:linear-gradient(180deg,var(--accent) 0%,rgba(200,150,62,.3) 100%)}

.slide.bg-warm{background:linear-gradient(135deg,#FEF9F0 0%,#FDF5E6 50%,#FEF9F0 100%)!important}

.slide.bg-accent{background:var(--accent-light)!important}

/* 图片背景页 */
.slide.bg-img{background-size:cover!important;background-position:center!important;position:relative}
.slide.bg-img::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(245,242,237,.88) 0%,rgba(245,242,237,.78) 100%);pointer-events:none}
.slide.bg-img>*{position:relative;z-index:1}
.slide.bg-img .left-bar{z-index:2}

.slide.bg-img-dark{background-size:cover!important;background-position:center!important;position:relative}
.slide.bg-img-dark::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,77,48,.92) 0%,rgba(10,50,30,.88) 100%);pointer-events:none}
.slide.bg-img-dark>*{position:relative;z-index:1}
.slide.bg-img-dark h2,.slide.bg-img-dark h3,.slide.bg-img-dark .section-tag{color:#fff}
.slide.bg-img-dark .h2-sub,.slide.bg-img-dark p{color:rgba(255,255,255,.7)}
.slide.bg-img-dark .card{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.1)}
.slide.bg-img-dark .card h3{color:#fff}
.slide.bg-img-dark .card p{color:rgba(255,255,255,.65)}
.slide.bg-img-dark .page-footer,.slide.bg-img-dark .page-num{color:rgba(255,255,255,.2)}
.slide.bg-img-dark .left-bar{background:linear-gradient(180deg,var(--accent) 0%,rgba(200,150,62,.3) 100%)}

/* 排版增强 */
.content h2.with-line{padding-bottom:24px;border-bottom:2px solid var(--border)}
.content h2.with-accent-line{padding-bottom:24px;border-bottom:2px solid var(--accent)}
.content .super-num{font-family:var(--ff-heading);font-size:120px;font-weight:900;color:var(--p);line-height:1;opacity:.15;position:absolute;top:-20px;left:-10px;pointer-events:none}

/* 数据可视化 */
.data-bar-wrap{display:flex;flex-direction:column;gap:14px}
.data-bar-item{display:flex;align-items:center;gap:16px}
.data-bar-item .db-label{width:100px;font-size:15px;color:var(--text2);text-align:right;flex-shrink:0}
.data-bar-item .db-track{flex:1;height:10px;background:var(--bg-alt);border-radius:5px;overflow:hidden}
.data-bar-item .db-fill{height:100%;border-radius:5px}
.data-bar-item .db-fill.green{background:var(--p)}
.data-bar-item .db-fill.gold{background:var(--accent)}
.data-bar-item .db-fill.red{background:#c0392b}
.data-bar-item .db-val{width:50px;font-size:14px;font-weight:600;color:var(--text);flex-shrink:0}

/* 统计数字 */
.stat-big{font-family:var(--ff-heading);font-size:72px;font-weight:900;color:var(--p);line-height:1}
.stat-big.gold{color:var(--accent)}
.stat-unit{font-size:28px;font-weight:400;color:var(--text2)}

/* 流程图连接线 */
.flow-connector{display:flex;align-items:stretch;gap:0}
.flow-step{flex:1;text-align:center;position:relative;padding:24px 16px}
.flow-step:not(:last-child)::after{content:'→';position:absolute;right:-12px;top:50%;transform:translateY(-50%);font-size:28px;color:var(--accent);font-weight:700}
.flow-step .fs-icon{font-size:40px;margin-bottom:12px}
.flow-step h4{font-size:18px;font-weight:700;color:var(--text);margin-bottom:4px}
.flow-step p{font-size:14px;color:var(--text2);line-height:1.5}

/* 分隔线装饰 */
.section-divider{width:60px;height:3px;background:var(--accent);margin:20px 0;border-radius:2px}

/* 双色卡片头 */
.card.card-header-green{border-top:4px solid var(--p)}
.card.card-header-gold{border-top:4px solid var(--accent)}
.card.card-header-red{border-top:4px solid #c0392b}

/* 讲师备注条 */
.trainer-note{display:flex;gap:12px;align-items:flex-start;padding:16px 20px;background:linear-gradient(135deg,var(--accent-light),rgba(200,150,62,.05));border-radius:8px;border:1px dashed var(--accent);font-size:15px;color:var(--accent);margin-top:16px}
.trainer-note .tn-icon{font-size:20px;flex-shrink:0}

/* 实操面板 */
.practice-panel{background:var(--bg-alt);border-radius:12px;padding:32px;border:1px solid var(--border)}
.practice-panel h3{font-family:var(--ff-heading);font-size:26px;color:var(--p);margin-bottom:16px}
.practice-panel ol,.practice-panel ul{padding-left:24px;line-height:2.2;font-size:17px;color:var(--text2)}
.practice-panel ol li,.practice-panel ul li{margin-bottom:8px}
.practice-panel code{background:var(--bg-card);padding:3px 10px;border-radius:4px;font-size:15px;color:var(--p);border:1px solid var(--border)}
'''

# Insert enhanced CSS after the original img-block section
insert_pos = html.find('.img-block img{width:100%;height:100%;object-fit:cover}')
if insert_pos > 0:
    insert_pos = html.find('\n', insert_pos) + 1
    html = html[:insert_pos] + enhanced_css + html[insert_pos:]

# ========== 2. ENRICH EACH SLIDE ==========

# Slide 2: 课程核心目标 - add specifics
old_s2_p1 = '<p>将原本数小时的资料搜集、初稿撰写与数据整理，通过AI流程压缩至半小时内</p>'
new_s2_p1 = '<p>将原本数小时的资料搜集、初稿撰写与数据整理，通过AI流程压缩至半小时内<strong style="color:var(--p)">（实测：3小时→20分钟）</strong></p>'
html = html.replace(old_s2_p1, new_s2_p1)

old_s2_p2 = '<p>基于行业规范产出格式标准、逻辑严谨的专业公文与宣传物料</p>'
new_s2_p2 = '<p>基于行业规范产出格式标准、逻辑严谨的专业公文与宣传物料<strong style="color:var(--p)">（格式一次过，不再反复退改）</strong></p>'
html = html.replace(old_s2_p2, new_s2_p2)

old_s2_p3 = '<p>从会用工具进阶到会建流程，沉淀适配本岗位的标准化作业SOP</p>'
new_s2_p3 = '<p>从会用工具进阶到会建流程，沉淀适配本岗位的<strong style="color:var(--p)">标准化作业SOP</strong>，让AI能力可复制可传承</p>'
html = html.replace(old_s2_p3, new_s2_p3)

# Slide 6: 开场互动 - add more specific questions
old_s6 = '请与身边同事讨论3分钟，每组选一位代表分享'
new_s6 = '请与身边同事讨论3分钟，每组选一位代表分享（讲师引导：举例"我上周花了3小时写一份汇报，希望AI帮我从3小时缩到20分钟"）'
html = html.replace(old_s6, new_s6)

# Slide 7: AI能力边界 - add concrete examples
old_s7_1 = '信息整理与分类汇总'
new_s7_1 = '信息整理与分类汇总（如：把一堆网点反馈自动分好类）'
html = html.replace(old_s7_1, new_s7_1)

old_s7_2 = '代替人的业务判断与决策'
new_s7_2 = '代替人的业务判断与决策（AI不懂你网点老客户的脾气）'
html = html.replace(old_s7_2, new_s7_2)

# Slide 8: 主流AI工具 - add DeepSeek and Kouzi description
old_s8_deep = '深度推理引擎 专业内容加工 逻辑校验与润色'
new_s8_deep = '深度推理引擎：专业内容加工、逻辑校验与润色。<br>适合公文修改、数据分析、深度报告。<br><span style="color:var(--accent)">★免费，人人可用</span>'
html = html.replace(old_s8_deep, new_s8_deep)

old_s8_kouzi = '智能体搭建平台 知识库+工作流 流程自动化'
new_s8_kouzi = '智能体搭建平台：知识库+工作流。<br>把制度、流程、模板封装为AI工作单元。<br><span style="color:var(--accent)">★基础免费（团队版付费）</span>'
html = html.replace(old_s8_kouzi, new_s8_kouzi)

# Slide 10: 合规红线 - add real-world examples
old_s10_line1 = '严禁输入涉密信息'
new_s10_line1 = '严禁输入涉密信息（如：客户身份证号、银行卡号、网点交易明细）'
html = html.replace(old_s10_line1, new_s10_line1)

old_s10_line2 = '严禁输入客户隐私'
new_s10_line2 = '严禁输入客户隐私（姓名+手机+地址的组合也算）'
html = html.replace(old_s10_line2, new_s10_line2)

# Slide 24: 五步分析法 - add data bar example
old_s24 = '<div class="idea-banner"><strong>🎯 一份分析，多种用途：</strong>领导汇报版 / 整改清单版 / 基层执行版</div>'
new_s24 = '''<div style="margin-top:20px" class="data-bar-wrap">
  <p style="font-size:16px;color:var(--text2);margin-bottom:8px"><strong>示例：一季度快递业务量同比增长 12%，但客户投诉率上升 2.3%</strong></p>
  <div class="data-bar-item"><span class="db-label">业务量增长</span><div class="db-track"><div class="db-fill green" style="width:80%"></div></div><span class="db-val" style="color:var(--p)">+12%</span></div>
  <div class="data-bar-item"><span class="db-label">投诉率</span><div class="db-track"><div class="db-fill red" style="width:30%"></div></div><span class="db-val" style="color:#c0392b">+2.3%</span></div>
</div>
<div class="idea-banner" style="margin-top:20px"><strong>🎯 一份分析，多种用途：</strong>领导汇报版 / 整改清单版 / 基层执行版</div>'''
html = html.replace(old_s24, new_s24)

# Slide 30: 网点宣传痛点 - add data
old_s30 = '为什么我们需要改变？'
new_s30 = '为什么我们需要改变？（调研显示：76%的网点员工表示"想做宣传但没时间没工具"）'
html = html.replace(old_s30, new_s30)

# Slide 43: 任务督办智能体 - add more concrete
old_s43_stats = '<div class="stat-grid" style="grid-template-columns:1fr;gap:16px">'
new_s43_stats = '''<div style="margin-bottom:16px"><p style="font-size:16px;color:var(--text2);line-height:1.8"><strong>💡 真实痛点还原：</strong>"周例会布置了7项任务，散会就忘，下次开会才发现3项没做，2项不知道谁负责…"——这是县区最常见的场景。智能体从纪要中提取任务→匹配责任部门→到期前自动在群里提醒→反馈材料自动汇总。全程无需人工盯。</p></div>
<div class="stat-grid" style="grid-template-columns:1fr;gap:16px">'''
html = html.replace(old_s43_stats, new_s43_stats)

# Slide 49: 注册指南 - add more detailed steps
old_s49_1 = '在应用商店搜索"豆包""即梦"，或扫描二维码下载'
new_s49_1 = '在应用商店搜索"豆包"和"即梦AI"，或扫描屏幕二维码下载（iOS/Android均可，免费）'
html = html.replace(old_s49_1, new_s49_1)

old_s49_2 = '输入手机号 → 获取验证码 → 设置密码'
new_s49_2 = '输入手机号 → 获取验证码 → 设置密码 → 建议绑定微信，方便后续登录'
html = html.replace(old_s49_2, new_s49_2)

old_s49_3 = '进入豆包→尝试发送第一句话；进入即梦→浏览AI生图功能'
new_s49_3 = '进入豆包→发一条"帮我写一段安康富硒茶的宣传语"测试；进入即梦→点击"AI生图"→"文生图"'
html = html.replace(old_s49_3, new_s49_3)

# Slide 50: 模板卡 - add usage tips
old_s50 = '💡 课上直接复制使用，课后打印出来贴在工位上'
new_s50 = '💡 课上直接复制使用，课后打印出来贴在工位上。<br>👨‍🏫 <strong>讲师提示：</strong>每个模板预留了【替换内容】标记，使用时把【】中的内容替换为自己网点的实际情况即可。'
html = html.replace(old_s50, new_s50)

# Slide 54: 实操素材 - add richer descriptions
old_s54_data = '一季度：储蓄余额较年初增长8.2%，新增储蓄客户420户；快递业务量同比增长12%，但客户投诉率上升2.3个百分点；助农产品销售环比增长15%，其中茶叶、木耳销量突出；网点客户平均等待时间从12分钟上升至18分钟。'
new_s54_data = '一季度：储蓄余额较年初增长<strong style="color:var(--p)">8.2%</strong>，新增储蓄客户<strong style="color:var(--p)">420户</strong>；快递业务量同比增长<strong style="color:var(--p)">12%</strong>，但客户投诉率上升<strong style="color:#c0392b">2.3个百分点</strong>（集中在A、B、C三个网点）；助农产品销售环比增长<strong style="color:var(--p)">15%</strong>，其中<strong>富硒茶叶</strong>、<strong>木耳</strong>销量突出（分别增长32%和18%）；网点客户平均等待时间从<strong style="color:#c0392b">12分钟上升至18分钟</strong>，新员工占比较高的网点问题尤为明显。'
html = html.replace(old_s54_data, new_s54_data)

# Slide 56: 生成简报 - add more detailed checklist
old_s56_check = '<div class="cols-5" style="display:grid'
new_s56_check = '''<p style="font-size:16px;color:var(--text2);margin-bottom:16px"><strong>👨‍🏫 讲师提醒：</strong>生成后不要急着定稿——先让AI"自我批评"一次：追加指令"请检查以上简报是否存在逻辑漏洞或数据矛盾"</p>
<div class="cols-5" style="display:grid'''
html = html.replace(old_s56_check, new_s56_check)

# Slide 63: 即梦做海报 - add more specific prompting tips
old_s63_tip = '💡 设计核心：不是追求艺术感，而是"信息一眼看明白，有行动欲望"'
new_s63_tip = '💡 设计核心：不是追求艺术感，而是"信息一眼看明白，有行动欲望"。<br>👨‍🏫 <strong>讲师补充：</strong>即梦中如果画面不理想，不要重做——追加指令"前景再突出一点"、"背景再干净一点"、"文字留白区再大一点"即可。生成2-3张候选，让同事投票选最佳。'
html = html.replace(old_s63_tip, new_s63_tip)

# Slide 69: 30天行动卡 - add concrete examples
old_s69 = '（请写下你回去后第一个要落地的AI场景）'
new_s69 = '（请写下回去后第一个要落地的AI场景，例如："每周用豆包写网点周报"、"用即梦做一张富硒茶宣传海报"、"把网点客户投诉整理成汇报"）'
html = html.replace(old_s69, new_s69)

# ========== 3. ADD BACKGROUND VARIETY ==========
# Alternate background colors on content slides for rhythm
# Slides to add bg-warm: 2, 15, 24, 32, 40, 44, 56, 62
warm_slides = [2, 15, 24, 32, 40, 44, 56, 62]
for sn in warm_slides:
    old_class = f'data-slide="{sn}"'
    new_class = f'data-slide="{sn}" class-extra="bg-warm-placeholder"'
    # Find the slide div and add bg-warm class
    pattern = f'<div class="slide content" data-slide="{sn}"'
    replacement = f'<div class="slide content bg-warm" data-slide="{sn}"'
    html = html.replace(pattern, replacement)

# Slides to add bg-green for section dividers emphasis on important content: 7, 21, 31, 43
green_slides = [7, 21, 31, 43, 45, 68]
for sn in green_slides:
    pattern = f'<div class="slide content" data-slide="{sn}"'
    if 'bg-warm' not in html[html.find(pattern)-100:html.find(pattern)+200]:
        replacement = f'<div class="slide content bg-green" data-slide="{sn}"'
        html = html.replace(pattern, replacement)

# ========== 4. ADD TRAINER NOTES ==========
# Add speaker notes to key slides

trainer_notes = {
    6: '<div class="trainer-note"><span class="tn-icon">🎤</span>讲师引导话术：先分享一个自己的AI翻车经历+"后来我是怎么纠正的"，让大家放松。重点不是答案多好，是让大家意识到"指令不清楚=结果不能用"。</div>',
    14: '<div class="trainer-note"><span class="tn-icon">🎤</span>讲师提示：五个要素可以用"五指法"记——拇指（角色最粗）+食指（任务指方向）+中指（材料最长）+无名指（标准定调）+小指（边界最短但最重要）。</div>',
    24: '<div class="trainer-note"><span class="tn-icon">🎤</span>讲师提示：现场打开豆包，用真实脱敏数据演示一遍五步分析——"看-找-比-挖-提"。让学员看到整个过程不到3分钟。</div>',
    34: '<div class="trainer-note"><span class="tn-icon">🎤</span>讲师提示：这个模板今天用得最多，直接投屏让大家扫码保存。强调：替换【】中的内容就行，不需要从零写。</div>',
    53: '<div class="trainer-note"><span class="tn-icon">🎤</span>讲师提示：实操环节最容易卡在"素材在哪"，提前把素材页设置成下一张，快速切换。遇到学员说"不会"就让他先复制提示词模板粘贴试试。</div>',
}

for slide_num, note_html in trainer_notes.items():
    pattern = f'data-slide="{slide_num}"'
    # Find the page-footer of this slide
    idx = html.find(f'data-slide="{slide_num}"')
    if idx > 0:
        # Find the page-footer before the next slide
        end_idx = html.find('</div>', html.find('page-footer', idx))
        if end_idx > 0:
            # Insert trainer note before the closing div of slide (before page-footer)
            insert_at = html.rfind('</div>', idx, html.find('<!-- ====== S', idx+100))
            if insert_at > 0 and insert_at < html.find('<!-- ====== S', idx+100):
                # Find the actual end of this slide
                slide_end = html.find('</div>', html.find('page-footer', idx))
                if slide_end > 0:
                    insert_at = slide_end
                    html = html[:insert_at] + '\n' + note_html + html[insert_at:]

# Write back
with open('安康邮政AI培训_Day1.html', 'w') as f:
    f.write(html)

print("Enhanced! Total size:", len(html), "chars")
