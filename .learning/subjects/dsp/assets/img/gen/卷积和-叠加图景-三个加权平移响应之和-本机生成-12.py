# 卷积和的叠加图景：输入 x[n] 拆成加权冲激，每个冲激激起一份平移的 h[n]，输出是这些响应的和
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×700，示意数据）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 700
BG = (251, 250, 247)
INK = (32, 36, 40)
LIGHT = (206, 204, 198)
GHOST = (196, 193, 186)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
GOLD = (150, 110, 30)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
f12 = ImageFont.truetype(FONT_PATH, 12)
f13 = ImageFont.truetype(FONT_PATH, 13)
f14 = ImageFont.truetype(FONT_PATH, 14)
f15 = ImageFont.truetype(FONT_PATH, 15)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


class Ax:
    def __init__(self, box, xlim, ylim):
        self.x0, self.y0, self.x1, self.y1 = box
        self.xlim, self.ylim = xlim, ylim

    def pt(self, x, y):
        px = self.x0 + (x - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * (self.x1 - self.x0)
        py = self.y1 - (y - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * (self.y1 - self.y0)
        return (px, py)

    def frame(self):
        d.line([(self.x0, self.y0), (self.x0, self.y1), (self.x1, self.y1)], fill=INK, width=1)

    def hline(self, y, color=GHOST):
        py = self.pt(self.xlim[0], y)[1]
        d.line([(self.x0, py), (self.x1, py)], fill=color, width=1)

    def xticks(self, vals, label=None):
        for v in vals:
            px, py = self.pt(v, self.ylim[0])
            zero = (v == 0)
            d.line([(px, py), (px, py + (7 if zero else 4))], fill=PLUM if zero else INK,
                   width=2 if zero else 1)
            d.text((px, py + (9 if zero else 6)), f"{v:g}", font=f13 if zero else f12,
                   fill=PLUM if zero else INK, anchor="ma")
        if label:
            d.text(((self.x0 + self.x1) / 2, self.y1 + 40), label, font=f13, fill=INK, anchor="ma")

    def stems(self, pairs, base, color, label=False, lw=2):
        for x, y in pairs:
            px, py = self.pt(x, base + y)
            p0 = self.pt(x, base)
            d.line([p0, (px, py)], fill=color, width=lw)
            d.ellipse([px - 3.2, py - 3.2, px + 3.2, py + 3.2], fill=color)
            if label:
                d.text((px, py - 9), f"{y:g}", font=f13, fill=color, anchor="ms")


# 数据：x[n] = {1, 2, 3}，0 <= n <= 2；h[n] = {1, 2, 1}，0 <= n <= 2
X = {0: 1, 1: 2, 2: 3}
H = {0: 1, 1: 2, 2: 1}
Y = {0: 1, 1: 4, 2: 8, 3: 8, 4: 3}

# (a) 输入序列
axa = Ax((96, 150, 392, 330), (-1, 4.2), (0, 4.6))
axa.frame()
axa.hline(0)
axa.xticks(range(-1, 5))
axa.stems(list(X.items()), 0, TEAL, label=True)
axa.stems([(n, 0) for n in range(-1, 5) if n not in X], 0, LIGHT, label=False, lw=1)
d.text((96, 108), "(a) 输入 x[n] 的三个样点", font=f14, fill=INK, anchor="la")
d.text((96, 128), "每个样点就是一个加权冲激 x[k]δ[n−k]", font=f12, fill=GREY, anchor="la")

# (b) 三个加权平移的 h
axb = Ax((592, 150, 944, 372), (-2.6, 5.2), (-0.7, 10.0))
axb.frame()
rows = [(6.7, "1·h[n]", BLUE, [(n, v) for n, v in H.items()]),
        (3.5, "2·h[n−1]", PLUM, [(n + 1, 2 * v) for n, v in H.items()]),
        (0.4, "3·h[n−2]", GOLD, [(n + 2, 3 * v) for n, v in H.items()])]
for base, name, color, pairs in rows:
    axb.hline(base)
    axb.stems(pairs, base, color, label=True)
    px, py = axb.pt(axb.xlim[0] + 0.05, base)
    d.text((px, py - 19), name, font=f12, fill=color, anchor="la")
axb.xticks(range(0, 6), "每个冲激激起一份平移的 h[n]，幅度乘上 x[k]")
d.text((556, 108), "(b) 三个冲激的三份响应", font=f14, fill=INK, anchor="la")

# (c) 逐列相加得到的输出
axc = Ax((196, 486, 792, 646), (-1, 5.2), (0, 9.6))
axc.frame()
axc.hline(0)
axc.xticks(range(-1, 6))
axc.stems(list(Y.items()), 0, TEAL, label=True)
for n, v in Y.items():
    px, py = axc.pt(n, v)
    d.line([(px, py - 10), (px, py - 22)], fill=GHOST, width=1)
d.text((196, 446), "(c) 输出 y[n]：n 处各份响应相加", font=f14, fill=INK, anchor="la")

d.text((96, 52), "输入拆成加权冲激，输出是加权平移响应的叠加", font=f15, fill=INK, anchor="la")
d.text((96, 76), "x[n] 在 n=k 处有值 x[k]，系统就激起一份 x[k]h[n−k]；把所有 k 的响应加起来就是 y[n]", font=f12, fill=GREY, anchor="la")
d.text((96, 670), "y[n] = Σ x[k]h[n−k]（k 遍取 0, 1, 2）= 1·h[n] + 2·h[n−1] + 3·h[n−2] = {1, 4, 8, 8, 3}，0 ≤ n ≤ 4", font=f13, fill=INK, anchor="la")

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/卷积和-叠加图景-三个加权平移响应之和-本机生成-12.png")
print("saved", img.size)
