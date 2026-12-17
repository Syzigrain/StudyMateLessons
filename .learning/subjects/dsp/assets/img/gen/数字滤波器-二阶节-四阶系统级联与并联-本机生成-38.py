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

label(500,42,'四阶系统    ·    两个二阶节如何连接',ink,30)
label(500,91,'每个二阶节内部都用直接 II 型',ink)

def frac(x,y,num,den,c):
    g.rounded_rectangle((2*x-230,2*y-119,2*x+230,2*y+119),radius=24,fill='white',outline=c,width=5)
    path((x-79,y),(x+79,y),c=c,arrow=False)
    label(x,y-29,num,c,24)
    label(x,y+29,den,c,24)

label(500,149,'级联    两节相乘',blue,25)
label(48,236,'x[n]')
path((87,236),(159,236))
path((389,236),(611,236))
label(500,207,'v[n]')
path((841,236),(912,236))
label(950,236,'y[n]')
frac(274,236,'1 + q²','1 − 0.8q²',teal)
frac(726,236,'2 − 3q','1 + 0.8q²',red)
label(500,343,'并联    两节相加',blue,25)
label(48,506,'x[n]')
path((87,506),(182,506))
for y,s,c in [(431,'1 − 0.8q²',teal),(581,'1 + 0.8q²',red)]:
    path((182,506),(182,y),(365,y),c=c)
    path((595,y),(818,y),(818,487 if y==431 else 525),c=c)
    frac(480,y,'2 − 3q',s,c)
    box(701,y,'× 9/8' if y==431 else '× (−1/8)',114,c)
dot(182,506)
add(818,506)
path((837,506),(912,506))
label(950,506,'y[n]')
save()
