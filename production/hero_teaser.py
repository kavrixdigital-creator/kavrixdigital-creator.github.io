#!/usr/bin/env python3
"""Integrate the muted hero teaser after idle on capable desktop connections."""
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'index.html'
s=p.read_text()
a='<div class="hero-art"><div class="orbit"></div><img'
b='<div class="hero-art"><div class="orbit"></div><video class="hero-teaser" muted playsinline loop preload="none" aria-hidden="true" tabindex="-1"></video><img'
assert s.count(a)==1;s=s.replace(a,b)
css='''<style id="hero-teaser-style">.hero-art{isolation:isolate}.hero-teaser{position:absolute;inset:8% 0;width:100%;height:84%;object-fit:cover;opacity:.15;z-index:0;pointer-events:none;mask-image:radial-gradient(ellipse,#000 28%,transparent 75%)}.hero-art .portrait{z-index:1}.hero-art .code,.hero-art .floating{z-index:2}@media(max-width:880px),(prefers-reduced-motion:reduce){.hero-teaser{display:none}}</style>'''
assert s.count('</head>')==1;s=s.replace('</head>',css+'</head>')
script='''<script id="deferred-hero-teaser">addEventListener('load',()=>{const v=document.querySelector('.hero-teaser');if(!v||matchMedia('(max-width:880px), (prefers-reduced-motion:reduce)').matches||navigator.connection?.saveData)return;const start=()=>{if(!v.isConnected)return;v.src='assets/signature-hero.mp4';v.play().catch(()=>{});};if('requestIdleCallback'in window)requestIdleCallback(start,{timeout:3000});else setTimeout(start,1800)},{once:true});</script>'''
assert s.count('</body>')==1;s=s.replace('</body>',script+'</body>')
p.write_text(s)
print('Deferred hero teaser, desktop only with reduced-motion fallback')
