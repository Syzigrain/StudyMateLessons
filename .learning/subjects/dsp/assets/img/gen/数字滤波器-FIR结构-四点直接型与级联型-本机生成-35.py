"""用 Pillow 绘制数字滤波器结构，运行后写入相邻的 pool 目录。"""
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

label(500,42,'四点 FIR    ·    D 表示一个单位延时',ink,30)
label(500,105,'直接型    每经过一个 D，样本就早一拍',blue,24)
xx=[170,390,610,830]
label(50,165,'x[n]')
path((88,165),(170,165))
for j,x in enumerate(xx):
    if j:
        path((x-220,165),(x,165))
        box(x-110,165)
        path((x-220,305),(x-19,305))
        add(x,305)
    path((x,165),(x,286 if j else 305),c=teal,arrow=bool(j))
    box(x,225,'× 1' if j<2 else '× 2',78,teal)
    dot(x,165)
path((849,305),(906,305))
label(944,305,'y[n]')
label(500,369,'级联型    前一节的输出 v[n] 送入后一节',blue,24)
label(50,443,'x[n]')
path((88,443),(373,443))
path((140,443),(140,555),(392,555),(392,462),c=teal)
dot(140,443)
box(266,555)
add(392,443)
path((411,443),(831,443))
label(490,413,'v[n]')
path((549,443),(549,555),(850,555),(850,462),c=teal)
dot(549,443)
box(612,555)
box(699,555)
box(791,555,'× 2',76,teal)
add(850,443)
path((869,443),(906,443))
label(944,443,'y[n]')
label(270,611,'v[n] = x[n] + x[n−1]',teal)
label(699,611,'y[n] = v[n] + 2v[n−2]',teal)
save()
