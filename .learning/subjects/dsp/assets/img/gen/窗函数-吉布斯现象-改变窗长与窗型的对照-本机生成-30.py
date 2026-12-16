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


def curve(L,hamming):
    M=L//2
    h=[math.sin(.4*math.pi*k)/(math.pi*k) for k in range(1,M+1)]
    if hamming:
        h=[a*(.54+.46*math.cos(math.pi*k/M)) for k,a in enumerate(h,1)]
    def response(t):
        return .4+2*sum(a*math.cos(math.pi*t*k) for k,a in enumerate(h,1))
    return response

text(500,35,"去掉延时因子后的实幅度    A(ω)",ink,"mm",27)
for i in range(2):
    x=lambda t:88+i*488+410*(t-.2)/.4
    y=lambda a:428-289*a
    text(x(.4),85,["矩形窗 · 改变长度","L = 81 · 改变窗型"][i],ink,"mm",25)
    for t in [.2,.3,.4,.5,.6]:
        line([(x(t),104),(x(t),467)],grey,1)
        text(x(t),480,str(t),ink,"mm",21)
    for a in [0,.5,1]:
        line([(x(.2),y(a)),(x(.6),y(a))],grey,1)
        text(x(.2)-10,y(a),f"{a:g}",ink,"rm")
    for j,(length,hamm) in enumerate([[(41,False),(121,False)],[(81,False),(81,True)]][i]):
        f=curve(length,hamm)
        c=orange if j==0 else blue
        line([(x(k/4000),y(f(k/4000))) for k in range(800,2401)],c,3)
        t=x(.26+.24*j)
        line([(t-52,518),(t-24,518)],c,4)
        text(t-16,518,f"L={length}" if i==0 else ["矩形","Hamming"][j],c,"lm",21)
text(529,518,"ω / π",ink,"mm",21)
save()
