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

label(500,41,'五点对称 FIR    ·    先相加，再乘共同系数',ink,30)
label(500,97,'h = [1, 2, 3, 2, 1]      D 表示一个单位延时',blue,24)
xs=[108,304,500,696,892]
path((33,195),(108,195))
for i,x in enumerate(xs):
    label(x,152,'x[n]' if i==0 else f'x[n−{i}]')
    if i:
        path((x-196,195),(x,195))
        box(x-98,195)
    dot(x,195)
for j in (0,1):
    a,b,x,y=xs[j],xs[-1-j],(210+410*j),(405-94*j)
    path((a,195),(a,y),(x-19,y),c=teal)
    path((b,195),(b,y),(x+19,y),c=teal)
    add(x,y)
    path((x,y+19),(x,535),(500+(19 if j else -19),535),c=teal)
    box(x,478,f'× {j+1}',80,teal)
path((500,195),(500,516),c=red)
box(500,478,'× 3',80,red)
add(500,535)
path((500,554),(500,598))
label(500,623,'y[n]')
save()
