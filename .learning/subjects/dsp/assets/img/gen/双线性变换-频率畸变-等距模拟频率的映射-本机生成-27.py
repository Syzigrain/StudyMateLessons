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

text(78,37,"相同的模拟频率间隔，对应不同的数字频率间隔",ink,"lm",28)
text(78,86,"模拟频率  Ω       K = 1",green,"lm")
text(78,460,"数字频率  ω      等于 2 arctan Ω",blue,"lm")
left,right=90,924
for y,color in [(180,green),(370,blue)]:
    line([(left,y),(right,y)],color,3)
for t in range(6):
    top=left+(right-left)*t/5
    bottom=left+(right-left)*2*math.atan(t)/math.pi
    line([(top,180),(bottom,370)],grey,2)
    point(top,180,green)
    point(bottom,370,blue)
    text(top,145,str(t),green)
    if t<3:
        text(bottom,405,["0","π/2","0.705π"][t],blue)
text(right,405,"π",blue)
text(78,508,"Ω 从 0 到 1 对应半段横轴，从 1 到正无穷对应另一半。",ink,"lm")
save()
