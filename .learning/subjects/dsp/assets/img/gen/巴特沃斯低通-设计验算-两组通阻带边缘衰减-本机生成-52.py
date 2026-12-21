"""用 Pillow 重绘练习三，图片保存到相邻的 pool 目录。"""
from math import pi, sin, cos, log10, tan
from cmath import exp
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
ink,green,blue,rust,grid = '#122d44','#05665c','#244c9d','#aa4117','#c5d3da'
image = Image.new('RGB',(2000,640*2),'#faf9f5')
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


text(40,36,'通带与阻带边缘的衰减量  /  dB',n=30,a='lm')
text(950,39,'橙色横线为阻带要求',rust,23,'rm')
for i,(wp,ws,ap,limit,N,top,title) in enumerate([
    (.5,.75,3,35,5,45,'例一   五阶'),
    (.25,.55,.5,15,3,24,'例二   三阶')]):
    x=76+496*i
    X=lambda u:x+u*377
    Y=lambda v:492-338*v/top
    def loss(t):
        return 10*log10(1+(10**(ap/10)-1)*(tan(t*pi/2)/tan(wp*pi/2))**(2*N))
    text(x+185,97,title,n=27)
    for u in [0,wp,ws,1]:
        line([(X(u),Y(0)),(X(u),Y(top))],grid,1.5)
        text(X(u),525,f'{u:g}')
    for v in [0,limit,top]:
        line([(x,Y(v)),(X(1),Y(v))],grid,1.2)
        text(x-12,Y(v),f'{v:g}',a='rm')
    line([(x,Y(top)),(x,Y(0)),(X(1),Y(0))],ink,1.7)
    line([(X(ws),Y(limit)),(X(1),Y(limit))],rust,4)
    line([(X(k/1200),Y(loss(k/1200))) for k in range(1200) if loss(k/1200)<=top],green,4)
    for w,t in [(wp,f'{ap:g} dB'),(ws,f'{loss(ws):.2f} dB')]:
        dot(X(w),Y(loss(w)),blue,7)
        text(X(w)-10,Y(loss(w))-24,t,blue,23,'rm')
    text(x+188,579,'数字角频率  ω / π',n=23)

out=Path(__file__).resolve().parents[1]/'pool'/(Path(__file__).stem+'.png')
image.resize((1000,640),Image.Resampling.LANCZOS).save(out,optimize=True)
