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
for j,h in enumerate([77,26]):
    panel(j,['沿矩形顺时针绕行','缩短两侧，长边不变'][j])
    top,bottom=238-h,238+h
    add(f'<rect x="102" y="{top}" width="276" height="{2*h}" fill="white" stroke="{ink}" stroke-width="3"/>')
    line(102,top,378,top,blue,6)
    line(102,bottom,378,bottom,teal,6)
    arrow(207,top,264,top,blue)
    arrow(264,bottom,207,bottom,teal)
    arrow(102,bottom,102,top,ink)
    arrow(378,top,378,bottom,ink)
    label(240,top-18,'长边 L',blue)
    label(240,bottom+43,'长边 L',teal)
    line(102,238,378,238,red,3)
    for x in (150,210,270,330):
        disc(x,238,14,'#FFF5ED',red,3)
        line(x-9,229,x+9,247,red,3)
        line(x+9,229,x-9,247,red,3)
    arrow(55,238,55,152,ink)
    label(55,141,'n',ink,24,700)
    dimension(420,top,bottom)
    label(250,452,['红色叉号表示电流入纸面','面电流穿过的线段仍长 L'][j])
    add('</g>')
save()
