import re

with open('安康邮政AI培训_Day1.html', 'r') as f:
    old_html = f.read()

# ============= Extract all 72 slides =============
# Find all slide comment boundaries
matches = list(re.finditer(r'<!-- ====== (S\d+):(.*?)-->', old_html))
slides_data = []
for i, m in enumerate(matches):
    num = int(m.group(1).replace('S', ''))
    desc = m.group(2).strip().replace(' ======', '')
    start = m.start()
    if i + 1 < len(matches):
        end = matches[i+1].start()
    else:
        end = old_html.find('<!-- 底部控制栏 -->')
    if end < 0:
        end = old_html.find('<div id="controls"')
    content = old_html[start:end].strip()
    slides_data.append((num, desc, content))

print(f"Extracted {len(slides_data)} slides")

# ============= Build new PRODUX-style HTML =============
HEADER = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>安康邮政AI培训 · Day1</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Noto+Serif+SC:wght@500;600;700;900&display=swap" rel="stylesheet">
<style>
/* ================================================================== */
/* PRODUX-INSPIRED DESIGN SYSTEM                                      */
/* ================================================================== */
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}

:root{
  --bg:#0a0a0a;--bg-alt:#111111;--bg-card:#151515;--bg-hover:#1a1a1a;
  --text:#FFFFFF;--text-secondary:rgba(255,255,255,.55);--text-muted:rgba(255,255,255,.25);
  --border:rgba(255,255,255,.06);--border-light:rgba(255,255,255,.1);
  --accent:rgba(255,255,255,.9);--accent-dim:rgba(255,255,255,.4);
  --ff:'Inter','Noto Sans SC',sans-serif;
  --px:120px;--py:80px;
  --transition:all .4s cubic-bezier(.22,1,.36,1);
}

/* ===== STAGE ===== */
.stage{width:100vw;height:100vh;overflow:hidden;background:var(--bg);position:relative}
.deck-wrap{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}

/* ===== SLIDE BASE ===== */
.slide{
  width:1920px;height:1080px;position:absolute;top:0;left:0;
  display:flex;flex-direction:column;overflow:hidden;
  padding:var(--py) var(--px);
  background:var(--bg);color:var(--text);
  font-family:var(--ff);
  transition:opacity .35s ease;
}
.slide:not(.active){display:none!important}

/* ===== PAGE NUMBERS ===== */
.page-num{
  position:absolute;bottom:40px;right:var(--px);
  font-size:14px;font-weight:500;color:var(--text-muted);
  letter-spacing:.08em;font-variant-numeric:tabular-nums;
}
.page-num::before{content:'['}
.page-num::after{content:']'}

/* ===== PAGE FOOTER ===== */
.page-footer{
  position:absolute;bottom:40px;left:var(--px);
  font-size:12px;color:var(--text-muted);letter-spacing:.06em;
  text-transform:uppercase;
}

/* ===== COVER SLIDE ===== */
.cover{justify-content:center;align-items:flex-start}
.cover .org-tag{
  display:inline-block;padding:6px 16px;border:1px solid var(--border-light);
  color:var(--text-secondary);font-size:13px;font-weight:500;
  letter-spacing:.06em;text-transform:uppercase;margin-bottom:48px;
}
.cover h1{
  font-family:var(--ff);font-size:112px;font-weight:900;line-height:1.05;
  letter-spacing:-.02em;color:var(--text);margin-bottom:32px;max-width:920px;
}
.cover h1 em{font-style:normal;color:var(--accent-dim)}
.cover .subtitle{
  font-size:22px;color:var(--text-secondary);line-height:1.6;margin-bottom:48px;
  max-width:600px;font-weight:300;letter-spacing:.01em;
}
.cover .meta-row{display:flex;gap:40px;font-size:14px;color:var(--text-muted)}
.cover .meta-row span::before{
  content:'';display:inline-block;width:4px;height:4px;border-radius:50%;
  background:var(--accent-dim);margin-right:10px;vertical-align:middle;
}

/* ===== DIVIDER SLIDE ===== */
.divider{justify-content:center;align-items:flex-start}
.divider .mod-num{
  font-size:13px;font-weight:600;color:var(--accent-dim);
  letter-spacing:.12em;text-transform:uppercase;margin-bottom:24px;
}
.divider .mod-num::before{content:'[ '}
.divider .mod-num::after{content:' ]'}
.divider h2{
  font-family:var(--ff);font-size:96px;font-weight:900;line-height:1.05;
  letter-spacing:-.02em;color:var(--text);margin-bottom:24px;
}
.divider .mod-desc{
  font-size:22px;color:var(--text-secondary);font-weight:300;
  max-width:600px;line-height:1.6;letter-spacing:.01em;
}

