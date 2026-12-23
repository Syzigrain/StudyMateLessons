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


def box(x,y,width,height,fill,border='none',thick=2):
    add(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{fill}" stroke="{border}" stroke-width="{thick}"/>')
green_bg, blue_bg = '#E1F3F0','#E4EEFC'

begin(415)
box(130,100,370,218,green_bg)
box(500,100,370,218,blue_bg)
label(315,67,'媒质 2   ·   3 cm',teal,29,700)
label(685,67,'媒质 1   ·   3 cm',blue,29,700)
for y in [100,318]:
    line(130,y,870,y,ink,4)
for x in [130,870]:
    box(x-8,88,16,242,ink)
for x,v in [(66,'12 V'),(932,'0 V')]:
    label(x,220,v,ink,31,700)
line(500,100,500,318,ink,3,'7 6')
for y in [144,209,274]:
    for x in [169,335,535,701]:
        arrow(x,y,x+130,y,teal if x<500 else blue)
for x,t in [(316,'流入'),(684,'流出')]:
    line(x,100,x,318,red,4,'8 5')
    label(x,367,t,red,26,700)
label(500,367,'界面',ink,26)
label(500,32,'侧面绝缘',ink,24)
line(500,46,500,92,ink,2)
save()
