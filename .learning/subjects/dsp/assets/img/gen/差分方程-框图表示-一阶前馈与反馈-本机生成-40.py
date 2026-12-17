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

label(500,50,'一阶系统    ·    从输出端沿三条支路读回去',ink,30)
label(500,106,'黑点处分支，圆圈内求和，方框内乘系数或延时',ink,23)
label(58,236,'x[n]')
path((99,236),(481,236),c=teal)
box(327,236,'p₀',85,teal)
label(328,180,'当前输入',teal)
add(500,236)
path((519,236),(900,236))
label(940,236,'y[n]')
for x,k,name,c in [(177,'p₁','x[n−1]',teal),(823,'−d₁','y[n−1]',red)]:
    path((x,236),(x,468),c=c)
    box(x,353,'z⁻¹',86)
    label(x,511,name,c)
    dot(x,236)
    left=x<500
    x2=411 if left else 589
    path((x,468),(x2,468),(x2,326),(487 if left else 513,250),c=c)
    box(295 if left else 705,468,k,88,c)
label(500,588,'y[n] = p₀ x[n] + p₁ x[n−1] − d₁ y[n−1]',ink,28)
save()
