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


begin(412)
line(500,24,500,388)
for i,x in enumerate([90,590]):
    label(x+160,45,['两个小回路','一条外边界'][i],ink,28,600)
    box(x,118,320,160)
    for a,b in ([(x,x+160),(x+160,x+320)] if not i else [(x,x+320)]):
        arrow(a,278,b,278,ink)
        arrow(b,118,a,118,ink)
        label((a+b)/2,98,'+1' if not i else '+2',teal,26,600)
        label((a+b)/2,317,'0',ink,26,600)
    arrow(x,118,x,278,ink)
    arrow(x+320,278,x+320,118,ink)
    label(x-40,208,'−1',ink,26,600)
    label(x+360,208,'+3',ink,26,600)
    if not i:
        a=x+160
        line(a,118,a,278,faint,2,'4 4')
        arrow(a-13,264,a-13,132,red)
        arrow(a+13,132,a+13,264,red)
        label(a-54,208,'+2',red,26,600)
        label(a+54,208,'−2',red,26,600)
    else:
        disc(x+160,180,16,'white',blue,3)
        disc(x+160,180,5,blue)
        label(x+160,240,'法向出纸面',blue,25,600)
    label(x+160,380,['2 + 2 = 4','0 + 3 + 2 − 1 = 4'][i],ink,29,600)

save()
