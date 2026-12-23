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


begin(417)
label(253,49,'逐次转移电荷',blue,29,700)
label(745,49,'把板间切成薄层',teal,29,700)
line(507,38,507,387)
add('<path d="M91 312 L407 112 V312Z" fill="#C8DCF8"/>')
line(91,112,407,112,faint,2,'6 6')
line(407,112,407,312,faint,2,'6 6')
arrow(91,325,91,77,ink)
arrow(80,312,463,312,ink)
line(91,312,407,112,blue,5)
disc(407,112,7,blue)
label(73,346,'0')
label(49,78,'u / V',ink,22)
label(53,120,'12',blue,24)
line(80,112,90,112,blue,2)
label(407,346,'2.4',blue,24)
label(421,391,'q / nC',ink,23)
label(308,268,'14.4 nJ',blue,28,700)
for i in range(6):
    add(f'<rect x="{573+57*i}" y="113" width="57" height="199" fill="{"#75CCB2" if i==2 else "#D4F0E9"}" stroke="#55AB9D" stroke-width="2"/>')
for x,sign,c in [(567,'+',red),(921,'−',blue)]:
    line(x,97,x,328,c,13)
    for y in (151,221,291): label(x+(-26 if sign=='+' else 26),y,sign,c,30)
for y in (148,211,274): arrow(594,y,890,y,teal)
label(745,380,'每层 1 cm，储能 2.4 nJ',teal,25)
save()
