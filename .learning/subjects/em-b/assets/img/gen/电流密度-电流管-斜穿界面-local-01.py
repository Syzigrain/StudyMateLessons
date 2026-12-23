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

begin(562)
box(28,22,472,515,green_bg)
box(500,22,472,515,blue_bg)
label(217,72,'媒质 2    σ₂ = 1 S/m',teal,29,700)
label(790,503,'媒质 1    σ₁ = 2 S/m',blue,29,700)
add('<path d="M176 440L500 278L708 70V154L500 362L176 524Z" fill="#FFFFFF"/>')
for y in [278,362]:
    line(176,y+162,500,y,teal,3)
    line(500,y,708,y-208,blue,3)
line(500,22,500,474,ink,3,'7 6')
arrow(500,320,905,320,ink)
label(935,329,'n',ink,27,700)
arrow(500,320,500,67,ink)
label(532,82,'t',ink,27,700)
line(176,482,300,420,teal,6)
line(700,120,708,112,blue,3)
line(300,420,500,420,red,3,'8 6')
line(500,420,500,320,red,4)
line(700,320,700,120,red,3,'8 6')
arrow(300,420,500,320,teal)
arrow(500,320,700,120,blue)
label(383,470,'2',red,27,700)
label(531,382,'1',red,27,700)
label(600,356,'2',red,27,700)
label(732,228,'2',red,27,700)
label(321,342,'J₂',teal,29,700)
label(559,184,'J₁',blue,29,700)
add(f'<path d="M377 420A77 77 0 0 0 368.87 385.56M577 320A77 77 0 0 0 554.45 265.55" fill="none" stroke="{ink}" stroke-width="3"/>')
label(403,399,'θ₂',ink,22)
label(634,275,'θ₁',ink,25)
disc(500,320,6,ink)
label(212,155,'分量单位   A/m²',ink,24)
label(501,519,'界面',ink,24)
save()
