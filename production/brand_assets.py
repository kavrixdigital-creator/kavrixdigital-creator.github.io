#!/usr/bin/env python3
"""Generate original Kavrix social cover, highlight covers and story cards."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import subprocess

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT.parent/'deliverables'/'social'
OUT.mkdir(parents=True,exist_ok=True)
INTER='/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf'
REG='/usr/share/fonts/truetype/artifacts/inter/Inter_400Regular.ttf'
MONO='/usr/share/fonts/truetype/artifacts/dm-mono/DMMono_400Regular.ttf'
BLUE='#2585ff';WHITE='#f2f6fc';MUTED='#afc3da'

entries=[
 ('About','A FOUNDER-LED STUDIO','Meet Abdullah Khurram.\nWebsites, useful systems\nand creative work.'),
 ('Services','WHAT WE MAKE','Websites and commerce.\nUI prototypes. SEO and QA.\nAutomation and motion.'),
 ('Our Work','WORK WITH CONTEXT','Explore actual site work\nand clearly labelled concepts.\nEach case explains its scope.'),
 ('Demos','TRY THE IDEAS','Business Assistant. Storefront.\nEnquiry handoff.\nSimulated, interactive and free.'),
 ('Motion','DESIGN IN MOTION','Original Kavrix shorts and\na new signature brand film.\nBuilt to show the work.'),
 ('Process','FROM BRIEF TO HANDOFF','Understand the goal.\nPrototype and build.\nTest, refine and hand over.'),
 ('FAQ','THE USEFUL DETAILS','Every scope is agreed first.\nReal integrations are identified.\nNo invented results.'),
 ('Contact','START A CONVERSATION','Tell us your business goal.\nShare your website or idea.\nWe will discuss a useful next step.'),
]

def font(path,size):return ImageFont.truetype(path,size)
def base(size):
 w,h=size;im=Image.new('RGB',size,'#050910');d=ImageDraw.Draw(im)
 for i in range(0,w,120):d.line((i,0,i,h),fill='#102139',width=1)
 for i in range(0,h,120):d.line((0,i,w,i),fill='#102139',width=1)
 for j in range(22):
  x=int(w*(.24+j*.032));d.line((x,0,x+int(w*.33),h),fill='#091b32',width=2)
 d.line((int(w*.8),0,int(w*.47),h),fill=BLUE,width=max(5,int(w*.016)))
 return im

logo=Image.open(ROOT/'assets/kavrix-logo.webp').convert('RGB')

for n,(title,kicker,body) in enumerate(entries,1):
 slug=title.lower().replace(' ','-')
 # 1080x1920 story. Editorial type stays inside the 250px top/bottom UI safe zones.
 im=base((1080,1920));d=ImageDraw.Draw(im)
 d.text((80,280),'KAVRIX DIGITAL  /  '+str(n).zfill(2),font=font(MONO,27),fill=MUTED)
 d.rounded_rectangle((80,375,1000,730),radius=28,fill='#0d2037',outline='#31629b',width=3)
 l=logo.resize((230,230),Image.Resampling.LANCZOS);im.paste(l,(105,440))
 d.text((370,470),'K  /  DIGITAL',font=font(MONO,32),fill='#93b6df')
 d.text((370,530),title.upper(),font=font(INTER,57),fill=WHITE)
 d.text((80,850),kicker,font=font(MONO,28),fill='#85bfff')
 d.multiline_text((80,935),body,font=font(REG,55),fill=WHITE,spacing=26)
 d.line((80,1570,1000,1570),fill='#4b719b',width=2)
 d.text((80,1615),'SEE THE WORK  /  START A PROJECT',font=font(MONO,27),fill=MUTED)
 d.text((80,1700),'kavrixdigital-creator.github.io',font=font(REG,30),fill=WHITE)
 im.save(OUT/f'{n:02d}_{slug}_story.png',optimize=True)
 # Center safe circle, legible at thumbnail size; no third-party marks.
 cover=base((1080,1080));dc=ImageDraw.Draw(cover)
 dc.ellipse((140,140,940,940),fill='#0d2037',outline=BLUE,width=14)
 dc.ellipse((190,190,890,890),outline='#385d88',width=2)
 words=title.upper().split();label='\n'.join(words)
 bbox=dc.multiline_textbbox((0,0),label,font=font(INTER,105 if len(title)<10 else 77),spacing=5,align='center')
 dc.multiline_text(((1080-(bbox[2]-bbox[0]))//2,(1080-(bbox[3]-bbox[1]))//2-15),label,font=font(INTER,105 if len(title)<10 else 77),fill=WHITE,spacing=5,align='center')
 dc.text((540,790),'KAVRIX',font=font(MONO,36),fill='#80bfff',anchor='mm')
 cover.save(OUT/f'{n:02d}_{slug}_highlight.png',optimize=True)

# Film cover and poster are based on actual generated film frames, not fabricated footage.
vertical=ROOT.parent/'deliverables'/'Kavrix_Beyond_The_Ordinary_9x16.mp4'
frame=OUT/'_film_frame.png'
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss','27','-i',str(vertical),'-frames:v','1',str(frame)],check=True)
film=Image.open(frame).convert('RGB')
film.crop((0,285,1080,1635)).save(OUT/'Pinned_01_Flagship_Showreel.png',optimize=True)
frame.unlink()
for name,heading,lines in (
 ('Pinned_02_Our_Services.png','WHAT WE MAKE',['Websites & commerce','SEO & site QA','Useful automation','Motion & content']),
 ('Pinned_03_Projects_And_Demos.png','SEE THE WORK',['Actual portfolio projects','Interactive concept demos','Clear scope and status','Explore before you enquire']),
):
 im=base((1080,1350));d=ImageDraw.Draw(im)
 d.text((75,110),'KAVRIX DIGITAL / SELECTED',font=font(MONO,26),fill=MUTED)
 d.text((75,270),heading,font=font(INTER,67),fill=WHITE)
 d.line((75,390,1005,390),fill=BLUE,width=4)
 for j,line in enumerate(lines):
  y=465+j*155
  d.text((80,y),f'0{j+1}',font=font(MONO,28),fill='#80bfff')
  d.text((155,y-13),line,font=font(REG,44),fill=WHITE)
 d.text((75,1190),'kavrixdigital-creator.github.io',font=font(REG,29),fill=MUTED)
 im.save(OUT/name,optimize=True)
print('Generated',len(list(OUT.glob('*.png'))),'original PNGs',vertical.exists())
