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


def panel(j, title, y=238):
    add(f'<g transform="translate({500*j},0)">')
    add(f'<path d="M12 68H488V{y}H12Z" fill="#E6F1FF"/><path d="M12 {y}H488V408H12Z" fill="#E0F4F0"/>')
    line(12,y,488,y,ink,3)
    label(250,44,title,ink,28,700)
    label(69,109,'媒质 1',blue,24)
    label(69,383,'媒质 2',teal,24)

def dimension(x,y,z):
    line(x,y,x,z,ink)
    for b in (y,z): line(x-10,b,x+10,b,ink)
    label(x+28,(y+z)/2-9,'h',ink,25)

begin(476)
def ellipse(y,fill,border):
    add(f'<ellipse cx="245" cy="{y}" rx="115" ry="19" fill="{fill}" stroke="{border}" stroke-width="3"/>')

for j,h in enumerate([76,27]):
    panel(j,['跨过带电界面的小柱','减小高度，底面积不变'][j])
    top,bottom=238-h,238+h
    add(f'<rect x="130" y="{top}" width="230" height="{h*2}" fill="#FFFFFF" fill-opacity="0.75"/>')
    for x in (130,360): line(x,top,x,bottom,ink,3)
    ellipse(bottom,'#B2E8DE',teal)
    ellipse(238,'#FFE9DA',red)
    for x in range(173,327,36):
        line(x-8,238,x+8,238,red,3)
        line(x,230,x,246,red,3)
    ellipse(top,'#CEDFFD',blue)
    label(198,top+8,'A',blue,23,700)
    arrow(245,top,245,top-77,blue)
    arrow(245,bottom,245,bottom+77,teal)
    label(292,top-50,'+n',blue,26,700)
    label(292,bottom+62,'−n',teal,26,700)
    dimension(407,top,bottom)
    label(250,452,['红色截面保留面电荷','侧面积随 h 减小'][j])
    add('</g>')
save()
