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


begin(374)
line(500,28,500,346)
for x in (0,500):
    label(x+250,52, ['保留厚度','忽略厚度'][x//500],ink,28,600)
    path(f'M{x+42},214 l108,-109 h302 l-108,109 Z',blue,3,'#E6F0F7')
    if x==0:
        box(42,214,302,52,'#D4E8F5')
        path('M344,214 l108,-109 v52 l-108,109 Z',blue,3,'#B6D5E8')
        path('M344,214 l108,-109 v52 l-108,109 Z',red,4,'#FFE2D9')
        line(28,214,28,266,red,3)
        for y in (214,266):
            line(19,y,37,y,red,3)
        label(28,198,'h',red,27,600)
    else:
        line(x+344,214,x+452,105,red,6)
    for k in range(4):
        arrow(x+90+24*k,195-24*k,x+351+24*k,195-24*k,teal)
    label(x+97,135,['J','Jₛ'][x//500],teal,30,700)
    label(x+415,206 if x else 256,'w',red,27,600)
    label(x+250,324,['截面积  wh','横切线长  w'][x//500],ink,27,600)
save()
