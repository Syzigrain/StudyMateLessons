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


begin(468)
line(500,22,500,442)
for j in [0,1]:
    add(f'<g transform="translate({500*j},0)">')
    label(250,46,('间隙电通量（nC）','位移电流（mA）')[j],ink,28,700)
    add('<rect x="67" y="90" width="242" height="260" fill="#DFF5F1"/>')
    label(180,81,'充电',teal,23,600)
    label(385,81,'保持电量',ink,23,600)
    for i in (1,2,3):
        x=67+i*121
        line(x,114,x,350,faint,2,'7 6')
        label(x,382,str(i),ink,23)
    line(67,150,455,150,faint,2,'7 6')
    arrow(67,352,67,76,ink)
    arrow(65,350,471,350,ink)
    label(44,158,'3' if j else '6',ink,24)
    label(44,376,'0',ink,23)
    if not j:
        line(67,250,188,250,faint,2,'7 6')
        label(44,258,'3',ink,24)
        line(67,350,309,150,teal,7)
        line(309,150,450,150,teal,7)
        disc(188,250,7,teal)
        disc(309,150,7,teal)
    else:
        line(67,150,309,150,red,7)
        line(309,350,450,350,red,7)
        line(309,157,309,343,red,2,'6 6')
        for y in (150,350):
            disc(309,y,6,'white',red,3)
    label(250,431,'时间（μs）',ink,25)
    add('</g>')
save()
