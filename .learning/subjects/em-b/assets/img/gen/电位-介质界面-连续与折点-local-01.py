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


begin(510)
for x,c,f,t in [(125,teal,'#E1F3F0','媒质 2    ε₂ = ε'),(500,blue,'#E4EEFC','媒质 1    ε₁ = 2ε')]:
    add(f'<rect x="{x}" y="78" width="375" height="334" fill="{f}"/>')
    label(x+187,50,t,c,29,700)
arrow(125,425,125,63,ink)
arrow(110,412,934,412,ink)
label(66,71,'Φ / V',ink,24)
label(936,452,'x / cm',ink,23)
for x,t in [(125,0),(500,3),(875,6)]: label(x,452,t)
for y,t in [(124,12),(316,4),(412,0)]: label(87,y+9,t)
line(500,78,500,412,ink,3,'7 7')
line(125,316,500,316,ink,2,'7 7')
line(125,124,500,316,teal,6)
line(500,316,875,412,blue,6)
for x,y in [(125,124),(500,316),(875,412)]: disc(x,y,9,ink)
label(565,301,'4 V',ink,28,700)
label(340,175,'降 8 V',teal,27,700)
label(720,324,'降 4 V',blue,27,700)
arrow(446,118,590,118,ink)
label(631,127,'n',ink,28,700)
label(500,493,'界面无自由面电荷',ink,25)
save()
