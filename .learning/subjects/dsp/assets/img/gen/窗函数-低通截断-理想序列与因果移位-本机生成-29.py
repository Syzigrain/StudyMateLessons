"""用 Pillow 生成本课插图，运行时写到相邻 pool 目录。"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

bg, ink, green, blue, orange, grey = "#fbfaf7","#263538","#176954","#305b92","#ad531a","#b7c4c6"
image = Image.new("RGB", (2000, 1080), bg)
draw = ImageDraw.Draw(image)
font = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"

def line(points, color=ink, w=2):
    draw.line([(2*x,2*y) for x,y in points],fill=color,width=2*w,joint="curve")

def text(x,y,s,color=ink,a="mm",size=23):
    draw.text((2*x,2*y),s,anchor=a,fill=color,font=ImageFont.truetype(font,2*size))

def point(x,y,color):
    draw.ellipse((2*x-11,2*y-11,2*x+11,2*y+11), fill=color)

def save():
    image.resize((1000,540),Image.Resampling.LANCZOS).save(Path(__file__).resolve().parents[1]/"pool"/(Path(__file__).stem+".png"))


def lowpass(k):
    return .4 if k==0 else math.sin(.4*math.pi*k)/(math.pi*k)

text(52,39,"低通理想响应的样点      ωc = 0.4π",ink,"lm",27)
text(948,39,"保留中间 21 点",blue,"rm",24)
x=lambda k:500+23*k
for j in range(2):
    y=lambda z:211+254*j-309*z
    if j==0:
        text(61,110,"⋯",grey)
        text(939,110,"⋯",grey)
        draw.rectangle([2*x(-10.5),2*75,2*x(10.5),2*250],fill="#e5edf7")
    else:
        text(52,304,"右移 10 个样点",green,"lm",27)
        text(948,304,"下标范围  0 ≤ n ≤ 20",ink,"rm",24)
    line([(42,y(0)),(958,y(0))],grey)
    for k in range(-18,19):
        data=lowpass(k)
        c=blue if j==0 else green
        if abs(k)>10:
            if j==1: continue
            c="#89969a"
        if k==0: c=orange
        line([(x(k),y(0)),(x(k),y(data))],c,3)
        point(x(k),y(data),c)
        if k%5==0:text(x(k),y(0)+52,str(k+10*j),ink)
    text(x(1),y(.4),"0.4",orange,"lm")
    text(945,y(0)+52,"k" if j==0 else "n")
save()
