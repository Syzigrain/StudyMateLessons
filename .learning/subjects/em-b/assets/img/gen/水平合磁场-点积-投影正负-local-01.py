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


def path(d,col=ink,width=3,fill='none'):
    add(f'<path d="{d}" stroke="{col}" stroke-width="{width}" fill="{fill}"/>')

def box(x,y,w,h,col='#E6F0F7',border=blue):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="{border}" stroke-width="3"/>')


begin(336)
for i,(direction,title) in enumerate([('向东','+20 μT'),('向西北','0'),('向西','−20 μT')]):
    x,y=140+333*i,206
    if i:line(333*i,28,333*i,306)
    label(x+27,44,direction,ink,28,600)
    if i!=1:
        line(x-112,y,x+161,y)
        line(x+105,y,x+105,y-105,blue,3,'6 5')
        line(x,y,x+105,y,blue,7)
        path(f'M{x+89},{y}v-16h16',blue,2)
        arrow(x,y+32,x+(90 if not i else -90),y+32,teal)
        label(x+(110 if not i else -110),y+40,'n',teal)
    else:
        arrow(x,y,x-97,y-97,teal)
        label(x-109,y-110,'n',teal)
        path(f'M{x-17},{y-17}l17,-17l17,17',blue,3)
    arrow(x,y,x+105,y-105,red)
    label(x+124,y-105,'B',red)
    disc(x,y,6,ink)
    label(x+27,302,title,blue,30,700)

save()
