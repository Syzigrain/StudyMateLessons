"""生成配套示意图。需要本机 rsvg-convert 及思源黑体。"""
from pathlib import Path
import subprocess
from math import atan2, degrees

ink = '#19354B'
teal = '#087969'
blue = '#315DAE'
red = '#C93D29'
faint = '#B4C9D1'
out = Path(__file__).resolve().parents[1] / "pool" / (Path(__file__).stem + ".png")
parts = []
add = parts.append

def begin(height):
    add(f'<svg viewBox="0 0 1000 {height}" xmlns="http://www.w3.org/2000/svg" font-family="Source Han Sans CN, sans-serif" text-anchor="middle">')
    add('<rect width="100%" height="100%" rx="16" fill="#F5F9FB"/>')

def label(x,y,text,colour=ink,size=26,weight=500):
    add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{colour}">{text}</text>')

def line(x,y,u,v,colour=faint,weight=2,dash='none'):
    add(f'<path d="M{x},{y} L{u},{v}" stroke="{colour}" stroke-width="{weight}" stroke-dasharray="{dash}" fill="none"/>')

def disc(x,y,r,colour,border='none',weight=2):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{colour}" stroke="{border}" stroke-width="{weight}"/>')

def arrow(x,y,u,v,colour):
    angle = degrees(atan2(v-y,u-x))
    length = ((u-x)**2+(v-y)**2)**0.5
    add(f'<g transform="translate({x},{y}) rotate({angle})" fill="{colour}">')
    add(f'<path d="M0,-3 H{length-17} V-10 L{length},0 L{length-17},10 V3 H0Z"/></g>')

def save():
    add('</svg>')
    out.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['rsvg-convert','--width','1500','-o',str(out)],input=''.join(parts).encode(),check=True)


def path(d,col=ink,width=3,fill='none'):
    add(f'<path d="{d}" stroke="{col}" stroke-width="{width}" fill="{fill}"/>')

def box(x,y,w,h,col='#E6F0F7',border=blue):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="{border}" stroke-width="3"/>')


begin(482)
line(500,20,500,460)
for x,r in [(228,0),(728,1)]:
    y=274
    label(x+22,44,['圆柱侧面','球面'][r],ink,28,600)
    if r:disc(x,y,150,'#E6F0F7',blue,3)
    else:
        box(x-90,94,180,346)
        for v in [94,440]:line(x-88,v,x+88,v,'#E6F0F7',5)
    arrow(x,y+169,x,y-200,ink)
    arrow(x-176,y,x+199,y,ink)
    label(x-24,y-185,'z')
    label(x+212,y+8,'x')
    label(x-21,y+28,'O')
    line(x+90,y-120,x+90,y,ink,2,'6 5')
    line(x,y-120,x+90,y-120,teal,4,'6 4')
    label(x+45,y+32,'3')
    label(x-24,y-111,'4')
    if r:
        line(x,y,x+90,y-120,teal,5)
        label(x+72,y-52,'5',teal)
        arrow(x+90,y-120,x+138,y-184,red)
    else:
        arrow(x+90,y-120,x+170,y-120,red)
        label(x-50,y-141,'Q',teal)
        disc(x,y-120,5,teal)
    disc(x+90,y-120,6,red)
    label(x+139,y-92,'P',red,27,600)

save()
