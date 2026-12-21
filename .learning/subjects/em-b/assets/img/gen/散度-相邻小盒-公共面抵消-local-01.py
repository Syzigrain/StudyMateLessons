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


begin(388)
line(500,28,500,358)
for i,x in enumerate([90,590]):
    label(x+160,49,['分别计算','合并计算'][i],ink,28,600)
    box(x,106,320,160)
    if i==0:line(x+160,106,x+160,266,blue,3)
    for j in [0,1,2]:
        a=x+j*160
        label(a,305,'x = '+str(j+1),ink,24)
        if j!=1:
            arrow(a-19*(j+1),186,a+19*(j+1),186,teal)
            label(a+41*(1-j),150,['−1','','+3'][j],teal,26,600)
        elif not i:
            arrow(a-38,186,a+38,186,teal)
            label(a-34,150,'+2',red,26,600)
            label(a+34,150,'−2',red,26,600)
        else:label(a,195,'体积 2',blue,27,600)
    label(x+160,358,['(−1 + 2) + (−2 + 3)','−1 + 3 = 2'][i],ink,29,600)

save()
