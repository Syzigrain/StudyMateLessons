"""用 Pillow 生成本章插图，输出至相邻的 pool 目录。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

bg, ink, teal, blue, red, gray = "#fbfaf7","#1a2f43","#006355","#214f99","#ac400f","#657283"
image = Image.new("RGB", (2000, 1440), bg)
draw = ImageDraw.Draw(image)
font = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"

def line(x,y,u,v,color=ink,w=2):
    draw.line((2*x,2*y,2*u,2*v),fill=color,width=2*w)

def text(x,y,value,color=ink,size=22):
    draw.text((2*x,2*y),value,anchor="mm",fill=color,font=ImageFont.truetype(font,2*size))

def node(x,y):
    draw.ellipse((2*x-9,2*y-9,2*x+9,2*y+9), fill=ink)

def arrow(x,y,color=ink):
    draw.polygon([(2*x,2*y),(2*x-22,2*y-10),(2*x-22,2*y+10)],fill=color)

def save():
    image.resize((1000,720),Image.Resampling.LANCZOS).save(Path(__file__).resolve().parents[1]/"pool"/(Path(__file__).stem+".png"))

dit=False
title="DIT" if dit else "DIF"
text(500,37,"8 点 "+title+"    ·    三级蝶形流图",ink,30)
order=[0,4,2,6,1,5,3,7]
def Y(r):
    return 128+69*r
for i in range(8):
    text(45,Y(i),f"x[{order[i] if dit else i}]",blue,23)
    text(955,Y(i),f"X[{i if dit else order[i]}]",blue,23)
    line(82,Y(i),917,Y(i),gray)
    arrow(917,Y(i),gray)
for stage,dist in enumerate([1,2,4] if dit else [4,2,1]):
    c=228+272*stage
    left=c-(37 if dit else 101)
    right=left+138
    text(c,80,f"第 {stage+1} 级    跨 {dist} 行",teal)
    for base in range(0,8,dist*2):
        for r in range(dist):
            a,b=Y(base+r),Y(base+r+dist)
            w=r*4//dist
            line(left,a,right,b,teal)
            line(left,b,right,a,teal)
            for x in (left,right):
                node(x,a)
                node(x,b)
            x=left-48 if dit else right+48
            text(x-7,b+18,"W",red,24)
            text(x+11,b+31,"8",red,20)
            text(x+11,b+12,str(w),red,20)
            arrow(x+29,b,red)
            text(right-10,b+14,"−1",red,20)
text(500,681,"橙色表示支路系数    ·    实心点相连    ·    无点交叉不相连",gray,22)
save()
