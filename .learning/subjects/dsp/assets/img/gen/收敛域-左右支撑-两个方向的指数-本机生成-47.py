"""用 Pillow 绘制期末练习题讲解图，运行后写入相邻的 pool 目录。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from math import hypot

ink, teal, blue, red, bg = '#142f44', '#00665b', '#204b99', '#a43c0c', '#fbfaf7'
im = Image.new('RGB', (2000,1320), bg)
g = ImageDraw.Draw(im)

def label(x,y,s,c=ink,n=23):
    font = '/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf'
    if all(ord(ch) < 0x3000 for ch in s):
        font = "/usr/share/fonts/noto/NotoSans-Regular.ttf"
    g.text((2*x,2*y),s,fill=c,font=ImageFont.truetype(font,n*2),anchor='mm')

def path(*pts,c=ink,arrow=True):
    g.line([(2*x,2*y) for x,y in pts],width=5,fill=c)
    if arrow:
        (x0,y0),(x,y)=pts[-2:]
        a,b=(x-x0),(y-y0)
        t=hypot(a,b)
        u,v=a/t,b/t
        g.polygon([(2*x,2*y),(2*x-27*u-12*v,2*y-27*v+12*u),
                   (2*x-27*u+12*v,2*y-27*v-12*u)],fill=c)

def dot(x,y):
    g.ellipse((2*x-10,2*y-10,2*x+10,2*y+10),fill=ink)

def add(x,y):
    g.ellipse((2*x-38,2*y-38,2*x+38,2*y+38),fill='white',outline=ink,width=5)
    label(x,y-2,'+',ink,31)

def box(x,y,s='D',w=58,c=blue):
    g.rounded_rectangle((2*x-w,2*y-43,2*x+w,2*y+43),radius=13,fill='white',outline=c,width=4)
    label(x,y-1,s,c,23)

def save():
    dst=Path(__file__).resolve().parents[1]/'pool'/(Path(__file__).stem+'.png')
    im.resize((1000,660),Image.Resampling.LANCZOS).save(dst)

from math import pi, cos, sin, sqrt

def trace(p,c,width=5):
    g.line([(2*x,2*y) for x,y in p],width=width,fill=c)

def point(x,y,c):
    g.ellipse((2*x-14,2*y-14,2*x+14,2*y+14),fill=c)

def stems(ns,vals,y,dy,step,mid=500):
    positions=[mid+(i-(len(ns)-1)/2)*step for i in range(len(ns))]
    path((positions[0]-60,y),(positions[-1]+70,y))
    label(positions[-1]+85,y,'n')
    for i,v,x in zip(ns,vals,positions):
        col=red if v<0 else teal
        trace([(x,y),(x,y-v*dy)],col,6)
        point(x,y-v*dy,col)
        label(x,y+(24 if v>=0 else -24),str(i),ink,21)
        if v:
            label(x,y-dy*v+(-24 if v>0 else 24),str(round(v,5)),col,21)


label(500,40,'练习二   ·   先看支撑的方向，再看是否衰减',ink,29)
label(500,113,'第 5 页   从 n = 2 开始，向右每走一拍就减半',blue,24)
stems(range(-2,6),[0,0,0,0,.25,.125,.0625,.03125],282,460,110)
label(500,383,'第 9 页   取 α = 2，最右一项在 n = −1，向左衰减',blue,24)
stems(range(-5,3),[-1/32,-1/16,-1/8,-1/4,-1/2,0,0,0],462,225,110)
label(500,631,'两条序列的绝对值都可求和。',ink,22)

save()
