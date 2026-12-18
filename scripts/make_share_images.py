import sys, os
from PIL import Image, ImageDraw, ImageFont
N='/root/cards/npm/'
SER=lambda s: ImageFont.truetype(N+'expo-google-fonts-cormorant-garamond-0.4.1/700Bold/CormorantGaramond_700Bold.ttf',s)
SB=lambda s: ImageFont.truetype(N+'expo-google-fonts-manrope-0.4.3/700Bold/Manrope_700Bold.ttf',s)
SM=lambda s: ImageFont.truetype(N+'expo-google-fonts-manrope-0.4.3/500Medium/Manrope_500Medium.ttf',s)
NAVY=(31,58,95); CREAM=(255,249,238); GRAY=(90,96,112); GLOW=(239,227,204)
import numpy as np
_src=Image.open('/home/claude/bp_professional_blog/assets/images/offer-letter-logo.png').convert('RGB'); _a=np.array(_src).astype(int); _bg=_a[5,5]; _al=np.clip((np.abs(_a-_bg).sum(2)-12)*255/30,0,255).astype(np.uint8); _ys,_xs=np.where(_al>150); logo=Image.fromarray(np.dstack([_a.astype(np.uint8),_al]),'RGBA').crop((_xs.min()-6,_ys.min()-6,_xs.max()+7,_ys.max()+7))
def wrap(d,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def card(path,eyebrow,title,sub,url):
    W,H=1200,627; im=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,12],fill=NAVY)
    # logo panel right
    lh=400; lw=int(lh*logo.width/logo.height); lx=W-lw-60; ly=(H-lh)//2+6
    im.paste(logo.resize((lw,lh),Image.LANCZOS),(lx,ly),logo.resize((lw,lh),Image.LANCZOS))
    L=70; maxw=lx-L-50
    d.text((L,78),eyebrow,font=SB(22),fill=GRAY,spacing=4)
    size=76
    while True:
        f=SER(size); lines=wrap(d,title,f,maxw)
        if len(lines)<=3 or size<=56: break
        size-=4
    y=128
    for ln in lines: d.text((L,y),ln,font=f,fill=NAVY); y+=int(size*1.02)
    y+=18
    for ln in wrap(d,sub,SM(29),maxw)[:3]: d.text((L,y),ln,font=SM(29),fill=GRAY); y+=40
    d.rounded_rectangle([L,H-110,L+d.textlength(url,font=SB(24))+44,H-58],radius=26,fill=NAVY)
    d.text((L+22,H-101),url,font=SB(24),fill=(255,255,255))
    assert y < H-125, (path,y)
    im.save(path,quality=90)
os.makedirs('out',exist_ok=True)
E="THE OFFER LETTER  ·  FREE GUIDES"
card('out/guides.jpg',E,"Free guides from a recruiter’s side of the desk","For job seekers, hiring managers, and recruiters. Step by step, with AI prompts you can copy.","brianpiotrowski.com/guides")
G=[('job-search','Job Search Guide','Find the right openings, use AI the smart way, and reach a real person.'),
   ('networking','Networking Guide','Get a referral instead of sending a cold application.'),
   ('linkedin','LinkedIn Guide','Audit and fix your profile with AI, using your own LinkedIn data.'),
   ('resume','Resume Prep Guide','Turn a list of duties into results that get the interview.'),
   ('interview','Interview Guide','Research, know your numbers, and practice out loud with AI.'),
   ('career-pivot','Career Pivot Guide','Find the skills that travel and the roles that are hiring, with a free tool.'),
   ('ats','ATS Guide','Separate the myths from the facts and get your resume found.')]
for slug,t,s in G: card(f'out/{slug}.jpg',E,t,s,f'brianpiotrowski.com/guides/{slug}')
print('ok')
