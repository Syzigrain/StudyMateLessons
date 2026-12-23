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


begin(506)
for i in range(7):
    x=110+130*i
    label(x,56,f'{12-2*i} V',teal,28,700)
    if i in [0,6]:
        add(f'<rect x="{x-10}" y="82" width="20" height="300" rx="5" fill="{ink}"/>')
    else:
        line(x,82,x,382,teal,3,'8 6')
    label(x,426,i)
for y in [112,226,352]:
    line(120,y,880,y,blue,4)
    arrow(410,y,444,y,blue)
    arrow(681,y,715,y,blue)
label(146,206,'E',blue,28,700)
for x,y,u,v in [(240,300,240,155),(240,155,760,155),(760,155,760,300),(240,300,760,300)]:
    line(x,y,u,v,red,4)
    arrow(x,y,(x+u)/2,(y+v)/2,red)
for x,y,name in [(240,300,'P'),(760,300,'Q'),(240,155,'A'),(760,155,'B')]:
    disc(x,y,8,red)
    label(x+(-26 if x==240 else 26),y+9,name,red,26,700)
arrow(76,393,938,393,ink)
label(951,426,'x / cm',ink,23)
for x,c,t in [(138,blue,'电场线'),(437,teal,'等位面的截线'),(777,red,'积分路径')]:
    if c==teal: line(x-80,470,x-15,470,c,3,'8 6')
    else: arrow(x-80,470,x-15,470,c)
    label(x+len(t)*12.5,479,t,c,25)
save()
