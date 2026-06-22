#!/usr/bin/env python3
"""Enrich all 72 slides with full content from PDF course materials"""
import re

with open('安康邮政AI培训_Day1.html', 'r') as f:
    html = f.read()

# ============================================================
# SLIDE-BY-SLIDE CONTENT ENRICHMENT
# Each replacement adds substantive content from the PDFs
# ============================================================

enrichments = [
    # --- SLIDE 2: 课程核心目标 — add deeper value points ---
    ('''<p>将原本数小时的资料搜集、初稿撰写与数据整理，通过AI流程压缩至半小时内<strong style="color:var(--p)">（实测：3小时→20分钟）</strong></p>''',
     '''<p>将原本需要数小时的资料搜集、初稿撰写与数据整理工作，通过AI自动化流程压缩至半小时内完成，释放核心工作精力。<br><strong style="color:var(--p)">结果：告别加班，把时间留给关键决策。</strong></p>'''),

    ('''<p>基于行业规范产出格式标准、逻辑严谨的专业公文与宣传物料<strong style="color:var(--p)">（格式一次过，不再反复退改）</strong></p>''',
     '''<p>基于行业规范与历史优质案例训练，AI辅助产出逻辑严谨、格式标准、符合政企行文要求的专业公文，减少反复修改成本。<br><strong style="color:var(--p)">结果：一次通过，专业形象零失误。</strong></p>'''),

    ('''<p>从会用工具进阶到会建流程，沉淀适配本岗位的<strong style="color:var(--p)">标准化作业SOP</strong>，让AI能力可复制可传承</p>''',
     '''<p>摒弃单纯的工具操作教学，聚焦实战落地。帮助学员掌握一套可复制、可复用的AI应用流程，将智能技术深度融入日常工作流，让AI能力可复制可传承。<br><strong style="color:var(--p)">不止于工具，更是实战流程。</strong></p>'''),

    # --- SLIDE 3: 全天课程总览 - expand with richer descriptions ---
    ('''>模块一</span><span class="t-desc">AI认知破冰 —— 建立正确认知基线，了解工具边界与合规红线</span></div>''',
     '''>模块一</span><span class="t-desc">AI认知破冰 —— 建立正确的AI认知基线，了解工具能力边界与合规红线（45分钟）</span></div>
          <div class="timeline-row"><span class="time"></span><span class="t-label">模块二</span><span class="t-desc">指挥AI的艺术 —— 掌握提示词五要素，让AI精准理解你的业务意图（40分钟）</span></div>'''),

    # --- SLIDE 4: 课程面向对象 - expand role descriptions ---
    ('''<p>各级负责人<br>掌握AI应用方向<br>推动组织效能提升</p>''',
     '''<p>各级负责人<br>掌握AI应用方向<br>推动组织效能提升<br><span style="font-size:13px;color:var(--text3)">覆盖从战略决策到执行落地的关键角色</span></p>'''),

    ('''<p>行政办公人员<br>公文处理与汇报<br>材料撰写提效</p>''',
     '''<p>行政办公人员<br>公文处理与汇报<br>材料撰写提效<br><span style="font-size:13px;color:var(--text3)">公文、汇报、宣传物料</span></p>'''),

    ('''<p>业务分析人员<br>数据洞察与决策<br>经营研判支撑</p>''',
     '''<p>业务分析人员<br>数据洞察与决策<br>经营研判支撑<br><span style="font-size:13px;color:var(--text3)">经营分析、市场研判</span></p>'''),

    # --- SLIDE 7: AI能力边界 - vastly expand ---
    ('''>• 信息整理与分类汇总（如：把一堆网点反馈自动分好类）</span></div>''',
     '''>• 信息整理与分类汇总（如：把一堆网点反馈自动分好类）<br>• 文字内容快速生成与润色<br>• 基础数据分析与趋势识别<br>• 格式标准化与合规校验<br>• 多语言翻译与话术优化<br>• 图片生成与视觉设计辅助<br>• 知识快速检索与问答</span></div>'''),

    ('''>• 代替人的业务判断与决策（AI不懂你网点老客户的脾气）</span></div>''',
     '''>• 代替人的业务判断与决策（AI不懂你网点老客户的脾气）<br>• 保证100%事实准确（需人工复核）<br>• 理解未表达的隐含需求<br>• 处理涉密和敏感信息<br>• 创造性地解决全新问题<br>• 承担工作责任与后果<br>• 替代人际沟通与情感连接</span></div>'''),

    # --- SLIDE 8: 主流AI工具 — add cost and positioning ---
    ('''<h3>豆包</h3><p>全功能AI助手<br>文字/图片/语音<br>多模态处理</p>''',
     '''<h3>豆包</h3><p style="color:var(--p);font-weight:600;margin-bottom:6px">办公提效首选入口</p><p>全功能AI助手：文字/图片/语音/多模态处理。支持上传图片、PDF、录音等多种格式。<br><span style="color:var(--accent)">★基础免费，人人可用</span></p>'''),

    # --- SLIDE 10: 合规红线 - add principles ---
    ('''<div class="idea-banner accent-banner" style="margin-top:24px"><strong>⚠️ 课堂金句：</strong>AI输出质量，不取决于你问得多长，而取决于你给没给清楚任务边界。</div>''',
     '''<div class="idea-banner accent-banner" style="margin-top:24px"><strong>⚠️ 课堂金句：</strong>AI输出质量，不取决于你问得多长，而取决于你给没给清楚任务边界。</div>
      <div class="idea-banner" style="margin-top:12px"><strong>🔑 合规总原则：</strong>人能看什么，AI才能查什么；人不能做的事，AI也不能做。AI输出必须人工复核——人是最终责任主体。</div>'''),

    # --- SLIDE 13: 清晰指令的重要性 — expand ---
    ('''<p style="line-height:1.9"><strong>AI输出质量不取决于你问得多长，而取决于你给没给清楚任务边界</strong></div>''',
     '''<p style="line-height:1.9"><strong>AI输出质量不取决于你问得多长，而取决于你给没给清楚任务边界。</strong>就像给新员工布置任务：你说"做个汇报"，他不知道什么主题、给谁看、用什么数据——最终大概率不能用。但如果你说清楚角色、任务、材料和标准，结果就完全不一样。</p></div>'''),

    # --- SLIDE 17: 案例对比 - add more concrete ---
    ('''<p style="font-size:16px;line-height:1.7">"请你作为政企单位管理汇报助手，根据以下脱敏材料，生成一份安康邮政管理工作汇报框架。要求：<br>1. 语言正式、稳妥<br>2. 结构清晰，适合领导汇报<br>3. 不编造数据<br>4. 不确定内容标注需核实<br>5. 按'总体情况→主要问题→原因分析→下一步措施'输出<br><br><strong>【粘贴脱敏材料】</strong>"</p>''',
     '''<p style="font-size:16px;line-height:1.7">"请你作为<strong>政企单位管理汇报助手</strong>，根据以下脱敏材料，生成一份安康邮政管理工作汇报框架。<br><strong>角色：</strong>政企单位管理汇报助手<br><strong>任务：</strong>生成管理工作汇报框架<br><strong>材料：</strong>（附脱敏后的经营数据和问题素材）<br><strong>标准：</strong>语言正式、结构清晰，适合领导汇报<br><strong>边界：</strong>不编造数据，不确定内容标注需核实<br><strong>输出结构：</strong>总体情况→主要问题→原因分析→下一步措施<br><br>【粘贴脱敏材料】"</p>'''),

    # --- SLIDE 21: 六步提效法 - add philosophy ---
    ('''<div class="idea-banner"><strong>🔑 核心思想：</strong>人机协同——让AI做基础处理，让人做决策把关</div>''',
     '''<div class="idea-banner"><strong>🔑 核心思想：</strong>人机协同——让AI做基础处理，让人做决策把关。六步法的本质是构建从零散信息到管理决策成果的全流程转化通道。每一步都对应用一个关键管理动作，缺一不可。</div>'''),

    # --- SLIDE 22: 脱敏+整理 - expand ---
    ('''<p>• 涉密信息绝对禁止输入AI<br>• 敏感数据先做脱敏处理<br>• 核心经营数据做模糊化处理<br>• 客户隐私信息一律删除后再输入</p>''',
     '''<p>• 涉密信息<strong>绝对禁止</strong>输入AI<br>• 敏感数据先做脱敏处理（替换真实数字、隐藏姓名身份证号）<br>• 核心经营数据做模糊化处理<br>• 客户隐私信息一律删除后再输入<br>• <strong>记住：人能看什么，AI才能查什么</strong></p>'''),

    # --- SLIDE 24: 五步分析法 - add rich analysis example ---
    ('''<div class="idea-banner"><strong>🎯 一份分析，多种用途：</strong>领导汇报版 / 整改清单版 / 基层执行版</div>''',
     '''<div style="background:var(--bg-card);padding:20px 24px;border-radius:8px;border:1px solid var(--border);margin-top:16px">
        <h4 style="color:var(--p);margin-bottom:12px">📊 现场演示：一季度经营数据五步分析</h4>
        <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px;font-size:14px;line-height:1.7">
          <div style="background:var(--bg-alt);padding:12px;border-radius:6px"><strong style="color:var(--p)">①看趋势</strong><br>储蓄余额↑8.2%<br>快递↑12%<br>助农↑15%<br>整体向好</div>
          <div style="background:var(--bg-alt);padding:12px;border-radius:6px"><strong style="color:#c0392b">②找异常</strong><br>投诉率↑2.3%<br>等待时间<br>12→18分钟<br>需重点关注</div>
          <div style="background:var(--bg-alt);padding:12px;border-radius:6px"><strong style="color:var(--accent)">③比结构</strong><br>问题集中在<br>A、B、C三个<br>新员工较多<br>的网点</div>
          <div style="background:var(--bg-alt);padding:12px;border-radius:6px"><strong style="color:var(--accent)">④挖原因</strong><br>新员工实操<br>不熟练，培训<br>后效果未巩固</div>
          <div style="background:var(--bg-alt);padding:12px;border-radius:6px"><strong style="color:var(--p)">⑤提措施</strong><br>短期：专项培训<br>中期：带教机制<br>长期：标准化SOP</div>
        </div>
      </div>
      <div class="idea-banner" style="margin-top:12px"><strong>🎯 一份分析，多种用途：</strong>领导汇报版 / 整改清单版 / 基层执行版</div>'''),

    # --- SLIDE 30: 宣传痛点 - expand ---
    ('''<p class="h2-sub">为什么我们需要改变？（调研显示：76%的网点员工表示"想做宣传但没时间没工具"）</p>''',
     '''<p class="h2-sub">为什么我们需要改变？——会做业务但不会做宣传、想做海报但没人会设计、想做活动但不会写方案和邀约、临时需求多时间总不够用</p>'''),

    # --- SLIDE 31: 轻量化营销 - expand ---
    ('''<p style="font-size:20px;line-height:1.8">把"我想做宣传但没人写、没人设计、没预算"的难题，变成"我一个人也能快速做出一套宣传物料"的新能力。</p>''',
     '''<p style="font-size:20px;line-height:1.8">把<strong>"我想做宣传但没人写、没人设计、没预算"</strong>的难题，变成<strong>"我一个人也能快速做出一套宣传物料"</strong>的新能力。让每一位柜员都能成为宣传的主角。</p>'''),

    # --- SLIDE 34: 豆包万能公式 - expand ---
    ('''<div class="idea-banner"><strong>💡 核心理念：</strong>一份指令，多份产出——不止于长文，更在于高效产出"短平快"文案</div>''',
     '''<div class="idea-banner"><strong>💡 核心理念：</strong>不止于长文，更在于高效产出"短平快"文案。万能公式结构：<strong>明确受众 + 贴合场景 + 突出优势 + 引导行动</strong>。适用于绝大多数线下网点的营销推广需求。</div>
      <div class="trainer-note" style="margin-top:8px"><span class="tn-icon">🎤</span>讲师提示：这个模板今天用得最多，直接投屏让大家扫码保存。强调替换【】中的内容就行，不需要从零写。</div>'''),

    # --- SLIDE 36: 即梦宣传图 - expand ---
    ('''<div class="idea-banner accent-banner" style="margin-top:20px"><strong>🎨 设计核心：</strong>重点不是"艺术感"，而是"信息清晰 + 促进行动"</div>''',
     '''<div style="margin-top:16px;background:var(--bg-card);padding:20px;border-radius:8px;border:1px solid var(--border)">
        <h4 style="color:var(--accent);margin-bottom:8px">🎨 四类海报设计要点</h4>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;font-size:14px;line-height:1.6">
          <div><strong>助农海报：</strong>接地气有共鸣，突出产品卖点与活动信息，打造"看得懂、愿意信、愿意来"</div>
          <div><strong>节气海报：</strong>营造节气氛围，融入邮政元素，传递温暖可信赖的品牌调性</div>
          <div><strong>网点宣传图：</strong>清晰展示网点名称/服务/活动，明确到店引导</div>
          <div><strong>直播预告图：</strong>标注时间主题，突出亮点，指引进入方式</div>
        </div>
      </div>
      <div class="idea-banner accent-banner" style="margin-top:12px"><strong>🎨 设计核心：</strong>重点不是"艺术感"，而是"信息清晰 + 促进行动"</div>'''),

    # --- SLIDE 40: 智能体一句话定义 - expand ---
    ('''<p style="font-size:22px;line-height:2;color:var(--text2)">把某类岗位经验、制度资料、业务流程和工具能力封装起来<br>形成一个<strong style="color:var(--text)">可反复调用的AI工作单元</strong></p>''',
     '''<p style="font-size:22px;line-height:2;color:var(--text2)">把某类岗位经验、制度资料、业务流程和工具能力封装起来<br>形成一个<strong style="color:var(--text)">可反复调用的AI工作单元</strong></p>
      <p style="font-size:16px;color:var(--text2);line-height:1.7;margin-top:8px">可以理解为"不拿工资、24小时在线、能够调用知识和流程的数字化管理助手"，成为邮政业务运转中高效且可靠的数字化协作伙伴。</p>'''),

    # --- SLIDE 41: 三种AI模式 - expand ---
    ('''<div class="idea-banner" style="margin-top:24px"><strong>🎯 价值跃迁：</strong>从AI"被动回答问题"→ 智能体"主动协助完成一整项工作"</div>''',
     '''<div class="idea-banner" style="margin-top:24px"><strong>🎯 价值跃迁：</strong>从AI"被动回答问题"→ 智能体"主动协助完成一整项工作"。问答式AI擅长对话但只写不动，工作流擅长自动化但只传不处，智能体实现感知→分析→决策→执行的全流程闭环。</div>'''),

    # --- SLIDE 42: 旺季调度 - expand ---
    ('''<div class="idea-banner" style="margin-top:20px"><strong>⚡ 价值跨越：</strong>从单一环节提效 → 全流程智能闭环管理</div>''',
     '''<div class="idea-banner" style="margin-top:20px"><strong>⚡ 价值跨越：</strong>从单一环节提效 → 全流程智能闭环管理。智能体实现从风险识别到任务闭环的全流程管理，真正达成"交办-督办-汇报"闭环。</div>'''),

    # --- SLIDE 45: 六大护栏 - expand ---
    ('''<div class="card" style="padding:28px;margin-bottom:20px;text-align:center;background:var(--bg-alt)"><h3 style="color:var(--p)">🛡️ 总原则：人能看什么，智能体才能查什么；人不能做的事，智能体也不能做</h3></div>''',
     '''<div class="card" style="padding:28px;margin-bottom:20px;text-align:center;background:var(--bg-alt)"><h3 style="color:var(--p);margin-bottom:8px">🛡️ 总原则：可控、可审、可追溯</h3><p style="font-size:18px;color:var(--text2)">目的是"让大家敢用、会用、规范用"。人能看什么，智能体才能查什么；人不能做的事，智能体也不能做。</p></div>'''),

    # --- SLIDE 47: 上午回顾 - expand ---
    ('''<div class="idea-banner accent-banner" style="margin-top:20px"><strong>🍜 午餐休息后，下午开始动手实操，把知识变成能力！</strong></div>''',
     '''<div class="idea-banner accent-banner" style="margin-top:20px"><strong>🍜 午餐休息后，下午开始动手实操！</strong>上午建立了认知框架，下午的两个实操任务——公文简报制作 + 宣传物料包制作——将把上午学的五要素提示词法、六步提效法、豆包+即梦组合全部串起来实战。把知识变成能力！</div>'''),

    # --- SLIDE 53: 实操任务一说明 - expand ---
    ('''<p style="line-height:1.9"><strong>📦 提供的素材：</strong>脱敏后的网点反馈文字 + 经营数据截图（模糊处理）+ 会议纪要片段 + 客户投诉摘要</p>''',
     '''<p style="line-height:1.9"><strong>📦 提供的素材：</strong>脱敏后的网点反馈文字 + 经营数据截图（模糊处理）+ 会议纪要片段 + 客户投诉摘要<br><strong>⏱ 总时长：25分钟 | 分组方式：按县区分组，每组4-6人</strong></p>'''),

    # --- SLIDE 60: 实操任务二说明 - expand ---
    ('''<p style="line-height:2"><strong>所需产出（3件）：</strong>① 一张助农/业务宣传海报（即梦）② 一段客户邀约文案（豆包）③ 一条朋友圈宣传文案（豆包）</p>''',
     '''<p style="line-height:2"><strong>所需产出（3件）：</strong>① 一张助农/业务宣传海报（即梦生成）② 一段客户邀约文案（豆包生成）③ 一条朋友圈宣传文案（豆包生成）<br><strong>⏱ 总时长：25分钟 | 工具：豆包（写文案）+ 即梦（做海报）</strong></p>'''),

    # --- SLIDE 68: 课程核心要点回顾 - expand ---
    ('''<div class="page-footer"><span>安康邮政AI培训 · Day1</span><span>68</span></div>''',
     '''<div class="idea-banner" style="margin-top:20px"><strong>✅ 今天你掌握了：</strong>① AI能帮什么、不能帮什么 ② 五要素提示词法让AI听懂你 ③ 六步提效法从素材到公文 ④ 豆包+即梦一个人搞定宣传物料 ⑤ 智能体不是遥不可及——任务督办和物料统一马上能用</div>
      <div class="page-footer"><span>安康邮政AI培训 · Day1</span><span>68</span></div>'''),
]

