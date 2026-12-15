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

p,s = 10**(-0.5/20),10**(-15/20)
c = math.tan(math.pi/8)/(10**0.05-1)**(1/6)
def x(t): return 120 + t*820
def y(a): return 445 - a*340

text(120,37, "低通幅度指标     |G|", ink, "lm", 28)
text(936,37, "浅色区域为带内允许范围", green, "rm")
for l,b,r,t in [(0,p,0.25,1),(.55,0,1,s)]:
    draw.rectangle((2*x(l),2*y(t),2*x(r),2*y(b)), fill="#c4e8d9")
    line([(x(l),y(b)),(x(l),y(t)),(x(r),y(t)),(x(r),y(b)),(x(l),y(b))],green)
for t,label in [(0,"0"),(.25,"0.25π"),(.55,"0.55π"),(1,"π")]:
    line([(x(t),85),(x(t),y(0))], grey,1)
    text(x(t),467,label)
for a,label,ofs in [(0,"0",0),(s,"0.178",0),(p,"0.944",9),(1,"1",-10)]:
    text(105,y(a)+ofs,label,ink,"rm")
line([(120,80),(120,445),(950,445)])
line([(x(t/1000), y(1/math.sqrt(1+(math.tan(math.pi*t/2000)/c)**6))) for t in range(1001)],blue,4)
for t,v in [(.25,p),(.55,1/math.sqrt(1+(math.tan(.275*math.pi)/c)**6))]:
    point(x(t),y(v),orange)
for t,label in [(.125,"通带"),(.4,"过渡带"),(.775,"阻带")]: text(x(t),507,label,green)
text(724,350,"幅度至多 0.178",green)
text(222,162,"至少 0.944",green)
text(975,447,"ω")
save()
