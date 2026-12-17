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

label(500,41,'二阶直接 II 型    ·    一条链保存两个旧值',ink,30)
label(500,94,'左边的和得到当前 w[n]，右边的和得到 y[n]',ink)
label(53,177,'x[n]')
path((94,177),(184,177))
add(203,177)
path((222,177),(785,177),c=teal)
add(804,177)
path((823,177),(904,177))
label(945,177,'y[n]')
for i,y in enumerate((177,352,527)):
    if i:
        path((492,y-175),(492,y),c=blue)
        box(492,y-88,'z⁻¹',78)
        path((492,y),(222 if i==1 else 203,y),c=red,arrow=i==1)
        path((203,y-19 if i==1 else y),(203,196 if i==1 else 371),c=red)
        box(327,y,['','−d₁','−d₂'][i],87,red)
        if i==1:
            add(203,y)
        path((492,y),(785 if i==1 else 804,y),c=teal,arrow=i==1)
        path((804,y if i==2 else y-19),(804,y-156),c=teal)
        if i==1:
            add(804,y)
    dot(492,y)
    label(415 if i else 492,y-34,['w[n]','w[n−1]','w[n−2]'][i],blue)
    box(655,y,['p₀','p₁','p₂'][i],75,teal)
label(323,600,'反馈系数取相反数',red)
label(680,600,'前馈系数保留原符号',teal)
save()
