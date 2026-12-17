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


label(500,41,'练习二   ·   哪一端离极点更近？',ink,30)
for y,a,c in [(213,.7,teal),(486,-.8,red)]:
    x,r=223,100
    path((65,y),(400,y))
    trace([(x+r*cos(2*pi*i/200),y+r*sin(2*pi*i/200)) for i in range(201)],ink,3)
    label(x-r-22,y-30,'−1')
    label(x+r+18,y-28,'1')
    p=x+a*r
    for i in (-1,1):trace([(p-9,y-9*i),(p+9,y+9*i)],c,7)
    label(x,y+42,'a = '+str(a),c)
    label(210,y-132,'单位圆与极点',blue)
    path((518,y+85),(918,y+85))
    path((518,y+85),(518,y-108))
    label(713,y-132,'幅度随频率变化',blue)
    label(518,y+108,'0')
    label(904,y+108,'π')
    def f(t):
        return 1/sqrt(1+a*a-2*a*cos(t))
    trace([(518+372*i/200,y+85-35*f(i*pi/200)) for i in range(201)],c)
    for t,x in [(0,543),(pi,872)]:
        label(x,y+53-35*f(t),'%.2f'%f(t),c,21)
label(500,631,'正实极点增强低频，负实极点增强高频。两条曲线使用相同纵向比例。',ink,21)

save()
