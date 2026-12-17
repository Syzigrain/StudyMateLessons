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


label(500,35,'练习二   ·   左侧分路，右侧求和',ink,30)
path((99,98),(126,98),(870,98),c=teal)
label(56,98,'x[n]')
box(494,98,'−2.4',132,teal)
add(890,98)
path((909,98),(965,98))
label(949,62,'y[n]')
trace([(126,98),(126,488)],ink)
dot(126,98)
for j,(a,b) in enumerate([('−4.3452','−0.0435'),('−0.5','0.1569'),('0.3452','2.2866')]):
    y=180+154*j
    dot(126,y)
    path((126,y),(257,y))
    add(276,y)
    path((295,y),(870 if j<2 else 890,y),c=teal)
    dot(575,y)
    label(460,y-27,'w'+str(j+1)+'[n]',teal)
    box(735,y,b,140,teal)
    path((575,y),(575,y+91),(276,y+91),(276,y+19),c=red)
    box(575,y+46,'z⁻¹',74,blue)
    box(417,y+91,a,137,red)
    if j<2:add(890,y)
    else:dot(890,y)
    path((890,y-19 if j<2 else y),(890,(98 if j==0 else y-154)+19))
label(500,631,'蓝色为一拍延时，橙色为反馈增益，绿色为输出增益。',ink,22)

save()
