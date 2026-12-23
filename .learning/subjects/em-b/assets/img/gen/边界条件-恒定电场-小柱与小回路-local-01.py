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

begin(396)
for cx,title in [(253,'小柱的两底'),(747,'回路的两条长边')]:
    label(cx,44,title,ink,29,700)
    box(cx-225,68,225,276,green_bg)
    box(cx,68,225,276,blue_bg)
    label(cx-148,111,'媒质 2',teal,25,700)
    label(cx+148,111,'媒质 1',blue,25,700)
    line(cx,68,cx,344,ink,3,'6 6')
    box(cx-46,116,92,182,'#FFFFFF',ink,3)
    line(cx,116,cx,298,ink,2,'6 6')
    arrow(cx-37,368,cx+37,368,ink)
    label(cx+62,377,'n',ink,25)
for y in [151,261]:
    arrow(146,y,230,y,teal)
    arrow(274,y,358,y,blue)
arrow(207,206,108,206,red)
arrow(299,206,398,206,red)
label(75,214,'−n',red,23,700)
label(432,214,'+n',red,23,700)
label(114,160,'Jₙ',teal,24,700)
label(392,160,'Jₙ',blue,24,700)
arrow(701,154,701,258,red)
arrow(793,258,793,154,red)
arrow(597,258,597,154,teal)
arrow(897,258,897,154,blue)
label(560,215,'Eₜ',teal,25,700)
label(934,215,'Eₜ',blue,25,700)
label(658,215,'−t',red,23,700)
label(836,215,'+t',red,23,700)
save()
