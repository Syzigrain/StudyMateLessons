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

label(500,41,'三点 FIR    ·    反向读图得到转置结构',ink,30)
label(500,101,'原图    上方分支，下方求和',blue,24)
label(58,165,'x[n]')
path((98,165),(210,165))
for row in range(2):
    y=165+299*row
    for j,x in enumerate((210,500,790)):
        if j:
            if row==0:
                path((x-290,y),(x,y))
                path((x-290+(0 if j==1 else 19),y+130),(x-19,y+130))
            else:
                path((x-(19 if j==1 else 0),y),(x-271,y))
                path((x,y+130),(x-290,y+130))
            box(x-145,y,'z⁻¹',78)
        if row==0:
            path((x,y),(x,y+(111 if j else 130)),c=teal,arrow=bool(j))
            dot(x,y)
            if j:
                add(x,y+130)
        else:
            path((x,y+130),(x,y+(19 if j<2 else 0)),c=teal,arrow=j<2)
            dot(x,y+130)
            if j<2:
                add(x,y)
        box(x,y+65,f'× {j+1}',80,teal)
path((809,295),(905,295))
label(943,295,'y[n]')
label(500,377,'转置图    从右下输入，向左上输出',blue,24)
path((905,594),(790,594))
label(943,594,'x[n]')
path((191,464),(98,464))
label(58,464,'y[n]')
save()
