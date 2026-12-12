#!/usr/bin/env python3
"""Final accessible media/contact pass on the signature layer."""
from pathlib import Path
import re
path=Path(__file__).resolve().parents[1]/'index.html'
s=path.read_text()

def one(a,b):
 global s
 assert s.count(a)==1,(a[:70],s.count(a))
 s=s.replace(a,b)

one('<source src="assets/signature-landscape.mp4" type="video/mp4">',
    '<source src="assets/signature-landscape.mp4" type="video/mp4"><track kind="captions" src="assets/signature.en.vtt" srclang="en" label="English captions">')
one('<p class="film-caption">ORIGINAL BRAND FILM <span>REAL DEMO CAPTURES · SIMULATED ENQUIRY</span></p></div>',
    '<p class="film-caption">ORIGINAL BRAND FILM <span>REAL DEMO CAPTURES · SIMULATED ENQUIRY</span></p><details class="film-transcript"><summary>Film transcript and audio description</summary><p>Your business deserves more. A blue signal reveals an actual Kavrix fashion storefront demo. Search interface graphics describe indexable pages, structured data and canonical URLs without claiming rankings. Actual Kavrix assistant and workflow demo captures illustrate a simulated customer enquiry and human handover; no live message is sent. The Kavrix logo resolves with “Beyond the ordinary” and an invitation to discuss a project. An original instrumental score plays throughout.</p></details></div>')
# These former custom outlined telephone marks resemble a protected logo.
# Use the green-and-white name as a contact control without a modified mark.
pattern=r'(<a\b[^>]*class="(?:btn wa|btn primary|wa-float)"[^>]*>)(<svg\b[^>]*>.*?</svg>)'
s,n=re.subn(pattern,r'\1',s,flags=re.S)
assert n==3,n
one('class="wa-float" title="WhatsApp"','class="wa-float" title="WhatsApp"')
one('target="_blank"></a><button class="assistant"',
    'target="_blank"><span>WhatsApp</span></a><button class="assistant"')
one("let seq=0;const reduced=", "let seq=0,dialogTrigger=null;const reduced=")
one("function launch(type){seq++; if(!dlg.open)dlg.showModal();", "function launch(type){seq++;dialogTrigger=document.activeElement; if(!dlg.open)dlg.showModal();")
one("dlg.addEventListener('close',()=>seq++);", "dlg.addEventListener('close',()=>{seq++;if(dialogTrigger?.isConnected)dialogTrigger.focus()});")
one('</style></head>', '''.film-transcript{margin:12px 7px 4px;color:#b5cce6;font-size:12px}.film-transcript summary{cursor:pointer;list-style:revert}.film-transcript p{padding-top:8px;line-height:1.55}.wa-float{width:auto;min-width:100px;height:49px;padding:0 14px;border-radius:28px;font-size:13px;font-weight:750;color:#052711}.wa-float svg{display:none}
</style></head>''')
path.write_text(s)
print('Media and contact refinement',n,'nonstandard marks removed')
