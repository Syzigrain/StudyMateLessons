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


def h(k,M):
    sinc=.4 if k==0 else math.sin(.4*math.pi*k)/(math.pi*k)
    return sinc*(.5+.5*math.cos(math.pi*k/M))

text(500,39,"Hann 窗低通    ·    比较中心附近的系数",ink,"mm",27)
for i,L in enumerate([33,32]):
    M=(L-1)/2
    x=lambda k:266+474*i+41*k
    y=lambda a:370-492*a
    c=[blue,green][i]
    text(x(0),92,f"L = {L}      M = {M:g}",c,"mm",25)
    line([(x(-5.5),y(0)),(x(5.5),y(0))],grey)
    for j in range(142,423,13):line([(x(0),j),(x(0),j+5)],orange)
    for n in range(L):
        k=n-M
        if abs(k)>5: continue
        u=h(k,M)
        line([(x(k),y(0)),(x(k),y(u))],c,3)
        point(x(k),y(u),c)
        text(x(k),438,str(n),ink,"mm",21)
    text(x(0),503,["中心正好落在 n = 16","中心位于 n = 15 与 16 之间"][i],orange)
    text(x(0),137,["0.4","约 0.373（左右两点）"][i],c)
text(500,438,"n",ink)
save()
