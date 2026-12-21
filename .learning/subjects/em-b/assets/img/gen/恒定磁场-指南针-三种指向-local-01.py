"""生成配套示意图。需要本机 rsvg-convert 及思源黑体。"""
from pathlib import Path
import subprocess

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

def current(x,y,sign):
    disc(x,y,20,'white',ink,3)
    if sign == 1:
        disc(x,y,7,ink)
    elif sign == -1:
        line(x-10,y-10,x+10,y+10,ink,4)
        line(x-10,y+10,x+10,y-10,ink,4)

def save():
    add('</svg>')
    out.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['rsvg-convert','--width','1500','-o',str(out)],input=''.join(parts).encode(),check=True)

begin(396)
for sep in (334,666):
    line(sep,26,sep,370)
for x,sign,title,reading in [
    (168,0,"断电","指北"), (500,1,"电流出纸面","北偏东 45°"), (832,-1,"电流入纸面","北偏西 45°")
]:
    label(x,44,title,ink,28,700)
    current(x,91,sign)
    y = 230
    disc(x,y,92,'white',faint,3)
    add(f'<g transform="translate({x},{y})">')
    for angle in range(0,360,15):
        add(f'<g transform="rotate({angle})">')
        line(0,-91,0,-77 if angle%45==0 else -85,ink if angle%90==0 else faint,3)
        add('</g>')
    add('</g>')
    line(x,y-78,x,y+78,faint,2,'5 5')
    line(x-78,y,x+78,y,faint,2,'5 5')
    label(x+118,y+8,'东',ink,22)
    label(x-118,y+8,'西',ink,22)
    add(f'<g transform="translate({x},{y}) rotate({sign*45})">')
    add(f'<path d="M0,-74 L15,0 H-15Z" fill="{red}"/><path d="M0,74 L15,0 H-15Z" fill="#687D8A"/>')
    add('</g>')
    disc(x,y,7,'white',ink,3)
    label(x+26 if not sign else x+27*sign,y-43 if not sign else y-53,'N',red,23,700)
    label(x,367,reading,red,28,700)
save()