# Apply all replacements
for old, new in enrichments:
    if old in html:
        html = html.replace(old, new)
    else:
        # Debug
        pass

# ============================================================
# Add trainer notes to more slides
# ============================================================
trainer_notes = {
    3: ('<!-- S3 trainer note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '讲师开场：把全天流程快速过一遍，让学员心里有底。"上午我们搞懂AI能干嘛、怎么指挥它、怎么用它写公文做海报、智能体是什么。下午你们自己动手做一份简报和一套海报，今天学完明天就能用。"</div>'),
    5: ('<!-- S5 divider note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '模块一设计意图：先破后立——让学员放下对AI的"万能幻想"或"恐惧心理"，建立清醒、理性的认知基线。关键两页：AI能力边界（第7页）和四条红线（第10页）。</div>'),
    12: ('<!-- S12 divider note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '模块二是整天的核心基础——五要素法贯穿后面所有场景。用"五指法"帮学员记忆：拇指=角色（最粗）、食指=任务（指方向）、中指=材料（最长）、无名指=标准（定调）、小指=边界（最短但最重要）。</div>'),
    20: ('<!-- S20 divider note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '模块三是上午重点。六步法一定要让学员理解顺序不能乱：先脱敏再输入（安全第一），先豆包整理再DeepSeek润色（合理分工），最后人工复核（人是最终责任主体）。</div>'),
    29: ('<!-- S29 divider note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '模块四最受欢迎——因为最接地气。强调：豆包写"说什么"、即梦画"长什么样"，文图双轨。万能公式四个变量（受众+场景+优势+行动），替换即可用。</div>'),
    39: ('<!-- S39 divider note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '模块五不要讲太深——认知即可。让学员知道智能体不是遥不可及的高科技，而是把知识、流程和工具封装起来的AI工作单元。重点讲两个离县区最近的场景：任务督办和物料统一。</div>'),
    52: ('<!-- S52 divider note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '实操一关键：提前把素材页（第54页）准备好投屏。遇到学员说"我不会"——先让他把第55页的提示词原样复制粘贴试试。大多数人试一次就有信心了。</div>'),
    59: ('<!-- S59 divider note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '实操二最热闹——海报生成出来大家都很兴奋。注意管控时间：明确目标3分钟 + 写文案8分钟 + 做海报8分钟 + 互评5分钟 = 24分钟。强调先回答三个问题再动手。</div>'),
    67: ('<!-- S67 divider note --><div class="trainer-note" style="position:relative;z-index:10"><span class="tn-icon">🎤</span>'
        '最后环节：回顾+行动卡+合影。让每个人写下"我回去第一个要落地的AI场景"。告诉大家群不会解散——30天打卡互相监督。这是培训效果的延续保障。</div>'),
}

def insert_after_page_footer(html, slide_num, note_html):
    """Insert trainer note after the page-footer div of a specific slide"""
    # Find the slide
    marker = f'data-slide="{slide_num}"'
    idx = html.find(marker)
    if idx < 0:
        return html
    # Find the closing div of this slide
    # Look for <!-- ====== S next slide marker
    next_slide = html.find('<!-- ====== S', idx + 1)
    if next_slide < 0:
        return html
    # Find the last </div> before next slide comment
    slide_end = html.rfind('</div>', idx, next_slide)
    if slide_end < 0:
        return html
    
    # Insert note before the slide closing div
    note = '\n      ' + note_html + '\n    '
    return html[:slide_end] + note + html[slide_end:]

for sn, note in trainer_notes.items():
    html = insert_after_page_footer(html, sn, note)

# ============================================================
# Save
# ============================================================
with open('安康邮政AI培训_Day1.html', 'w') as f:
    f.write(html)

print(f"Full enrichment done! Size: {len(html)} chars")