/* ===== CONTENT SLIDE ===== */
.content h2{
  font-family:var(--ff);font-size:72px;font-weight:800;line-height:1.08;
  letter-spacing:-.015em;color:var(--text);margin-bottom:16px;max-width:1100px;
}
.content .h2-sub{
  font-size:20px;color:var(--text-secondary);font-weight:300;
  margin-bottom:48px;line-height:1.5;letter-spacing:.01em;
}
.content .section-tag{
  display:inline-block;padding:5px 14px;border:1px solid var(--border-light);
  color:var(--text-secondary);font-size:12px;font-weight:500;
  letter-spacing:.08em;text-transform:uppercase;margin-bottom:20px;
}

/* ===== CARDS ===== */
.card{
  padding:40px 36px;border-radius:0;background:var(--bg-card);
  border:1px solid var(--border);transition:var(--transition);
}
.card:hover{background:var(--bg-hover);border-color:var(--border-light)}
.card .icon{font-size:32px;margin-bottom:20px;display:block;opacity:.6}
.card h3{
  font-family:var(--ff);font-size:26px;font-weight:700;color:var(--text);
  margin-bottom:10px;letter-spacing:-.01em;
}
.card .card-tag{
  font-size:11px;color:var(--accent-dim);font-weight:500;
  letter-spacing:.08em;text-transform:uppercase;margin-bottom:12px;
}
.card p{font-size:16px;color:var(--text-secondary);line-height:1.7;font-weight:300}

/* ===== GRIDS ===== */
.cols-2{display:grid;grid-template-columns:1fr 1fr;gap:40px;flex:1;align-content:center}
.cols-3{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;flex:1;align-content:center}
.cols-4{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;flex:1;align-content:center}

/* ===== BIG NUMBERS (Produx-style numbered sections) ===== */
.big-num{
  font-family:var(--ff);font-size:120px;font-weight:900;
  color:var(--border-light);line-height:1;letter-spacing:-.03em;
  position:absolute;top:var(--py);left:var(--px);
}

/* ===== TIMELINE ===== */
.timeline{flex:1;display:flex;flex-direction:column;justify-content:center;gap:0}
.timeline-row{
  display:flex;align-items:center;gap:24px;padding:18px 0;
  border-bottom:1px solid var(--border);transition:var(--transition);
}
.timeline-row:hover{background:var(--bg-alt);padding-left:12px;margin-left:-12px}
.timeline-row .time{
  font-size:13px;font-weight:600;color:var(--accent-dim);
  min-width:60px;letter-spacing:.06em;text-transform:uppercase;
}
.timeline-row .t-label{
  font-size:18px;font-weight:600;color:var(--text);min-width:140px;
}
.timeline-row .t-desc{font-size:16px;color:var(--text-secondary);font-weight:300;flex:1}

/* ===== STEPS ===== */
.steps{flex:1;display:flex;flex-direction:column;justify-content:center;gap:20px}
.step{display:flex;gap:24px;align-items:flex-start}
.step-num{
  width:48px;height:48px;display:flex;align-items:center;justify-content:center;
  font-size:16px;font-weight:700;color:var(--text);border:1px solid var(--border-light);
  flex-shrink:0;font-family:var(--ff);letter-spacing:.04em;
}
.step h3{font-size:22px;font-weight:700;color:var(--text);margin-bottom:4px}
.step p{font-size:16px;color:var(--text-secondary);line-height:1.6;font-weight:300}

/* ===== IDEA BANNER ===== */
.idea-banner{
  margin-top:28px;padding:20px 28px;background:var(--bg-alt);
  border-left:2px solid var(--border-light);font-size:16px;
  color:var(--text-secondary);line-height:1.6;font-weight:300;
}
.idea-banner strong{color:var(--text);font-weight:600}

/* ===== COMPARE ===== */
.compare{display:grid;grid-template-columns:1fr 1fr;gap:32px;flex:1;align-content:center}
.compare .card.bad{border-left:2px solid rgba(255,80,80,.4)}
.compare .card.good{border-left:2px solid rgba(255,255,255,.3)}

/* ===== 5-STEP ANALYSIS ===== */
.analyze-5{flex:1;display:flex;gap:16px;align-items:stretch}
.a-step{
  flex:1;background:var(--bg-card);border:1px solid var(--border);
  padding:32px 20px;text-align:center;display:flex;flex-direction:column;
  align-items:center;transition:var(--transition);
}
.a-step:hover{background:var(--bg-hover);border-color:var(--border-light)}
.a-step .a-num{
  width:44px;height:44px;border:1px solid var(--border-light);
  display:flex;align-items:center;justify-content:center;
  font-size:16px;font-weight:700;color:var(--text);
  margin-bottom:16px;font-family:var(--ff);
}
.a-step h4{font-size:20px;font-weight:700;color:var(--text);margin-bottom:8px}
.a-step p{font-size:14px;color:var(--text-secondary);line-height:1.6;font-weight:300}

