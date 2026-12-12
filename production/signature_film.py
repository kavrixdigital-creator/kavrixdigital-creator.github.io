#!/usr/bin/env python3
"""Original Kavrix signature film. Deterministic, asset-led motion design.

Usage: python production/signature_film.py --format vertical --output /tmp/film.mp4
       python production/signature_film.py --format landscape --output /tmp/reel.mp4
       python production/signature_film.py --format teaser --output /tmp/teaser.mp4

The script needs only Pillow, NumPy, FFmpeg and the assets in ../assets.
It synthesizes original instrumental audio; no stock tracks or third-party footage.
"""
import argparse
import math
import os
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
NAVY = (5, 9, 16)
BLUE = (37, 133, 255)
PALE = (242, 246, 252)
SOFT = (164, 187, 216)
def matching_font(name, fallback):
    try:
        return subprocess.check_output(['fc-match','-f','%{file}',name],text=True).strip() or fallback
    except (OSError,subprocess.CalledProcessError):
        return fallback

INTER = matching_font('Inter:style=Bold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
INTER_REG = matching_font('Inter:style=Regular','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
MONO = matching_font('DM Mono:style=Regular','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')


def font(path, size):
    if not Path(path).exists():
        path = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    return ImageFont.truetype(path, max(10, int(size)))


def smooth(x):
    x = max(0, min(1, x))
    return x*x*(3-2*x)


def fade(t, start, end, exit_start=None, exit_end=None):
    a = smooth((t-start)/(end-start)) if end > start else 1
    if exit_start is not None:
        a *= 1-smooth((t-exit_start)/(exit_end-exit_start))
    return a


def rgba(color, alpha=1):
    return tuple(color)+(int(max(0,min(1,alpha))*255),)


class Film:
    def __init__(self, mode, fps=30, scale=1):
        self.mode=mode
        self.vertical=mode not in ('landscape','hero')
        self.W=int((1080 if self.vertical else 1920)*scale)
        self.H=int((1920 if self.vertical else 1080)*scale)
        self.S=self.W/(1080 if self.vertical else 1920)
        self.fps=fps
        self.duration=8 if mode in ('teaser','hero') else 30
        self.font_b=font(INTER, 85*self.S)
        self.font_m=font(INTER_REG, 34*self.S)
        self.font_s=font(MONO, 22*self.S)
        self.logo=self.load_logo()
        self.captures={k:Image.open(ASSETS/f'{k}-capture.webp').convert('RGB') for k in ('chat','shop','flow')}
        self.portrait=Image.open(ASSETS/'founder-portrait.webp').convert('RGB')
        self.base=self.make_base()

    def load_logo(self):
        im=Image.open(ASSETS/'kavrix-logo.webp').convert('RGB')
        n=min(im.size); im=im.crop(((im.width-n)//2,(im.height-n)//2,(im.width+n)//2,(im.height+n)//2))
        mask=Image.new('L',(n,n));d=ImageDraw.Draw(mask);d.ellipse((int(n*.055),int(n*.055),int(n*.945),int(n*.945)),fill=255)
        im=im.convert('RGBA'); im.putalpha(mask); return im

    def make_base(self):
        w,h=self.W,self.H
        yy,xx=np.mgrid[0:h,0:w]
        glow=np.exp(-(((xx-w*.72)/(w*.63))**2+((yy-h*.32)/(h*.44))**2)*2.4)
        foot=np.exp(-(((xx-w*.18)/(w*.65))**2+((yy-h*.85)/(h*.50))**2)*3)
        arr=np.zeros((h,w,3),dtype=np.uint8)
        arr[:,:,0]=5+glow*4+foot*3
        arr[:,:,1]=9+glow*14+foot*7
        arr[:,:,2]=16+glow*30+foot*17
        return Image.fromarray(arr,'RGB')

    def backdrop(self,t):
        im=self.base.copy().convert('RGBA');d=ImageDraw.Draw(im,'RGBA')
        # A restrained spatial grid and the travelling signal are the film's motif.
        for j in range(8):
            y=int(self.H*(.16+j*.112))
            d.line((0,y,self.W,y),fill=(81,135,196,14),width=max(1,int(self.S)))
        for j in range(9):
            x=int(self.W*(j/8))
            d.line((x,0,x,self.H),fill=(81,135,196,11),width=max(1,int(self.S)))
        pos=(t*.31)%1.5-.25
        x=int(self.W*pos)
        d.line((x-int(30*self.S),0,x+int(40*self.S),self.H),fill=(49,141,255,28),width=max(3,int(22*self.S)))
        d.line((x,0,x+int(70*self.S),self.H),fill=(84,185,255,92),width=max(1,int(2*self.S)))
        return im

    def text(self,im,xy,value,size,color=PALE,alpha=1,weight='bold',anchor=None):
        if alpha<=0:return
        d=ImageDraw.Draw(im,'RGBA')
        p=INTER if weight=='bold' else MONO if weight=='mono' else INTER_REG
        d.text((int(xy[0]),int(xy[1])),value,font=font(p,size*self.S),fill=rgba(color,alpha),anchor=anchor,stroke_width=0)

    def bar(self,im,progress,label,chapter):
        d=ImageDraw.Draw(im,'RGBA');m=int(self.W*.06);y=int(self.H*.94)
        d.line((m,y,self.W-m,y),fill=(102,148,205,65),width=max(1,int(self.S)))
        d.line((m,y,m+int((self.W-2*m)*progress),y),fill=(71,163,255,210),width=max(2,int(3*self.S)))
        self.text(im,(m,y+int(15*self.S)),label,17,SOFT,.78,'mono')
        self.text(im,(self.W-m,y+int(15*self.S)),chapter,17,SOFT,.78,'mono','ra')

    def signal(self,im,t,center=(.5,.5),scale=1):
        d=ImageDraw.Draw(im,'RGBA');x=int(self.W*center[0]);y=int(self.H*center[1]);s=self.S*scale
        radius=int((85+55*math.sin(t*1.7))*s)
        for k in (0,1,2):
            r=radius+k*int(65*s)
            d.ellipse((x-r,y-r,x+r,y+r),outline=(72,159,255,max(15,90-26*k)),width=max(1,int(2*s)))
        d.ellipse((x-int(13*s),y-int(13*s),x+int(13*s),y+int(13*s)),fill=(86,198,255,245))

    def screen(self,im,key,x,y,width,alpha=1,angle=0,scale=1,label='ACTUAL KAVRIX DEMO'):
        if alpha<=.005:return
        source=self.captures[key]
        width=int(width*scale); pad=int(20*self.S);head=int(57*self.S)
        h=int(width*source.height/source.width)
        card=Image.new('RGBA',(width+pad*2,h+head+pad*2),(0,0,0,0))
        d=ImageDraw.Draw(card,'RGBA')
        d.rounded_rectangle((3,3,card.width-4,card.height-4),radius=int(21*self.S),fill=(14,25,42,255),outline=(61,99,146,230),width=max(2,int(2*self.S)))
        d.rounded_rectangle((pad,head,card.width-pad,card.height-pad),radius=int(7*self.S),fill=(5,9,16,255))
        shot=source.resize((width,h),Image.Resampling.LANCZOS)
        card.paste(shot,(pad,head))
        for i,c in enumerate(((98,151,211),(79,123,177),(63,99,143))):
            q=int((27+i*19)*self.S);d.ellipse((q,int(23*self.S),q+int(7*self.S),int(30*self.S)),fill=c)
        d.text((int(105*self.S),int(18*self.S)),label,font=font(MONO,18*self.S),fill=(155,185,215,255))
        if angle:card=card.rotate(angle,resample=Image.Resampling.BICUBIC,expand=True)
        if alpha<1:card.putalpha(card.getchannel('A').point(lambda v:int(v*alpha)))
        pos=(int(x-card.width/2),int(y-card.height/2))
        shadow=Image.new('RGBA',card.size,(0,0,0,0));shadow.putalpha(card.getchannel('A').filter(ImageFilter.GaussianBlur(int(27*self.S))).point(lambda v:int(v*.56)))
        im.alpha_composite(shadow,(pos[0]+int(20*self.S),pos[1]+int(29*self.S)))
        im.alpha_composite(card,pos)

    def founder(self,im,x,y,width,alpha):
        if alpha<=0:return
        im2=self.portrait
        h=int(width*im2.height/im2.width);crop=im2.resize((width,h),Image.Resampling.LANCZOS).convert('RGBA')
        mask=Image.new('L',(width,h));d=ImageDraw.Draw(mask)
        d.ellipse((-int(width*.03),-int(h*.08),int(width*1.03),int(h*1.12)),fill=255)
        crop.putalpha(mask.filter(ImageFilter.GaussianBlur(int(5*self.S))).point(lambda v:int(v*alpha)))
        im.alpha_composite(crop,(int(x-width/2),int(y-h/2)))

    def hook(self,im,t):
        a=fade(t,0,.3,2.7,3); cx=self.W*.5
        self.signal(im,t,(.5,.48),1.7)
        if self.vertical:
            self.text(im,(self.W*.08,self.H*.31),'YOUR BUSINESS',48,SOFT,fade(t,.05,.52,1.15,1.55),'mono')
            self.text(im,(self.W*.08,self.H*.42),'DESERVES',95,PALE,fade(t,.7,1.25,1.95,2.3))
            self.text(im,(self.W*.08,self.H*.52),'MORE.',154,(114,184,255),fade(t,1.35,1.95,2.7,3))
        else:
            self.text(im,(self.W*.09,self.H*.32),'YOUR BUSINESS DESERVES',65,SOFT,fade(t,.05,.65,1.3,1.8),'mono')
            self.text(im,(self.W*.09,self.H*.45),'MORE.',240,(114,184,255),fade(t,1.25,1.95,2.7,3))
        self.bar(im,min(t/30,1),'A KAVRIX ORIGINAL','01 / THE IDEA')

    def design(self,im,t):
        u=t-3; a=fade(t,3,3.6,8.5,9)
        if self.vertical:
            self.text(im,(self.W*.075,self.H*.13),'DESIGNED TO',76,PALE,a)
            self.text(im,(self.W*.075,self.H*.19),'STAND OUT.',98,(107,180,255),a)
            y=self.H*.59+math.sin(u*.9)*self.H*.012
            self.screen(im,'shop',self.W*.52,y,self.W*.74,a,angle=2.5-2.5*smooth(u/4),scale=.9+.09*smooth(u/4))
            self.text(im,(self.W*.09,self.H*.81),'WEBSITES  /  COMMERCE',27,SOFT,a,'mono')
        else:
            self.text(im,(self.W*.075,self.H*.18),'DESIGNED TO',85,PALE,a)
            self.text(im,(self.W*.075,self.H*.30),'STAND OUT.',120,(107,180,255),a)
            self.text(im,(self.W*.08,self.H*.62),'WEBSITES  /  COMMERCE',30,SOFT,a,'mono')
            self.screen(im,'shop',self.W*.72,self.H*.52,self.W*.43,a,angle=3-3*smooth(u/4))
        self.bar(im,t/30,'A KAVRIX ORIGINAL','02 / DESIGN')

    def discover(self,im,t):
        u=t-9;a=fade(t,9,9.4,14.5,15);d=ImageDraw.Draw(im,'RGBA')
        x0=self.W*.075 if self.vertical else self.W*.08
        y0=self.H*.27 if self.vertical else self.H*.29
        self.text(im,(x0,self.H*.12 if self.vertical else self.H*.13),'BUILT TO BE',80,PALE,a)
        self.text(im,(x0,self.H*.18 if self.vertical else self.H*.25),'DISCOVERED.',95,(107,180,255),a)
        barw=self.W*(.84 if self.vertical else .64)
        d.rounded_rectangle((int(x0),int(y0),int(x0+barw),int(y0+self.H*.072)),radius=int(18*self.S),fill=(17,33,54,int(a*255)),outline=(83,135,197,int(a*210)),width=2)
        self.text(im,(x0+int(32*self.S),y0+int(21*self.S)),'kavrix digital',39,PALE,a,'regular')
        ry=y0+self.H*.125
        for i,(k,v) in enumerate((('01','Indexable homepage'),('02','Profile structured data'),('03','Clear canonical URL'))):
            p=fade(u,i*.68,i*.68+.55,5.7,6)
            yy=ry+i*self.H*(.113 if self.vertical else .14)
            d.rounded_rectangle((int(x0),int(yy),int(x0+barw),int(yy+self.H*.09)),radius=int(14*self.S),fill=(16,33,53,int(a*p*225)),outline=(57,104,158,int(a*p*155)),width=2)
            self.text(im,(x0+int(28*self.S),yy+int(15*self.S)),k,29,(71,163,255),a*p,'mono')
            self.text(im,(x0+int(95*self.S),yy+int(12*self.S)),v,34,PALE,a*p,'regular')
        self.text(im,(x0,self.H*.83 if self.vertical else self.H*.88),'VERIFIED SITE SIGNALS  /  NO RANKING CLAIM',21,SOFT,a,'mono')
        self.bar(im,t/30,'A KAVRIX ORIGINAL','03 / VISIBILITY')

    def connect(self,im,t):
        u=t-15;a=fade(t,15,15.5,22.5,23)
        x=self.W*.075 if self.vertical else self.W*.08
        self.text(im,(x,self.H*.12 if self.vertical else self.H*.13),'CONNECTED TO',78,PALE,a)
        self.text(im,(x,self.H*.18 if self.vertical else self.H*.25),'OPPORTUNITY.',94,(107,180,255),a)
        if self.vertical:
            self.screen(im,'chat',self.W*.5,self.H*.52,self.W*.74,fade(u,0,.5,4.05,4.5),angle=-2)
            self.screen(im,'flow',self.W*.5,self.H*.52,self.W*.74,fade(u,3.6,4.15,7.7,8),angle=2)
            self.text(im,(x,self.H*.78),'ENQUIRY  /  HUMAN HANDOVER',26,PALE,a,'mono')
            self.text(im,(x,self.H*.815),'SIMULATED WORKFLOW · NO LIVE MESSAGE',20,SOFT,a,'mono')
        else:
            self.screen(im,'chat',self.W*.60,self.H*.57,self.W*.38,a,angle=-3)
            self.screen(im,'flow',self.W*.83,self.H*.59,self.W*.31,fade(u,3,4,7.7,8),angle=2)
            self.text(im,(x,self.H*.73),'ENQUIRY / HUMAN HANDOVER',30,PALE,a,'mono')
            self.text(im,(x,self.H*.80),'SIMULATED WORKFLOW · NO LIVE MESSAGE',22,SOFT,a,'mono')
        self.bar(im,t/30,'A KAVRIX ORIGINAL','04 / CONNECTION')

    def end(self,im,t):
        u=t-23;a=fade(t,23,23.7,29.4,30)
        d=ImageDraw.Draw(im,'RGBA');cx=self.W*.5;cy=self.H*(.4 if self.vertical else .44)
        r=int((210 if self.vertical else 195)*self.S)
        d.arc((cx-r,cy-r,cx+r,cy+r),-90,-90+int(360*smooth(u/1.2)),fill=(83,170,255,int(a*230)),width=int(4*self.S))
        sz=int((320 if self.vertical else 300)*self.S)
        logo=self.logo.resize((sz,sz),Image.Resampling.LANCZOS)
        if a<1:logo.putalpha(logo.getchannel('A').point(lambda v:int(v*a)))
        im.alpha_composite(logo,(int(cx-sz/2),int(cy-sz/2)))
        if self.vertical:
            self.text(im,(cx,self.H*.60),'BEYOND THE ORDINARY.',62,PALE,fade(u,1.0,1.8,6.3,7),'bold','ma')
            self.text(im,(cx,self.H*.70),'WEBSITES  /  VISIBILITY  /  WORKFLOWS',23,SOFT,fade(u,1.7,2.4,6.2,7),'mono','ma')
            self.text(im,(cx,self.H*.80),'DISCUSS A PROJECT  ↗',36,(115,190,255),fade(u,2.7,3.5,6.4,7),'bold','ma')
            self.text(im,(cx,self.H*.86),'kavrixdigital-creator.github.io',24,PALE,fade(u,2.7,3.5,6.4,7),'mono','ma')
        else:
            self.text(im,(self.W*.08,self.H*.32),'BEYOND THE',82,PALE,fade(u,1,1.8,6.3,7))
            self.text(im,(self.W*.08,self.H*.43),'ORDINARY.',105,(115,190,255),fade(u,1.4,2.2,6.3,7))
            self.text(im,(self.W*.08,self.H*.70),'DISCUSS A PROJECT  ↗',42,PALE,fade(u,2.7,3.5,6.4,7))
            self.text(im,(self.W*.08,self.H*.78),'kavrixdigital-creator.github.io',25,SOFT,fade(u,2.7,3.5,6.4,7),'mono')
        self.bar(im,t/30,'A KAVRIX ORIGINAL','05 / KAVRIX DIGITAL')

    def frame(self,t):
        im=self.backdrop(t)
        if self.mode in ('teaser','hero'):
            # Genuine standalone teaser: opening signal resolves into the logo and CTA.
            if t<3:self.hook(im,t)
            elif t<5:self.design(im,t)
            else:self.end(im,t+18)
        elif t<3:self.hook(im,t)
        elif t<9:self.design(im,t)
        elif t<15:self.discover(im,t)
        elif t<23:self.connect(im,t)
        else:self.end(im,t)
        # One consistent scene change: a narrow accelerating signal wipe.
        times=(3,9,15,23) if self.mode not in ('teaser','hero') else (3,5)
        d=ImageDraw.Draw(im,'RGBA')
        for boundary in times:
            delta=abs(t-boundary)
            if delta<.18:
                opacity=int(180*(1-delta/.18))
                x=int(self.W*(.5+(t-boundary)*4))
                d.polygon([(x-int(28*self.S),0),(x+int(50*self.S),0),(x+int(160*self.S),self.H),(x+int(82*self.S),self.H)],fill=(36,132,255,opacity))
        return im.convert('RGB')


def soundtrack(path,duration):
    """Compose the film's own dark, melodic electronic bed and tactile cues."""
    sr=48000;n=round(duration*sr);t=np.arange(n,dtype=np.float64)/sr
    audio=np.zeros(n,dtype=np.float64)
    # Four-chord arc in C minor; slow filtered pad, a glass motif and pulse.
    roots=[65.406,51.913,77.782,58.270]
    for beat in range(int(duration/2)+1):
        start=beat*2;root=roots[(beat//2)%4]; mask=(t>=start)&(t<min(duration,start+2));tau=t[mask]-start
        env=np.minimum(1,tau/.35)*np.minimum(1,(2-tau)/.5)
        for mult,amp in ((1,.08),(1.5,.035),(2,.024),(3,.013)):
            audio[mask]+=amp*env*np.sin(2*np.pi*root*mult*tau)
    for k in np.arange(0,duration,.6):
        start=int(k*sr);l=min(n-start,int(.4*sr));q=np.arange(l)/sr
        freq=261.626*(2**([0,7,3,10][int(k/.6)%4]/12))
        audio[start:start+l]+=.035*np.exp(-q*11)*np.sin(2*np.pi*freq*q)
    for k in np.arange(0,duration,.75):
        start=int(k*sr);l=min(n-start,int(.23*sr));q=np.arange(l)/sr
        audio[start:start+l]+=.15*np.exp(-q*30)*np.sin(2*np.pi*(68*q+47*q*q))
    rng=np.random.default_rng(41212)
    for k in np.arange(.375,duration,.375):
        start=int(k*sr);l=min(n-start,int(.055*sr));q=np.arange(l)/sr
        audio[start:start+l]+=.018*rng.normal(size=l)*np.exp(-q*85)
    for k in (3,9,15,23):
        if k>=duration:continue
        start=max(0,int((k-.24)*sr));l=min(n-start,int(.46*sr));q=np.arange(l)/sr
        noise=rng.normal(size=l);sm=np.convolve(noise,np.ones(37)/37,mode='same')
        audio[start:start+l]+=.07*sm*np.sin(np.pi*np.minimum(1,q/.46))
    # Gentle master envelope and limiter keep peaks below -3 dBFS.
    audio*=np.minimum(1,t/.35)*np.minimum(1,(duration-t)/.65)
    audio=np.tanh(audio*1.5);audio=audio/max(1,np.max(np.abs(audio))/.68)
    left=np.clip(audio,-1,1)
    right=np.clip(np.roll(audio,13)*.96,-1,1)
    pcm=np.stack((left,right),axis=1)
    with wave.open(str(path),'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((pcm*32767).astype('<i2').tobytes())


def render(args):
    film=Film(args.format,args.fps,args.scale)
    out=Path(args.output).resolve();out.parent.mkdir(parents=True,exist_ok=True)
    count=round(film.duration*film.fps)
    if args.sample:
        for t in (1.8,5.3,12,19,27):
            if t<film.duration: film.frame(t).save(out.parent/f'{args.format}-{t:g}.jpg',quality=89)
        return
    with tempfile.TemporaryDirectory() as tmp:
        audio=Path(tmp)/'score.wav'; soundtrack(audio,film.duration)
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{film.W}x{film.H}', '-framerate',str(film.fps),'-i','pipe:0','-i',str(audio),'-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',str(out)]
        proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        try:
            for n in range(count):
                proc.stdin.write(film.frame(n/film.fps).tobytes())
                if n%150==0:print(f'{args.format}: {n}/{count}',flush=True)
        finally:
            proc.stdin.close()
        if proc.wait():raise RuntimeError(f'ffmpeg exited {proc.returncode}')
    print(f'Created {out} ({out.stat().st_size} bytes)')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--format',choices=['vertical','landscape','teaser','hero'],default='vertical')
    p.add_argument('--output',required=True);p.add_argument('--fps',type=int,default=30)
    p.add_argument('--scale',type=float,default=1);p.add_argument('--sample',action='store_true')
    render(p.parse_args())
