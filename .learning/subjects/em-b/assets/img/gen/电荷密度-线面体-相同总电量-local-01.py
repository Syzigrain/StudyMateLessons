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


def positive(x,y):
    disc(x,y,9,red)
    line(x-5.5,y,x+5.5,y,'white',2)
    line(x,y-5.5,x,y+5.5,'white',2)

begin(348)
for x in (332,664):
    line(x,26,x,322)
for cx,title,dims,unit in [(166,'线电荷','2 m','长度  2 m'),(498,'面电荷','2 m × 1 m','面积  2 m²'),(832,'体电荷','2 m × 1 m × 0.5 m','体积  1 m³')]:
    label(cx,52,title,ink,30,700)
    label(cx,92,dims,ink,23)
    label(cx,308,unit,teal,26,600)
line(25,184,307,184,blue,5)
for i in range(12):
    positive(34+24*i,184)
box(378,124,240,120)
for row in range(3):
    for col in range(4):
        positive(408+60*col,144+40*row)
x,y=695,150
path('M695,150 l44,-38 h228 l-44,38 Z',blue,2,'#CBE2EE')
path('M923,150 l44,-38 v114 l-44,38 Z',blue,2,'#B6D5E8')
box(x,y,228,114)
line(739,112,739,226,blue,2,'6 5')
line(739,226,967,226,blue,2,'6 5')
line(739,226,695,264,blue,2,'6 5')
for j in range(2):
    for i in range(3):
        x=744+76*i
        y=169+57*j
        line(x,y,x+22,y-19,faint,3)
        positive(x+22,y-19)
        positive(x,y)
save()
