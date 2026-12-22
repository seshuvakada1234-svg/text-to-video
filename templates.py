"""Deterministic 1080p scene templates. No generated financial values."""
from functools import lru_cache
from math import sin, cos, pi
import re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
GOLD, CREAM, BLUE = "#ffc457", "#fff9ee", "#66bcff"
Y, X = np.mgrid[:H:4, :W:4]
light = np.exp(-((X-1450)**2+(Y-450)**2)/500000)
BASE = Image.fromarray(np.uint8([4,11,24]+light[...,None]*[11,43,95])).resize((W,H))
SHADE = Image.linear_gradient("L").resize((W,H)).point(lambda y: 215*y/255)


@lru_cache(256)
def font(size):
    return ImageFont.load_default(size=size)


def text(d, xy, label, size, color=CREAM, width=1600, anchor="lm"):
    scale = min(1, width/max(1, font(size).getlength(label)))
    d.text(xy, label, fill=color, font=font(max(10,int(scale*size))), anchor=anchor)


def choose(s):
    if re.search(r'[$£₹€][\d,.]+|\d[\d,.]*%', s):
        return "figure"
    if re.search(r'bank|pay|transaction|connect|network|transfer',s,re.I):
        return "network"
    return "orbit"


def draw(row, frame, photo=None):
    p = frame / max(1,row["frames"]-1)
    enter = 1-(1-min(1,frame/18))**3
    im = BASE.copy() if photo is None else Image.composite(BASE,photo,SHADE)
    d = ImageDraw.Draw(im)
    text(d,(104,86),"HOW IT WORKS",32,GOLD)
    text(d,(1816,86),f'{row["index"]:02d}',30,CREAM,anchor="rm")
    d.line((104,136,1816,136),"#587798",2)
    if photo is None:
        x,y = 1410,525
        for j in range(4):
            r = 180+56*j
            a = p*120+j*43
            box = (x-r,y-r,x+r,y+r)
            d.ellipse(box,outline="#284c77",width=2)
            d.arc(box,a,a+85*enter,GOLD if j==3 else BLUE,4)
        if row["style"] == "network":
            points = [(x+300*cos(j*pi/3+p*.4), y+300*sin(j*pi/3+p*.4)) for j in range(6)]
            for j,(a,b) in enumerate(points):
                d.line((x,y,a,b),"#75aee3",3)
                u = (2*p+j/6)%1
                for xx,yy,r in [(a,b,13),(x+(a-x)*u,y+(b-y)*u,8)]:
                    d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=GOLD)
            d.ellipse((x-42,y-42,x+42,y+42),fill=CREAM)
        elif row["style"] == "figure":
            number = re.search(r'[$£₹€][\d,.]+|\d[\d,.]*%',row["text"]).group().rstrip('.,')
            text(d,(x,y),number,round(60+60*enter),GOLD,345,"mm")
        else:
            for j in range(58):
                a = j*pi/29+p
                r = 90+50*(1+sin(4*a+p*6))*enter
                d.line((x+70*cos(a),y+70*sin(a),x+r*cos(a),y+r*sin(a)),GOLD if j%3 else CREAM,5)
    words = row["text"].split()
    step = max(1,round(len(words)/max(1,round(len(words)/8))))
    spoken = (frame-row["lead"])/row["speech"]
    index = min(len(words)-1,int(max(0,spoken)*len(words)))
    start = index//step*step
    group = words[start:start+step]
    n = (len(group)+1)//2
    lines = [group[:n],group[n:]] if len(group)>3 else [group]
    for i,line in enumerate(lines):
        s = " ".join(line)
        text(d,(109+int(40*(1-enter)),(743 if photo else 482)+i*114),s,94,
             GOLD if i==1 else CREAM,1650 if photo else 895)
    d.rectangle((105,949,1815,952),fill="#395473")
    d.rectangle((105,948,105+1710*p,953),fill=GOLD)
    return im
