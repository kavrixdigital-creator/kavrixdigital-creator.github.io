#!/usr/bin/env python3
"""Keep the founder visible sooner on narrow screens without changing desktop."""
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'index.html'
s=p.read_text()
assert s.count('</head>')==1
s=s.replace('</head>','''<style id="signature-mobile-finish">@media(max-width:520px){.hero-copy:before{display:none}.hero-copy{padding-top:44px}.hero .actions{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}.hero .actions .btn{min-width:0;padding:12px 9px;font-size:12px;white-space:nowrap}.hero .actions .primary{grid-column:span 2}.hero-art{height:345px}}</style></head>''')
p.write_text(s)
print('Compact mobile hero CTA grid added')
