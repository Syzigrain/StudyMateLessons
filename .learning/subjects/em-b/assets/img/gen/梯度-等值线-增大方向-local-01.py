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


begin(500)
from math import sqrt
x,y=92,422
for i in range(1,5):
    r=160*sqrt(i)
    path(f'M{x},{y-r}a{r},{r} 0 0 1 {r},{r}',blue,3)
    label(x+r,464,i,blue,26,600)
arrow(x,y+10,x,54,ink)
arrow(x-10,y,470,y,ink)
label(59,65,'y')
label(488,y+10,'x')
label(62,y+30,'O')
u,v=x+160,y-160
line(u-90,v-90,u+90,v+90,teal,4,'9 6')
path(f'M{u+16},{v-16}l16,16l-16,16',ink)
arrow(u,v,u+141,v-141,red)
disc(u,v,7,ink)
label(u-22,v+28,'P')
line(525,55,525,445)
label(760,101,'P = (1, 1)',ink,32,600)
for a,b,c in [(196,blue,'等值线  1、2、3、4'),(282,teal,'沿切线变化率为零'),(368,red,'梯度指向高值一侧')]:
    if b==red:arrow(573,a,633,a,b)
    else:line(573,a,633,a,b,4,'8 5' if b==teal else 'none')
    label(805,a+9,c,b,25,600)

save()
