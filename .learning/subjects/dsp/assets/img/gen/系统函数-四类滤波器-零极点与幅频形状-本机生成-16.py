# 四种滤波器的零极点位置与幅频形状：低通、高通、带通、带阻
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×760）
# 四列各一个例子：低通 0.1(1+z⁻¹)/(1−0.8z⁻¹)、高通 0.1(1−z⁻¹)/(1+0.8z⁻¹)、
# 带通 0.15/(1−0.85z⁻¹+0.7225z⁻²)、带阻 0.5(1+z⁻²)；曲线各自把峰值归一
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 630
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (198, 195, 188)
RING = (150, 146, 138)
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

    def curve(self, ws, ys, color, width=2):
        d.line([self.pt(w, y) for w, y in zip(ws, ys)], fill=color, width=width, joint="curve")


def dashed_circle(ax, r, color, dash=8, gap=5):
    pts = []
    n = 360
    for i in range(n):
        t = 2 * math.pi * i / n
        pts.append(ax.pt(r * math.cos(t), r * math.sin(t)))
    for i in range(0, n, dash + gap):
        seg = pts[i:i + dash]
        if len(seg) > 1:
            d.line(seg, fill=color, width=1)


def cross(ax, x, y, color, s=5):
    px, py = ax.pt(x, y)
    d.line([(px - s, py - s), (px + s, py + s)], fill=color, width=2)
    d.line([(px - s, py + s), (px + s, py - s)], fill=color, width=2)


def circle(ax, x, y, color, s=4):
    px, py = ax.pt(x, y)
    d.ellipse([px - s, py - s, px + s, py + s], outline=color, width=2)


CASES = [
    {
        "name": "低通",
        "h": lambda w: 0.1 * (1 + np.exp(-1j * w)) / (1 - 0.8 * np.exp(-1j * w)),
        "zeros": [(-1.0, 0.0)],
        "poles": [(0.8, 0.0)],
        "note": ["极点 0.8：靠正实轴", "零点 −1：在单位圆上"],
    },
    {
        "name": "高通",
        "h": lambda w: 0.1 * (1 - np.exp(-1j * w)) / (1 + 0.8 * np.exp(-1j * w)),
        "zeros": [(1.0, 0.0)],
        "poles": [(-0.8, 0.0)],
        "note": ["极点 −0.8：靠负实轴", "零点 1：在单位圆上"],
    },
    {
        "name": "带通",
        "h": lambda w: 0.15 / (1 - 0.85 * np.exp(-1j * w) + 0.7225 * np.exp(-2j * w)),
        "zeros": [],
        "poles": [(0.85 * math.cos(math.pi / 3), 0.85 * math.sin(math.pi / 3)),
                  (0.85 * math.cos(math.pi / 3), -0.85 * math.sin(math.pi / 3))],
        "note": ["共轭极点 0.85∠±60°", "峰在 ω = π/3 附近"],
    },
    {
        "name": "带阻",
        "h": lambda w: 0.5 * (1 + np.exp(-2j * w)),
        "zeros": [(0.0, 1.0), (0.0, -1.0)],
        "poles": [(0.0, 0.0)],
        "note": ["零点 ±j：在单位圆上", "ω = π/2 处归零"],
    },
]

ws = np.linspace(-math.pi, math.pi, 900)
for i, case in enumerate(CASES):
    x0 = 34 + i * 236
    rich(x0 + 98, 62, [(case["name"], None)], font=f15, fill=INK, anchor="ma")

    # ---- z 平面 ----
    ax = Ax((x0, 94, x0 + 196, 290), (-1.15, 1.15), (-1.15, 1.15))
    d.line([ax.pt(-1.1, 0), ax.pt(1.1, 0)], fill=GHOST, width=1)
    d.line([ax.pt(0, -1.1), ax.pt(0, 1.1)], fill=GHOST, width=1)
    dashed_circle(ax, 1.0, RING)
    for zx, zy in case["zeros"]:
        circle(ax, zx, zy, TEAL)
    for px_, py_ in case["poles"]:
        cross(ax, px_, py_, BLUE)

    # ---- 幅频 ----
    mags = np.abs(case["h"](ws))
    mags = mags / mags.max()
    ax2 = Ax((x0, 336, x0 + 196, 500), (-math.pi, math.pi), (-0.05, 1.12))
    ax2.frame()
    for v, s in ((-math.pi, "−π"), (0.0, "0"), (math.pi, "π")):
        px, py = ax2.pt(v, 0)
        d.line([(px, py), (px, py + 4)], fill=INK, width=1)
        d.text((px, py + 7), s, font=f11, fill=GREY, anchor="ma")
    px, py = ax2.pt(-math.pi, 1.0)
    d.line([(px - 4, py), (px, py)], fill=INK, width=1)
    d.text((px - 7, py), "1", font=f10, fill=GREY, anchor="rm")
    ax2.curve(ws, mags, TEAL)

    j = int(np.argmax(mags))
    if abs(abs(ws[j]) - math.pi) > 1e-3:          # 峰在两端时不点，免得和刻度线混在一起
        px, py = ax2.pt(ws[j], 1.0)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=PLUM)
    if case["name"] == "带阻":                     # 带阻标出归零的那个点
        jj = int(np.argmin(mags))
        px, py = ax2.pt(ws[jj], mags[jj])
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=PLUM)

    for n, line in enumerate(case["note"]):
        rich(x0 + 2, 516 + n * 18, [(line, None)], font=f11, fill=GREY)

rich(34, 30, [("四种滤波器的零极点位置与幅频形状：极点靠近哪段圆弧，峰就在附近；零点落在圆上，那个频率归零",
               None)], font=f15, fill=INK)
rich(34, 584, [("四条曲线各自把峰值归一，方便比形状；横轴是数字角频率 ω ∈ [−π, π]，纵轴已归一。", None)],
     font=f12, fill=GREY)
rich(34, 608, [("○ 零点　× 极点　虚线圆 |z| = 1", None)], font=f12, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/"
         "系统函数-四类滤波器-零极点与幅频形状-本机生成-16.png")
print("ok")
