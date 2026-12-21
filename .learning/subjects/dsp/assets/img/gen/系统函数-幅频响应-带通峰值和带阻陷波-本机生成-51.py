"""用 Pillow 重绘练习三，图片保存到相邻的 pool 目录。"""
from math import pi, sin, cos, log10, tan
from cmath import exp
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
ink,green,blue,rust,grid = '#122d44','#05665c','#244c9d','#aa4117','#c5d3da'
image = Image.new('RGB',(2000,443*2),'#faf9f5')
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


r=0.8
d=2*cos(0.4*pi)
curves=[
    ('⑨  带通',6,lambda q,a:(1-q*q)/(1-r*d*q+r*r*q*q)),
    ('⑩  带阻',1.4,lambda q,a:(1-d*q+q*q)/(1-r*d*q+r*r*q*q)),
]

text(45,40,'幅频响应  |H|',n=30,a='lm')
text(955,42,'r = 0.8，极点角度 ±0.4π',c=green,n=24,a='rm')
for i,(title,top,func) in enumerate(curves):
    x=82+i%2*495
    y=147+i//2*344
    text(x+183,y-46,title,n=24)
    X=lambda t:x+370*t
    Y=lambda v:y+205-205*v/top
    for u,l in [(0,'0'),(.5,'π/2'),(1,'π')]:
        line([(X(u),y),(X(u),y+205)],grid,1)
        text(X(u),y+231,l)
    for v in [0,top/2,top]:
        line([(x,Y(v)),(x+370,Y(v))],grid,1)
        text(x-12,Y(v),f'{v:g}',a='rm')
    line([(x,y),(x,y+205),(x+370,y+205)],ink,1.7)
    for a,c in [(0,blue if i==0 else green)]:
        pts=[(X(t/750),Y(abs(func(exp(-1j*pi*t/750),a)))) for t in range(751)]
        line(pts,c,3.5)
        for tx,ty in [pts[0],pts[-1]]:
            dot(tx,ty,c)
    if i==1:
        for k in range(13):
            line([(X(.4),y+k*15),(X(.4),y+8+k*15)],rust,1.9)
        dot(X(.4),Y(0),rust)
        line([(X(.4)+7,y+168),(X(.68),y+168)],rust,1.5)
        text(X(.70),y+167,'0.4π',rust,23,'lm')
    text(x+185,y+259,'ω')

out=Path(__file__).resolve().parents[1]/'pool'/(Path(__file__).stem+'.png')
image.resize((1000,443),Image.Resampling.LANCZOS).save(out,optimize=True)
