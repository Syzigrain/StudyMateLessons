"""用 Pillow 重绘练习三，图片保存到相邻的 pool 目录。"""
from math import pi, sin, cos, log10, tan
from cmath import exp
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
ink,green,blue,rust,grid = '#122d44','#05665c','#244c9d','#aa4117','#c5d3da'
image = Image.new('RGB',(2000,530*2),'#faf9f5')
draw = ImageDraw.Draw(image)

@lru_cache(None)
def font(size):
    return ImageFont.truetype('/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc',2*size,index=2)

def text(x,y,s,c=ink,n=22,a='mm'):
    draw.text((2*x,2*y),s,fill=c,font=font(n),anchor=a)

def line(points,c=ink,w=2):
    draw.line([(round(2*x),round(2*y)) for x,y in points],fill=c,width=round(2*w),joint='curve')

def dot(x,y,c=ink,r=6):
    draw.ellipse([2*(x-r),2*(y-r),2*(x+r),2*(y+r)], fill=c,outline='#fff',width=2)


text(44,39,'采样率 30 Hz',n=30,a='lm')
for x,c,s in [(334,blue,'原信号  sin(48πt)'),(625,rust,'重建信号  −sin(12πt)')]:
    line([(x,42),(x+40,42)],c,4)
    text(x+52,41,s,c,24,'lm')
X=lambda n:84+84*n
Y=lambda y:267-135*y
for n in range(11):
    line([(X(n),109),(X(n),425)],grid,1)
    text(X(n),449,str(n))
for y in [-1,0,1]:
    line([(X(0),Y(y)),(X(10),Y(y))],ink if y==0 else grid,1.5)
    text(53,Y(y),str(y))
for f,c,w in [(24,blue,3.4),(-6,rust,4.5)]:
    line([(X(i/200),Y(sin(2*pi*f*i/6000))) for i in range(2001)],c,w)
for n in range(11):
    dot(X(n),Y(sin(-2*pi*n/5)),r=8)
text(500,497,'采样下标 n     ·     每个黑点对应时刻 t = n / 30 秒',n=24)

out=Path(__file__).resolve().parents[1]/'pool'/(Path(__file__).stem+'.png')
image.resize((1000,530),Image.Resampling.LANCZOS).save(out,optimize=True)
