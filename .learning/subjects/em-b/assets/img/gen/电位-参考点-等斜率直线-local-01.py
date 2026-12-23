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


begin(407)
arrow(103,343,103,36,ink)
arrow(90,332,655,332,ink)
label(44,53,'Φ / V',ink,24)
label(659,378,'x / cm',ink,24)
for x,cm in [(103,0),(340,3),(577,6)]:
    label(x,372,cm)
    if cm>0: line(x,332,x,52,faint,2,'7 6')
for delta,c in [(4,teal),(0,blue)]:
    line(103,332-(12+delta)*16,577,332-delta*16,c,5)
    for x,v in [(103,12+delta),(340,6+delta),(577,delta)]:
        y=332-v*16
        disc(x,y,7,c)
        if x==103: label(65,y+7,v,c)
        elif x==577: label(610,y-6,v,c)
        else: label(x+18,y-15,v,c)
    label(827,95 if delta else 151,'右板取 4 V' if delta else '右板取 0 V',c,29,700)
line(676,187,972,187)
label(827,239,'每向右走 1 cm',ink,27)
label(827,287,'电位都下降 2 V',ink,27)
save()
