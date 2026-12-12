#!/usr/bin/env python3
"""Apply the signature layer to the recovered PR without replacing working demos."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / 'index.html'
s = path.read_text()


def replace(old, new):
    global s
    assert s.count(old) == 1, (old[:90], s.count(old))
    s = s.replace(old, new)


replace('<a href="#demos">Demos</a><a href="#work">Work</a>',
        '<a href="#demos">Demos</a><a href="#film">Motion</a><a href="#work">Work</a>')
replace('<a class="btn primary" href="#work">View selected work ↗</a><a class="btn" href="#demos">Try live demos ↘</a>',
        '<a class="btn primary" href="#work">Explore my work ↗</a><a class="btn" href="#film">Watch showreel ↗</a><a class="btn" href="#contact">Discuss a project ↗</a>')
start = s.index('<section class="film-section" id="film">')
end = s.index('<section class="section" id="work">', start)
s = s[:start] + '''<section class="film-section" id="film" aria-labelledby="film-title"><div class="wrap signature-film-grid"><div class="signature-film-intro"><div class="eyebrow">01 / Kavrix Motion Studio</div><h2 id="film-title">Beyond the<br><em>ordinary.</em></h2><p>An original 30-second brand film built around real Kavrix demo captures and an illustrated enquiry journey. Simulated workflows are labelled; no customer results or live messaging are claimed.</p><div class="film-links"><a class="btn primary" href="#contact">Discuss a project ↗</a><a class="textlink" href="assets/signature-vertical.mp4" target="_blank" rel="noopener" aria-label="Open the vertical Kavrix signature film">View vertical cut ↗</a></div><div class="film-index">KAVRIX ORIGINAL <span>30 SEC / ORIGINAL SCORE</span></div></div><div class="signature-screen"><video id="signature-film" controls playsinline preload="none" poster="assets/signature-poster.webp" aria-label="Beyond the Ordinary, Kavrix Digital original brand film with animated interfaces and a simulated enquiry journey"><source src="assets/signature-landscape.mp4" type="video/mp4">Your browser does not support video playback. <a href="assets/signature-landscape.mp4">Download the film</a>.</video><p class="film-caption">ORIGINAL BRAND FILM <span>REAL DEMO CAPTURES · SIMULATED ENQUIRY</span></p></div></div><div class="wrap motion-tile-row" aria-label="Selected short films"><div class="motion-tile"><span>01 / THE TAP</span><strong>An enquiry begins with one interaction.</strong></div><div class="motion-tile"><span>02 / LOCAL SEARCH</span><strong>Make it easier to be found.</strong></div><div class="motion-tile"><span>03 / THE HANDOFF</span><strong>Human control stays in the loop.</strong></div></div></section>''' + s[end:]
# The site had an illustrative green outline icon. Use a green contact control with
# a text label; no imitation or recoloured WhatsApp trademark is introduced.
old = '<a aria-label="Contact Kavrix Digital on WhatsApp" class="wa-float"'
replace(old, '<a aria-label="Contact Kavrix Digital on WhatsApp" class="wa-float" title="WhatsApp"')
replace('<footer class="wrap footer"><span>© 2026 Kavrix Digital · Founder portfolio</span><span>Interactive concepts · AI-assisted portrait edit</span></footer>',
        '<footer class="wrap footer"><span>© 2026 Kavrix Digital · Founder portfolio</span><div class="social-links"><a href="https://www.instagram.com/kavrix_digital/" target="_blank" rel="noopener">Instagram ↗</a><a href="https://www.tiktok.com/@kavrixdigital" target="_blank" rel="noopener">TikTok ↗</a><a href="mailto:kavrixdigital@gmail.com">Email ↗</a></div><span>Interactive concepts · AI-assisted portrait edit</span></footer>')
replace("buttons(['Services','Projects','Demos','Get a quote','Contact'])", "buttons(['Services','Projects','Live demos','Watch showreel','Get a quote','Contact'])")
replace("'Demos':['Try the interactive business assistant, storefront and workflow simulations.','#demos','Try demos'],",
        "'Live demos':['Try the interactive business assistant, storefront and workflow simulations.','#demos','Try demos'],'Watch showreel':['Watch the original Kavrix brand film with real demo captures.','#film','Watch film'],")

css = '''<style id="signature-experience">
:root{--bg:#050910;--ink:#f2f6fc;--muted:#b7c6d8;--blue:#2585ff;--panel:#0b1424}
body{background:#050910}.hero{background:radial-gradient(ellipse 50% 70% at 75% 43%,#15345b44,transparent 70%);min-height:660px}.hero-copy{position:relative}.hero-copy:before{content:"01 / A FOUNDER-LED STUDIO";position:absolute;top:20px;left:0;font:10px/1.4 ui-monospace,monospace;letter-spacing:.17em;color:#91accd}.hero h1{font-weight:720}.hero h1 span{color:#78b8ff}.hero-art .portrait{max-width:590px}.hero-art:after{content:"DESIGN / SYSTEMS / MOTION";position:absolute;bottom:6%;right:0;font:10px ui-monospace,monospace;letter-spacing:.16em;color:#acc4df;writing-mode:vertical-rl}.hero .actions{max-width:650px}
.signature-film-grid{display:grid;grid-template-columns:minmax(270px,.8fr) minmax(450px,1.2fr);align-items:center;gap:clamp(24px,5vw,85px)}.film-section{padding:95px 0 55px;background:radial-gradient(circle at 73% 42%,#17427955,transparent 48%),#08101d}.signature-film-intro h2{font-size:clamp(48px,5.3vw,92px);line-height:.98;letter-spacing:-.065em;margin:22px 0}.signature-film-intro em{font-style:normal;color:#80bfff}.signature-film-intro p{font-size:16px;line-height:1.75;max-width:550px}.film-links{display:flex;align-items:center;gap:22px;flex-wrap:wrap;margin:28px 0 50px}.film-index{font:11px ui-monospace,monospace;letter-spacing:.11em;color:#7d9dbd;border-top:1px solid #34506d;padding-top:14px;display:flex;justify-content:space-between;gap:16px}.signature-screen{padding:11px;background:#0a1b30;border:1px solid #4b779f;border-radius:20px;box-shadow:0 36px 90px #000b;transform:perspective(1200px) rotateY(-2deg);transition:transform .4s,border-color .4s}.signature-screen:hover,.signature-screen:focus-within{transform:none;border-color:#89c1ff}.signature-screen video{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:12px;background:#050910}.signature-screen .film-caption{display:flex;justify-content:space-between;gap:15px;margin:11px 8px 2px;font:10px ui-monospace,monospace;letter-spacing:.09em;color:#c0d3ec}.motion-tile-row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:45px}.motion-tile{border-top:1px solid #3a5a7a;padding:16px 0;display:grid;gap:7px}.motion-tile span{font:10px ui-monospace,monospace;letter-spacing:.14em;color:#83bbfc}.motion-tile strong{font-size:15px;font-weight:550;color:#e8f2ff}.wa-float{background:#25d366;color:#fff;border:1px solid #40ed88;box-shadow:0 10px 30px #0008}.wa-float:hover{background:#1ebe59;color:#fff}.social-links{display:flex;gap:20px;flex-wrap:wrap}.social-links a{color:#b8d9ff}.social-links a:hover{text-decoration:underline}.project-art{border-color:#344a66}.project-shot img{filter:saturate(.92)}.service-item summary:hover{background:#112741}
@media(max-width:880px){.signature-film-grid{grid-template-columns:1fr;gap:35px}.signature-screen{transform:none}.film-section{padding:68px 0 45px}.film-links{margin-bottom:26px}}
@media(max-width:520px){.hero{min-height:auto}.hero-copy:before{top:12px}.hero-copy{padding-top:55px}.hero-art:after{right:2%;bottom:3%}.signature-film-intro h2{font-size:clamp(44px,13vw,65px)}.signature-film-intro p{font-size:15px}.motion-tile-row{grid-template-columns:1fr;margin-top:28px}.motion-tile{padding:10px 0}.signature-screen .film-caption{font-size:9px;flex-wrap:wrap}.film-index{font-size:9px}.social-links{gap:10px}.footer{gap:15px}}
@media(prefers-reduced-motion:reduce){.signature-screen{transition:none;transform:none}.hero-art:after{animation:none}}
</style>'''
replace('</head>', css+'</head>')
path.write_text(s)
print('Updated', path, len(s))