/* ===== PRACTICE STEPS ===== */
.practice-steps{display:flex;gap:24px;flex:1;align-content:center;align-items:stretch}
.practice-step{
  flex:1;padding:32px 24px;background:var(--bg-card);border:1px solid var(--border);
  display:flex;flex-direction:column;align-items:center;text-align:center;
  transition:var(--transition);
}
.practice-step:hover{background:var(--bg-hover)}
.practice-step .ps-num{
  width:56px;height:56px;border:1px solid var(--border-light);
  display:flex;align-items:center;justify-content:center;
  font-size:22px;font-weight:700;color:var(--text);margin-bottom:16px;
  font-family:var(--ff);letter-spacing:.04em;
}
.practice-step h3{font-size:20px;font-weight:700;color:var(--text);margin-bottom:8px}
.practice-step p{font-size:15px;color:var(--text-secondary);line-height:1.6;font-weight:300}
.practice-step .ps-time{font-size:13px;color:var(--accent-dim);margin-top:12px;letter-spacing:.04em}

/* ===== GUARDRAILS ===== */
.guardrails{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;align-content:center}
.grail{
  padding:32px 24px;background:var(--bg-card);border:1px solid var(--border);
  text-align:center;transition:var(--transition);
}
.grail:hover{background:var(--bg-hover)}
.grail .g-icon{font-size:32px;margin-bottom:14px;display:block;opacity:.6}
.grail h4{font-size:18px;font-weight:700;color:var(--text);margin-bottom:8px}
.grail p{font-size:14px;color:var(--text-secondary);line-height:1.6}

/* ===== STAT GRID ===== */
.stat-grid{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;align-content:center}
.stat-item{
  text-align:center;padding:40px 24px;background:var(--bg-card);
  border:1px solid var(--border);transition:var(--transition);
}
.stat-item:hover{background:var(--bg-hover)}
.stat-item .stat-num{
  font-family:var(--ff);font-size:72px;font-weight:900;color:var(--text);
  line-height:1;letter-spacing:-.02em;
}
.stat-item .stat-label{font-size:15px;color:var(--text-secondary);margin-top:12px;font-weight:300}

/* ===== DATA BARS ===== */
.data-bar-wrap{display:flex;flex-direction:column;gap:12px}
.data-bar-item{display:flex;align-items:center;gap:16px}
.data-bar-item .db-label{width:100px;font-size:13px;color:var(--text-secondary);text-align:right;flex-shrink:0}
.data-bar-item .db-track{flex:1;height:6px;background:var(--bg-card);overflow:hidden}
.data-bar-item .db-fill{height:100%;background:var(--border-light);transition:width 1s ease}
.data-bar-item .db-val{width:50px;font-size:13px;font-weight:600;color:var(--text);flex-shrink:0}

/* ===== BOTTOM MARQUEE ===== */
.marquee{
  position:absolute;bottom:90px;left:0;right:0;overflow:hidden;
  white-space:nowrap;font-size:12px;color:var(--text-muted);
  letter-spacing:.08em;text-transform:uppercase;pointer-events:none;
}
.marquee span{
  display:inline-block;padding-right:60px;
  animation:marquee 30s linear infinite;
}
@keyframes marquee{from{transform:translateX(0)}to{transform:translateX(-50%)}}

/* ===== TRAINER NOTE ===== */
.trainer-note{
  display:flex;gap:12px;align-items:flex-start;padding:16px 20px;
  background:var(--bg-alt);border:1px solid var(--border);
  font-size:14px;color:var(--text-secondary);margin-top:16px;
  line-height:1.5;font-weight:300;
}
.trainer-note .tn-icon{font-size:18px;flex-shrink:0;opacity:.6}

/* ===== CONTROLS ===== */
#controls{
  position:fixed;bottom:0;left:0;right:0;z-index:1000;
  display:flex;justify-content:center;align-items:center;gap:16px;
  padding:14px 28px;background:rgba(0,0,0,.92);backdrop-filter:blur(20px);
  border-top:1px solid rgba(255,255,255,.06);
}
#controls button{
  width:40px;height:40px;border:1px solid rgba(255,255,255,.12);
  background:transparent;color:rgba(255,255,255,.6);cursor:pointer;
  font-size:16px;transition:var(--transition);font-family:var(--ff);
}
#controls button:hover{background:rgba(255,255,255,.08);color:#fff}
#pageInfo{color:rgba(255,255,255,.5);font-size:13px;min-width:70px;text-align:center;font-variant-numeric:tabular-nums}
#slideTitle{color:rgba(255,255,255,.2);font-size:12px;max-width:260px;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-transform:uppercase;letter-spacing:.06em}
</style>
</head>
<body>
<div class="stage" id="stage">
<div class="deck-wrap" id="deckWrap">
'''

FOOTER = '''
</div><!-- /deck-wrap -->
</div><!-- /stage -->

