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


begin(382)
for k,(title,left,right) in enumerate([
        ('第一类','12 V','0 V'),
        ('第二类','−200 V/m','+200 V/m'),
        ('混合','12 V','+200 V/m')]):
    x=176+k*324
    if k>0: line(x-162,36,x-162,315)
    label(x,51,title,ink,30,700)
    for sign,value in [(-1,left),(1,right)]:
        a=x+sign*87
        c=teal if value.endswith('/m') else blue
        label(x+sign*75,105,value,c,24,700)
        line(a,137,a,298,ink,13)
        if c==teal:
            arrow(a-8*sign,263,a-67*sign,263,c)
            label(a-40*sign,243,'n',c)
        else:
            disc(a,161,10,c,'white',3)
    arrow(x-59,193,x+59,193,red)
    label(x,174,'E',red,24)
disc(250,346,10,blue)
label(317,354,'给电位',blue,24)
arrow(493,346,552,346,teal)
label(680,354,'沿箭头给法向导数',teal,24)
save()
