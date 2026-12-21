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

def current(x,y,sign):
    disc(x,y,20,'white',ink,3)
    if sign == 1:
        disc(x,y,7,ink)
    elif sign == -1:
        line(x-10,y-10,x+10,y+10,ink,4)
        line(x-10,y+10,x+10,y-10,ink,4)

def arrow(x,y,u,v,colour):
    angle = degrees(atan2(v-y,u-x))
    length = ((u-x)**2+(v-y)**2)**0.5
    add(f'<g transform="translate({x},{y}) rotate({angle})" fill="{colour}">')
    add(f'<path d="M0,-3 H{length-17} V-10 L{length},0 L{length-17},10 V3 H0Z"/></g>')

def save():
    add('</svg>')
    out.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['rsvg-convert','--width','1500','-o',str(out)],input=''.join(parts).encode(),check=True)

begin(450)
line(500,25,500,425)
for x,sign,title,field in [(250,1,'出纸面 · 逆时针','向东'),(750,-1,'入纸面 · 顺时针','向西')]:
    label(x,49,title,ink,28,700)
    y,r=224,118
    disc(x,y,r,'white','#8ACFC3',4)
    current(x,y,sign)
    for dx,dy in [(0,1),(-1,0),(1,0),(0,-1)]:
        px,py=x+r*dx,y+r*dy
        arrow(px,py,px+70*sign*dy,py-70*sign*dx,teal)
        disc(px,py,5,ink)
    label(x,y+r+34,'P',ink,23,700)
    label(x,412,'P 处'+field,teal,28,700)
save()
