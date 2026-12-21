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


from math import cos,sin,radians
begin(424)
for x in (333,666):
    line(x,27,x,399)
for cx,deg,amt in [(166,0,'2 A'),(499,60,'1 A'),(832,90,'0 A')]:
    label(cx,50,f'θ = {deg}°',ink,29,600)
    y=212
    c,s=cos(radians(deg)),sin(radians(deg))
    line(cx-122*s,y-122*c,cx+122*s,y+122*c,'#BDD1E0',13)
    line(cx-122*s,y-122*c,cx+122*s,y+122*c,ink,3)
    if deg == 0:
        arrow(cx,y-32,cx+100,y-32,blue)
        arrow(cx,y+32,cx+100,y+32,teal)
        label(cx+122,y-24,'n',blue,30,700)
        label(cx+122,y+41,'J',teal,30,700)
    else:
        arrow(cx,y,cx+100*c,y-100*s,blue)
        arrow(cx,y,cx+100,y,teal)
        label(cx+128*c,y-128*s+8,'n',blue,30,700)
        label(cx+112,y+34,'J',teal,30,700)
        if deg==60:
            path(f'M{cx+43},{y} A43 43 0 0 0 {cx+21.5},{y-37.24}',red,3)
            label(cx+54,y-22,'θ',red)
        else:
            path(f'M{cx},{y-21} h21 v21',red,3)
    label(cx,383,f'I = {amt}',ink,29,600)
label(123,223,'截面',ink,23)
save()