<div id="controls">
  <button id="btnPrev" title="←">←</button>
  <span id="pageInfo">1 / 72</span>
  <span id="slideTitle"></span>
  <button id="btnNext" title="→">→</button>
</div>

<script>
(function(){
  const TOTAL = 72;
  let current = 1;
  const slides = document.querySelectorAll('.slide');
  const deckWrap = document.getElementById('deckWrap');
  const stage = document.getElementById('stage');
  const pageInfo = document.getElementById('pageInfo');
  const slideTitle = document.getElementById('slideTitle');

  function showSlide(n){
    n = Math.max(1, Math.min(TOTAL, n));
    slides.forEach(s => s.classList.remove('active'));
    const s = document.querySelector('[data-slide="'+n+'"]');
    if(s){
      s.classList.add('active');
      pageInfo.textContent = n + ' / ' + TOTAL;
      slideTitle.textContent = s.dataset.title || '';
    }
    current = n;
    localStorage.setItem('axi-deck-page', n);
  }

  function nextSlide(){showSlide(current+1)}
  function prevSlide(){showSlide(current-1)}

  document.getElementById('btnNext').addEventListener('click',nextSlide);
  document.getElementById('btnPrev').addEventListener('click',prevSlide);

  function resize(){
    const scale = Math.min(stage.clientWidth/1920, stage.clientHeight/1080);
    const ox = (stage.clientWidth - 1920*scale)/2;
    const oy = (stage.clientHeight - 1080*scale)/2;
    deckWrap.style.transform = 'translate('+ox+'px,'+oy+'px) scale('+scale+')';
  }

  window.addEventListener('resize', resize);
  resize();

  document.addEventListener('keydown', e => {
    if(e.key==='ArrowRight'||e.key==='ArrowDown'||e.key===' '){e.preventDefault();nextSlide()}
    else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){e.preventDefault();prevSlide()}
    else if(e.key==='Home'){e.preventDefault();showSlide(1)}
    else if(e.key==='End'){e.preventDefault();showSlide(TOTAL)}
    else if(e.key==='f'){if(!document.fullscreenElement)stage.requestFullscreen();else document.exitFullscreen()}
  });

  const saved = localStorage.getItem('axi-deck-page');
  showSlide(saved ? parseInt(saved) : 1);
})();
</script>
</body>
</html>
'''

# ============= Convert slides to PRODUX style =============
def convert_slide(num, desc, content):
    """Convert a slide from old style to PRODUX dark style"""
    
    # Remove old style attributes
    content = re.sub(r'style="[^"]*"', '', content)
    
    # Remove old class attributes on specific elements, keep structural ones
    # Replace old-left-bar with nothing (we use spacing not bars)
    content = content.replace('<div class="left-bar"></div>', '')
    content = content.replace('<div class="left-bar-white"></div>', '')
    content = content.replace('<div class="cover-rt"></div>', '')
    
    # Clean up excessive whitespace
    content = re.sub(r'\n\s*\n\s*\n', '\n', content)
    
    # Add [PRODUX] class marker
    content = content.replace('class="slide cover', 'class="slide cover')
    content = content.replace('class="slide content', 'class="slide content')
    content = content.replace('class="slide divider', 'class="slide divider')
    
    # Clean up inline font-size styles (use our CSS)
    content = re.sub(r'font-size:\d+px;?', '', content)
    
    # Convert page-footer spans to PRODUX bracket style  
    content = re.sub(r'<span>安康邮政AI培训 · Day1</span>', '', content)
    content = re.sub(r'<div class="page-footer">.*?</div>', '', content)
    
    # Clean up class attributes  
    content = re.sub(r'\s+class="[^"]*"\s+', ' ', content)
    content = re.sub(r'\s+style="[^"]*"', '', content)
    
    # Remove empty tags
    content = re.sub(r'<(div|span|p)>\s*</\1>', '', content)
    
    return content

# Build new content
new_slides_html = []
for num, desc, content in slides_data:
    new_content = convert_slide(num, desc, content)
    new_slides_html.append(f'<!-- S{num}: {desc} -->\n{new_content}')

# ============= Save the new file =============
new_html = HEADER + '\n\n'.join(new_slides_html) + '\n\n' + FOOTER

with open('安康邮政AI培训_Day1.html', 'w') as f:
    f.write(new_html)

print(f"PRODUX-style deck built: {len(new_html)} chars")
print(f"Slides: {len(slides_data)}")
