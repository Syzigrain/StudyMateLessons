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

begin(404)
for x,colour,caption in [(116,blue,'地磁水平分量'),(443,teal,'导线磁场'),(747,red,'水平合磁场')]:
    arrow(x,45,x+47,45,colour)
    label(x+56+len(caption)*12,53,caption,colour,24,600)
line(500,90,500,380)
for x,sign,desc in [(176,1,'北偏东 45°'), (824,-1,'北偏西 45°')]:
    y,l=294,175
    u,v=x+l*sign,y-l
    add(f'<rect x="{min(x,u)}" y="{v}" width="{l}" height="{l}" fill="#E3EDF7"/>')
    line(x,v,u,v,teal,3,'7 7')
    line(u,v,u,y,blue,3,'7 7')
    arrow(x,y,x,v,blue)
    arrow(x,y,u,y,teal)
    arrow(x,y,u,v,red)
    disc(x,y,5,ink)
    label(x-sign*20,y+20,'P',ink,23,600)
    label(x-sign*55,212,'20 μT',blue,24)
    label((x+u)/2,y+31,'20 μT',teal,24)
    label((x+u)/2,376,desc,red,27,700)
    add(f'<path d="M{x},{y-73} A73,73 0 0 {int(sign>0)} {x+sign*51.62},{y-51.62}" fill="none" stroke="{red}" stroke-width="2"/>')
    label(x+sign*43,y-93,'45°',red,22,600)
save()
