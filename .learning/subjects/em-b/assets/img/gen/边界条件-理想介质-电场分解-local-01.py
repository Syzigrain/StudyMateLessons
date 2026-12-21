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
    label(x+28,(y+z)/2+8,'h',ink,25)

begin(476)
panel(0,'电场在界面两侧的方向')
line(250,89,250,389,ink,2,'7 6')
arrow(250,238,370,168,blue)
arrow(130,378,250,238,teal)
label(393,165,'E₁',blue,27,700)
label(98,347,'E₂',teal,27,700)
label(365,113,'介电常数 2ε',blue)
label(377,373,'介电常数 ε',teal)
label(250,452,'上侧的电场更贴近界面')
add('</g>')
panel(1,'把两个矢量移到同一起点')
add('<rect x="12" y="68" width="476" height="340" fill="#EAF2F8"/>')
for y,c,txt in [(191,teal,'E₂'),(261,blue,'E₁')]:
    arrow(120,331,240,y,c)
    line(240,y,352,y,c,2,'5 4')
    label(226,y-16,txt,c,25,700)
line(120,331,370,331,ink,2,'5 4')
arrow(120,331,240,331,ink)
arrow(300,331,300,261,blue)
arrow(352,331,352,191,teal)
label(180,369,'切向相等',ink)
label(376,254,'2',teal,26,700)
label(277,305,'1',blue,26,700)
label(250,123,'竖直箭头表示法向分量',ink,24)
label(250,452,'法向分量之比为 1 ∶ 2')
add('</g>')
save()
