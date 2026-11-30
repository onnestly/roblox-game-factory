#!/usr/bin/env python3
"""Render the original, monochrome README diagrams (requires Pillow).
The selected Blueprint header is a separate, unchanged design asset.
No third-party artwork or game screenshots are used in these diagrams.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import os, math

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/media'
OUT.mkdir(parents=True, exist_ok=True)
W, H = 640, 166
INK = (137,137,137,255)
LIGHT = (175,175,175,255)
FONTS = {
    'regular': os.getenv('RGF_README_FONT', 'DejaVuSans.ttf'),
    'medium': os.getenv('RGF_README_BOLD_FONT', 'DejaVuSans-Bold.ttf'),
}

def font(size, weight='regular'):
    return ImageFont.truetype(FONTS[weight], size)

def canvas():
    im = Image.new('RGBA',(W,H),(0,0,0,0)); return im, ImageDraw.Draw(im)

def text(d, xy, s, size=13, weight='regular', color=INK):
    d.text(xy,s,font=font(size,weight),fill=color)

def save(frames, name, durations):
    # GIF transparency is binary; quantize coverage to a transparent/grey palette.
    output=[]
    for frame in frames:
        a=frame.getchannel('A'); g=frame.convert('L')
        p=Image.new('P',frame.size,0)
        p.putpalette([0,0,0,137,137,137,175,175,175]+[0]*759)
        p.putdata([0 if aa<105 else (2 if gg>155 else 1) for aa,gg in zip(a.getdata(),g.getdata())])
        output.append(p)
    output[0].save(OUT/name,save_all=True,append_images=output[1:],duration=durations,loop=0,transparency=0,disposal=2,optimize=False)

def cube(d,x,y):
    pts=[(x,y-8),(x+8,y-3),(x+8,y+7),(x,y+12),(x-8,y+7),(x-8,y-3),(x,y-8)]
    d.line(pts,fill=INK,width=1)
    d.line([(x-8,y-3),(x,y+2),(x+8,y-3)],fill=INK,width=1)
    d.line([(x,y+2),(x,y+12)],fill=INK,width=1)

def dots(d,n,total,x=320,y=154):
    for i in range(total):
        cx=x+(i-(total-1)/2)*13
        d.ellipse((cx-2,y-2,cx+2,y+2),outline=INK,fill=INK if i==n else None)

PAGES=[
    [('Power Training Simulator','Training'),('Clicker Kingdom','Clicker'),('+1 Speed Monkey Escape','Incremental')],
    [('Oldest T Tower Defense','Defense'),('Slime RNG Modded','RNG'),('Kick A Lucky Block','RNG')],
    [('Farm Tycoon','Tycoon'),('Swing Obby For Brainrots','Obby'),('ScooterObby','Obby')],
    [('Build Your Base','Building'),('Animal Hospital','Simulator'),('Candy Tower','Obby')],
]

def library():
    frames=[]
    for i,rows in enumerate(PAGES):
        im,d=canvas()
        text(d,(70,5),'Game library',18)
        text(d,(424,9),'26 local originals',12)
        d.line((70,32,570,32),fill=LIGHT)
        for j,(name,genre) in enumerate(rows):
            yy=43+j*33
            cube(d,82,yy+8)
            text(d,(103,yy),name,14)
            text(d,(446,yy+1),genre,12)
            if j<2: d.line((103,yy+27,570,yy+27),fill=LIGHT)
        dots(d,i,len(PAGES)); frames.append(im)
    save(frames,'template-library.gif',[2300]*len(frames))

def actor(d,x,y,s=1):
    # Abstract block figure, not an actual character or source asset.
    k=lambda v: round(v*s)
    d.rounded_rectangle((x-k(9),y-k(26),x+k(9),y-k(8)),radius=k(2),outline=INK,width=1)
    d.rectangle((x-k(12),y-k(6),x+k(12),y+k(14)),outline=INK)
    d.line((x-k(12),y-k(4),x-k(20),y+k(9)),fill=INK,width=1)
    d.line((x+k(12),y-k(4),x+k(20),y+k(9)),fill=INK,width=1)
    d.line((x-k(6),y+k(14),x-k(6),y+k(25)),fill=INK,width=1)
    d.line((x+k(6),y+k(14),x+k(6),y+k(25)),fill=INK,width=1)

def arrow(d,x,y,xx,yy):
    d.line((x,y,xx,yy),fill=INK,width=1)
    ang=math.atan2(yy-y,xx-x)
    for off in (-.6,.6):
        d.line((xx,yy,xx-7*math.cos(ang+off),yy-7*math.sin(ang+off)),fill=INK,width=1)

VARIANTS=[('01','Adapt a reference','Keep the visual story.','Replace the subject and text.'),('02','Full restyle','Keep the first composition.','Retheme the entire scene.'),('03','Action scene','Example: a defensive encounter.','Choose a distinct dataset layout.'),('04','Rare reveal','Example: reveal a reward.','Choose a second dataset layout.'),('05','Perspective shot','Example: a route or challenge.','Choose a third dataset layout.')]

def thumbnails():
    frames=[]
    for i,(num,title,a,b) in enumerate(VARIANTS):
        im,d=canvas()
        x,y=70,14; ww,hh=224,126
        d.rounded_rectangle((x,y,x+ww,y+hh),radius=3,outline=INK,width=1)
        # Schematic composition sketches. The first pair intentionally shares a layout.
        if i in (0,1):
            d.line((x+1,y+101,x+ww-1,y+101),fill=LIGHT)
            if i==1:
                for tx in (x+16,x+201):
                    d.line((tx,y+101,tx,y+55),fill=LIGHT)
                    d.ellipse((tx-12,y+38,tx+12,y+62),outline=LIGHT)
                d.arc((x+105,y+5,x+195,y+75),180,360,fill=LIGHT)
                for xx in range(x+20,x+210,32): d.line((xx,y+107,xx-5,y+115),fill=LIGHT)
            actor(d,x+50,y+78,.72); actor(d,x+169,y+57,1.55)
            arrow(d,x+77,y+65,x+119,y+50)
            text(d,(x+17,y+14),'1',10); text(d,(x+193,y+12),'999',10)
        elif i==2:
            d.rectangle((x+12,y+83,x+77,y+119),outline=INK)
            actor(d,x+45,y+59,.85)
            for k,(dx,dy) in enumerate([(105,100),(141,100),(179,102),(122,67),(159,70),(199,65)]):
                actor(d,x+dx,y+dy,.38)
            actor(d,x+171,y+29,.75)
            arrow(d,x+69,y+61,x+100,y+72)
        elif i==3:
            cx,cy=x+119,y+62
            d.polygon([(cx,cy-33),(cx+25,cy-11),(cx+17,cy+23),(cx-17,cy+23),(cx-25,cy-11)],outline=INK)
            d.line((cx,cy-33,cx,cy+23),fill=INK)
            for ang in range(0,360,45):
                r=math.radians(ang); d.line((cx+33*math.cos(r),cy+33*math.sin(r),cx+44*math.cos(r),cy+44*math.sin(r)),fill=LIGHT)
            actor(d,x+35,y+93,.66); text(d,(x+165,y+18),'?',20)
        else:
            vp=(x+148,y+31)
            for px in (x+12,x+72,x+143,x+214): d.line((px,y+120,*vp),fill=INK)
            for yy in (y+50,y+67,y+91,y+115):
                t=(yy-vp[1])/(y+120-vp[1]); d.line((vp[0]+(x+12-vp[0])*t,yy,vp[0]+(x+214-vp[0])*t,yy),fill=LIGHT)
            actor(d,x+65,y+95,.65); d.rectangle((x+137,y+21,x+160,y+34),outline=INK)
        text(d,(320,17),f'V{num}',12)
        text(d,(320,39),title,19)
        text(d,(320,77),a,12)
        text(d,(320,96),b,12)
        dots(d,i,5); frames.append(im)
    save(frames,'thumbnail-layouts.gif',[2500]*len(frames))

if __name__=='__main__':
    library(); thumbnails()
