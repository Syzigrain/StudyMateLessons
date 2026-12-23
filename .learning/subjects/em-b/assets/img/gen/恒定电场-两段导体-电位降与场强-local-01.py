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

begin(522)
for x,c,f,t in [(125,teal,green_bg,'媒质 2    σ₂ = 1 S/m'),(500,blue,blue_bg,'媒质 1    σ₁ = 2 S/m')]:
    box(x,78,375,318,f)
    label(x+187,50,t,c,29,700)
arrow(125,409,125,63,ink)
arrow(110,396,934,396,ink)
label(66,71,'Φ / V',ink,24)
label(937,433,'x / cm',ink,23)
for x,t in [(125,0),(500,3),(875,6)]: label(x,433,t)
for y,t in [(108,12),(300,4),(396,0)]: label(87,y+9,t)
line(500,78,500,396,ink,3,'7 7')
line(125,300,500,300,ink,2,'7 7')
line(125,108,500,300,teal,6)
line(500,300,875,396,blue,6)
for x,y in [(125,108),(500,300),(875,396)]: disc(x,y,9,ink)
label(546,274,'4 V',ink,28,700)
label(340,155,'降 8 V',teal,27,700)
label(700,304,'降 4 V',blue,27,700)
label(86,487,'电场',ink,25,700)
arrow(135,478,315,478,teal)
arrow(525,478,615,478,blue)
label(384,487,'E₂',teal,27,700)
label(675,487,'E₁',blue,27,700)
save()
