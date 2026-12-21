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


begin(445)
line(500,20,500,420)

def oval(x,y,w,h,fill,edge,thickness=3):
    add(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{fill}" stroke="{edge}" stroke-width="{thickness}"/>')

for j in [0,1]:
    add(f'<g transform="translate({500*j},0)">')
    label(250,44,'平面 S₁ 切过导线' if not j else '曲面 S₂ 绕过正极板', ink,28,700)
    if j:
        add(f'<path d="M127 78 H298 Q334 78 334 120 V340 Q334 382 298 382 H127" fill="#DFF5F1" stroke="{teal}" stroke-width="3"/>')
        oval(332,230,23,132,'#BCE9E1',teal)
        for h in (117,343):
            line(141,h,316,h,'#65BCAD',2,'7 6')
    oval(127,230,31,152,'none' if j else '#BAEBE1',blue,4)
    line(21,230,246,230,ink,8)
    line(421,230,477,230,ink,8)
    for x,c,fc in [(245,red,'#FFE1D9'),(422,blue,'#DEEAFE')]:
        oval(x,230,22,105,fc,c)
        for y in (170,230,290):
            line(x-9,y,x+9,y,c,3)
            if c==red: line(x,y-9,x,y+9,c,3)
    for h in (170,230,290):
        arrow(278,h,389,h,teal)
    arrow(23,230,81,230,red)
    label(50,211,'I',red,26,700)
    add(f'<path d="M98 186 L86 184 97 208 110 186Z" fill="{blue}"/>')
    label(73,141,'C',blue,28,700)
    label(335,146,'D',teal,25,700)
    if not j: label(130,416,'S₁',teal,26,700)
    else: label(337,416,'S₂',teal,26,700)
    add('</g>')
save()
