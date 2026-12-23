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


begin(432)
for x,c,title in [(96,blue,'无自由体电荷'),(585,red,'均匀正自由体电荷')]:
    label(x+156,47,title,c,28,700)
    arrow(x,354,x,81,ink)
    arrow(x-8,341,x+365,341,ink)
    label(x-44,89,'Φ / V',ink,22)
    label(x+357,389,'x / cm',ink,22)
    for j,h in [(0,12),(1,6 if c==blue else 7.5),(2,0)]:
        u,v=x+j*150,341-h*18
        label(u,377,j*3)
        label(x-33,v+8,h)
        if j==1: line(u,341,u,v,faint,2,'6 5')
        if j==1: line(x,v,u,v,faint,2,'6 5')
        disc(u,v,7,c)
    line(x,125,x+300,341,faint,3,'8 7')
    add(f'<path d="M{x} 125 Q{x+150} {233 if c==blue else 179} {x+300} 341" stroke="{c}" stroke-width="5" fill="none"/>')
    label(x+157,413,'每段斜率相同' if c==blue else '向右越来越陡',c,24)
save()
