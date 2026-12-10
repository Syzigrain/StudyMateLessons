# 卷积和的图解法：把 h 反转成 h[-k]，再逐格平移 h[n-k]，每一格取重叠部分相乘求和
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×820，示意数据）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 820
BG = (251, 250, 247)
INK = (32, 36, 40)
LIGHT = (206, 204, 198)
GHOST = (196, 193, 186)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
SHADE = (235, 229, 217)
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

    def zero(self):
        py = self.pt(self.xlim[0], 0)[1]
        d.line([(self.x0, py), (self.x1, py)], fill=GHOST, width=1)

    def xticks(self, vals):
        for v in vals:
            px, py = self.pt(v, self.ylim[0])
            zero = (v == 0)
            d.line([(px, py), (px, py + (7 if zero else 4))], fill=PLUM if zero else INK,
                   width=2 if zero else 1)
            d.text((px, py + (9 if zero else 6)), f"{v:g}", font=f13 if zero else f12,
                   fill=PLUM if zero else INK, anchor="ma")

    def stems(self, pairs, color, label=False, lw=2, ghost=False):
        for x, y in pairs:
            px, py = self.pt(x, y)
            p0 = self.pt(x, 0)
            d.line([p0, (px, py)], fill=color, width=1 if ghost else lw)
            if ghost:
                d.ellipse([px - 2.8, py - 2.8, px + 2.8, py + 2.8], outline=color, width=1)
            else:
                d.ellipse([px - 3.2, py - 3.2, px + 3.2, py + 3.2], fill=color)
            if label and not ghost:
                d.text((px, py - 9), f"{y:g}", font=f13, fill=color, anchor="ms")

    def shade(self, k_lo, k_hi, color=SHADE):
        p0 = self.pt(k_lo - 0.34, self.ylim[0])
        p1 = self.pt(k_hi + 0.34, self.ylim[1])
        d.rectangle([p0[0], p1[1], p1[0], p0[1]], fill=color)


def panel(box, title, sub, xlim=(-2.6, 4.6), ylim=(-0.55, 3.9)):
    ax = Ax(box, xlim, ylim)
    d.text((box[0], box[1] - 42), title, font=f14, fill=INK, anchor="la")
    if sub:
        d.text((box[0], box[1] - 22), sub, font=f12, fill=GREY, anchor="la")
    return ax


X = {0: 1, 1: 2}          # x[k] = {1, 2}, 0 <= k <= 1
HH = {0: 3, 1: 2, 2: 1}   # h[k] = {3, 2, 1}, 0 <= k <= 2

# 第一行：x[k]、h[k]、h[−k]
ax = panel((96, 168, 340, 320), "(a) x[k] = {1, 2}", "0 ≤ k ≤ 1")
ax.frame(); ax.zero(); ax.xticks(range(-2, 4)); ax.stems(list(X.items()), TEAL, label=True)

ax = panel((380, 168, 624, 320), "(b) h[k] = {3, 2, 1}", "0 ≤ k ≤ 2")
ax.frame(); ax.zero(); ax.xticks(range(-2, 4)); ax.stems(list(HH.items()), BLUE, label=True)

ax = panel((664, 168, 908, 320), "(c) 反转成 h[−k]", "以 k=0 为轴折过来")
ax.frame(); ax.zero(); ax.xticks(range(-2, 4))
ax.stems([(-k, v) for k, v in HH.items()], BLUE, label=True)

# 第二行：三个 n 的平移与重叠；h[n−k] 的非零位置是 k = n, n−1, n−2
cases = [(1, 8, "x[0]h[1] + x[1]h[0] = 1·2 + 2·3"),
         (2, 5, "x[0]h[2] + x[1]h[1] = 1·1 + 2·2"),
         (3, 2, "x[1]h[2] = 2·1")]
boxes = [(96, 470, 340, 618), (380, 470, 624, 618), (664, 470, 908, 618)]
tags = ["(d)", "(e)", "(f)"]
for tag, (n, yv, prod), box in zip(tags, cases, boxes):
    ax = panel(box, f"{tag} n={n}：h[{n}−k] 右移 {n} 格", "蓝点是 h，浅圈是 x")
    ax.frame(); ax.zero()
    shift = {n: HH[0], n - 1: HH[1], n - 2: HH[2]}
    lo = min(min(X), min(shift))
    hi = max(max(X), max(shift))
    ax.xticks(range(lo - 1, hi + 2))
    ks = [k for k in X if k in shift]
    ax.shade(min(ks), max(ks))
    ax.stems(list(X.items()), TEAL, ghost=True)
    ax.stems([(k, v) for k, v in shift.items()], BLUE, label=True)
    d.text((box[0], box[3] + 50), f"y[{n}] = {prod} = {yv}", font=f13, fill=INK, anchor="la")

d.text((96, 52), "图解法三步：把 h 反转，往右逐格平移，取重叠部分相乘求和", font=f15, fill=INK, anchor="la")
d.text((96, 76), "灰底是这一步有重叠的 k；阴影里两串样点逐点相乘再相加，就是该 n 处的输出。n=0 与 n=4 只剩一个重叠位", font=f12, fill=GREY, anchor="la")
d.text((96, 742), "四个输出：y[0]=x[0]h[0]=3，y[1]=8，y[2]=5，y[3]=x[1]h[2]=2", font=f13, fill=INK, anchor="la")
d.text((96, 772), "→ y[n] = {3, 8, 5, 2}，0 ≤ n ≤ 3，长度 2 + 3 − 1 = 4", font=f13, fill=GREY, anchor="la")

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/卷积和-图解法-反转平移与重叠窗口-本机生成-13.png")
print("saved", img.size)
