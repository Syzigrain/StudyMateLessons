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

text(500,44,"基 2 蝶形    ·    同一对输入的两种运算次序",ink,30)
for i in range(2):
    y=180+298*i
    text(500,y-70,["DIT    先乘，再求和与差","DIF    先求和与差，再乘"][i],teal,27)
    for j in range(2):
        h=y+135*j
        text(66,h,"ab"[j],blue,29)
        text(837,h,[["a + Wb","a − Wb"],["a + b","(a − b)W"]][i][j],blue,29)
        line(105,h,707,h)
        arrow(703,h)
        line(290,h,525,2*y+135-h,teal,3)
        for x in (290,525):
            node(x,h)
    text(408,y+159,"−1",red,26)
    text([198,617][i],y+159,"× W",red,26)
    text([199,617][i],y+103,["Wb","a − b"][i],red,22)
    if i==0:
        line(70,381,930,381,"#c3cbcf")
text(500,686,"实心点表示分流或求和，斜线交叉处不相连。",gray,23)
save()
