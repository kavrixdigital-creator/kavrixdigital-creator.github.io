#!/usr/bin/env python3
"""Add selected, silent original commercial previews and social metadata."""
from pathlib import Path
import re
p=Path(__file__).resolve().parents[1]/'index.html'
s=p.read_text()
old='<div class="wrap motion-tile-row" aria-label="Selected short films"><div class="motion-tile"><span>01 / THE TAP</span><strong>An enquiry begins with one interaction.</strong></div><div class="motion-tile"><span>02 / LOCAL SEARCH</span><strong>Make it easier to be found.</strong></div><div class="motion-tile"><span>03 / THE HANDOFF</span><strong>Human control stays in the loop.</strong></div></div>'
assert s.count(old)==1
cards=[]
for title,slug,desc in (
 ('The Tap','the-tap','An enquiry begins with one interaction.'),
 ('Local Search','local-search','Make it easier to be found.'),
 ('The Handoff','the-handoff','Human control stays in the loop.'),
):
 cards.append(f'<article class="short-film"><video controls playsinline preload="none" poster="assets/short-{slug}.webp" aria-label="{title}, silent original Kavrix concept commercial"><source src="assets/short-{slug}.mp4" type="video/mp4">Your browser does not support video playback.</video><div class="short-film-copy"><span>ORIGINAL CONCEPT / SILENT PREVIEW</span><h3>{title}</h3><p>{desc}</p></div></article>')
s=s.replace(old,'<div class="wrap short-film-head"><h3>Selected original shorts</h3><p>Concept films from the Kavrix series. These website previews are silent; no client footage from the restricted commercial is included.</p></div><div class="wrap short-film-grid" aria-label="Selected original short films">'+''.join(cards)+'</div>')
# The floating contact stays visible, so three hero actions remain clear on one row.
hero=s[s.index('<section class="hero wrap">'):s.index('</section>',s.index('<section class="hero wrap">'))]
match=re.search(r'<a class="btn wa"[^>]+> WhatsApp</a>',hero)
assert match
s=s.replace(match.group(0),'',1)
assert s.count('<meta name="twitter:card" content="summary"/>')==1
s=s.replace('<meta name="twitter:card" content="summary"/>','<meta name="twitter:card" content="summary_large_image"/><meta property="og:image" content="https://kavrixdigital-creator.github.io/assets/signature-poster.webp"/><meta property="og:image:width" content="1920"/><meta property="og:image:height" content="1080"/><meta name="twitter:image" content="https://kavrixdigital-creator.github.io/assets/signature-poster.webp"/>')
css='''<style id="signature-shorts">.short-film-head{display:flex;align-items:end;justify-content:space-between;gap:22px;margin:48px auto 18px}.short-film-head h3{font-size:clamp(24px,3vw,36px)}.short-film-head p{max-width:480px;font-size:13px}.short-film-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.short-film{min-width:0;display:grid;grid-template-columns:minmax(100px,42%) 1fr;align-items:center;gap:15px;border:1px solid #31516f;border-radius:13px;background:#0c1b2c;padding:10px}.short-film video{width:100%;aspect-ratio:9/16;object-fit:cover;background:#050910;border-radius:8px}.short-film-copy span{font:10px ui-monospace,monospace;letter-spacing:.08em;color:#80bdff}.short-film h3{font-size:clamp(17px,1.8vw,23px);margin:8px 0}.short-film p{font-size:12px;line-height:1.5}@media(max-width:880px){.short-film-grid{grid-template-columns:1fr 1fr}.short-film-head{align-items:start;flex-direction:column}}@media(max-width:520px){.short-film-grid{grid-template-columns:1fr}.short-film{grid-template-columns:34% 1fr}.short-film-head{margin-top:30px}}</style>'''
assert s.count('</head>')==1
s=s.replace('</head>',css+'</head>')
p.write_text(s)
print('Added three original silent shorts and social image metadata')
