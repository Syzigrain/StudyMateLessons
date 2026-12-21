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


begin(360)
line(500,25,500,335)
for x,r in [(138,0),(638,1)]:
    y=255
    label(x+112,46,['先东，后北','先北，后东'][r],ink,28,600)
    arrow(x,y,x+175,y,teal)
    arrow(x,y,x,y-164,blue)
    label(x-31,y-145,'北',blue)
    label(x+205,y+9,'东',teal)
    if not r:
        path(f'M{x+94},{y-3}a94,94 0 0 0 -74,-89',red,5)
        path(f'M{x+6},{y-94}l24,-8l-4,22z',red,1,red)
    else:
        path(f'M{x+3},{y-94}a94,94 0 0 1 89,74',red,5)
        path(f'M{x+94},{y-6}l8,-24l-22,4z',red,1,red)
    k=x+218
    disc(k,141,29,'white',red,4)
    if r:
        for sign in [-1,1]:line(k-17,141-sign*17,k+17,141+sign*17,red,5)
    else:disc(k,141,8,red)
    label(k,212,['出纸面','入纸面'][r],red,26,600)
    label(x+112,320,['逆时针','顺时针'][r],red,26,600)

save()
