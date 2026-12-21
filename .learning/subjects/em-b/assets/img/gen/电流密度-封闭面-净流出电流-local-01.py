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


begin(340)
add(f'<rect x="310" y="48" width="380" height="230" rx="6" fill="#fff" stroke="{ink}" stroke-width="3"/>')
label(500,110,'固定区域',ink,28,700)
for edge,d in [(310,-1),(690,1)]:
    arrow(edge,79,edge+d*100,79,blue)
    label(edge+d*157,87,'外法向',blue,24)
    disc(edge,79,5,blue)
arrow(84,185,378,185,teal)
arrow(622,185,916,185,teal)
label(192,162,'流入 2 mA',teal,28,600)
label(808,162,'流出 5 mA',teal,28,600)
label(190,243,'记为 −2 mA',ink,25)
label(810,243,'记为 +5 mA',ink,25)
label(500,198,'电量减少',red,30,700)
label(500,321,'净流出电流 = 5 mA − 2 mA = 3 mA',ink,26,600)
save()
