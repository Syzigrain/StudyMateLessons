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

text(93,39,"巴特沃思低通     |Ha|",ink,"lm",28)
def x(t): return 94 + 410*t
def y(a): return 444 - 335*a
for t in [0,.5,1,1.5,2]:
    line([(x(t),90),(x(t),445)],grey,1)
    text(x(t),469,f"{t:g}")
for a in [0,1/math.sqrt(2),1]:
    line([(94,y(a)),(914,y(a))],grey,1)
    text(84,y(a),f"{a:.3g}",ink,"rm")
line([(94,82),(94,444),(925,444)])
for i,(m,color) in enumerate([(1,orange),(3,blue),(5,green)]):
    line([(x(t/500),y(1/math.sqrt(1+(t/500)**(2*m)))) for t in range(1001)],color,4)
    text(551+i*145,39,f"N = {m}",color)
point(x(1),y(1/math.sqrt(2)),ink)
text(552,177,"半功率点",ink,"lm")
text(914,508,"模拟频率与截止频率之比  Ω / Ωc",ink,"rm")
save()
