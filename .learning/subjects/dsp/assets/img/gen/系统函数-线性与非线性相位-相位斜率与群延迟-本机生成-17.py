# 线性相位与非线性相位：相位斜率决定群延迟
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×560）
# 两个例子：θ(ω) = −3ω（斜率恒定 → τ_g = 3）与 θ(ω) = −3ω²（斜率 −6ω → τ_g = 6ω）
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 560
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (198, 195, 188)
LIGHT = (222, 219, 212)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
f10 = ImageFont.truetype(FONT_PATH, 10)
f11 = ImageFont.truetype(FONT_PATH, 11)
f12 = ImageFont.truetype(FONT_PATH, 12)
f13 = ImageFont.truetype(FONT_PATH, 13)
f14 = ImageFont.truetype(FONT_PATH, 14)
f15 = ImageFont.truetype(FONT_PATH, 15)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def rich(x, y, parts, font=f13, small=f10, fill=INK, anchor="la"):
    def w(s, k):
        return d.textlength(s, font=small if k else font)

    total = sum(w(s, k) for s, k in parts)
    if anchor[0] == "m":
        x -= total / 2
    elif anchor[0] == "r":
        x -= total
    for s, k in parts:
        f = small if k else font
        dy = -4 if k == "sup" else (3 if k == "sub" else 0)
        d.text((x, y + dy), s, font=f, fill=fill)
        x += w(s, k)


class Ax:
    def __init__(self, box, xlim, ylim):
        self.x0, self.y0, self.x1, self.y1 = box
        self.xlim, self.ylim = xlim, ylim

    def pt(self, x, y):
        px = self.x0 + (x - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * (self.x1 - self.x0)
        py = self.y1 - (y - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * (self.y1 - self.y0)
        return (px, py)

    def frame(self):
        d.line([(self.x0, self.y1), (self.x1, self.y1)], fill=INK, width=2)
        d.line([(self.x0, self.y0), (self.x0, self.y1)], fill=INK, width=2)

    def xticks(self, vals, labels):
        for v, s in zip(vals, labels):
            px, py = self.pt(v, self.ylim[0])
            d.line([(px, py), (px, py + 5)], fill=INK, width=1)
            d.text((px, py + 8), s, font=f11, fill=GREY, anchor="ma")

    def yticks(self, vals, labels):
        for v, s in zip(vals, labels):
            px, py = self.pt(self.xlim[0], v)
            d.line([(px - 5, py), (px, py)], fill=INK, width=1)
            d.text((px - 8, py), s, font=f11, fill=GREY, anchor="rm")

    def curve(self, ws, ys, color, width=2):
        d.line([self.pt(w, y) for w, y in zip(ws, ys)], fill=color, width=width, joint="curve")


PI = math.pi
ws = np.linspace(0, PI, 600)
XT = [0, PI / 2, PI]
XL = ["0", "π/2", "π"]

# ---------------- (a) 线性相位 ----------------
a1 = Ax((120, 108, 512, 258), (0, PI), (-10.2, 1.2))
a1.frame()
a1.xticks(XT, XL)
a1.yticks([0, -PI, -2 * PI, -3 * PI], ["0", "−π", "−2π", "−3π"])
a1.curve(ws, -3 * ws, TEAL)
for w0 in (0.55, 2.45):
    half = 0.28
    d.line([a1.pt(w0 - half, -3 * (w0 - half)), a1.pt(w0 + half, -3 * (w0 + half))],
           fill=PLUM, width=3)
    px, py = a1.pt(w0, -3 * w0)
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=PLUM)
rich(120, 86, [("(a) 线性相位：", None), ("θ(ω) = −3ω", None), ("，斜率处处是 −3", None)], font=f15, fill=INK)

a2 = Ax((604, 108, 936, 258), (0, PI), (0, 6))
a2.frame()
a2.xticks(XT, XL)
a2.yticks([0, 3, 6], ["0", "3", "6"])
a2.curve(ws, np.full_like(ws, 3.0), BLUE)
rich(604, 86, [("(a) 群延迟：", None), ("τ", None), ("g", "sub"), (" = −dθ/dω = 3，常数", None)],
     font=f15, fill=INK)

# ---------------- (b) 非线性相位 ----------------
b1 = Ax((120, 344, 512, 486), (0, PI), (-30.5, 2.5))
b1.frame()
b1.xticks(XT, XL)
b1.yticks([0, -10, -20, -30], ["0", "−10", "−20", "−30"])
b1.curve(ws, -3 * ws ** 2, TEAL)
for w0 in (0.55, 2.45):
    slope = -6 * w0
    px, py = b1.pt(w0, -3 * w0 ** 2)
    half = 0.28
    d.line([b1.pt(w0 - half, -3 * w0 ** 2 + slope * half),
            b1.pt(w0 + half, -3 * w0 ** 2 - slope * half)], fill=PLUM, width=3)
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=PLUM)
rich(120, 322, [("(b) 非线性相位：", None), ("θ(ω) = −3ω", None), ("²", "sup"),
                ("，斜率 −6ω 随频率变", None)], font=f15, fill=INK)

b2 = Ax((604, 344, 936, 486), (0, PI), (0, 22))
b2.frame()
b2.xticks(XT, XL)
b2.yticks([0, 5, 10, 15], ["0", "5", "10", "15"])
b2.curve(ws, 6 * ws, BLUE)
for w0 in (0.55, 2.45):
    px, py = b2.pt(w0, 6 * w0)
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=PLUM)
    rich(px - 12, py - 26, [("τ", None), ("g", "sub"), (" = " + str(round(6 * w0, 1)), None)],
         font=f11, fill=PLUM, anchor="ra")
rich(604, 322, [("(b) 群延迟：", None), ("τ", None), ("g", "sub"), (" = −dθ/dω = 6ω，随频率变", None)],
     font=f15, fill=INK)

# ---------------- 页脚 ----------------
rich(120, 30, [("相位斜率与群延迟：线性相位的斜率各处一样，群延迟就是常数", None)], font=f15, fill=INK)
rich(120, 58, [("横轴是数字角频率 ω ∈ [0, π]，紫点是算斜率的两个位置；上排各频率延迟一样、波形只平移，下排延迟量随频率变、波形被拉歪。", None)], font=f12, fill=GREY)
rich(120, 528, [("相时延 ", None), ("τ", None), ("p", "sub"), (" = −θ(ω)/ω（一个频率自己的延迟量）；"
                , None), ("群延迟 ", None), ("τ", None), ("g", "sub"),
                (" = −dθ(ω)/dω（这一小段频率包络的延迟量）。", None)], font=f12, fill=INK)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/"
         "系统函数-线性与非线性相位-相位斜率与群延迟-本机生成-17.png")
print("ok")
