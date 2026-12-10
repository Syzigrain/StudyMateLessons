# 实序列的频谱：幅度谱是偶函数、相位谱是奇函数，两者都以 2π 为周期
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×470）
# 示例：x[n] = 0.6δ[n+1] + δ[n] + 0.2δ[n−1]（实序列、不偶），X 全程无零点，相位连续
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 500
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (196, 193, 186)
LIGHT = (222, 219, 212)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
BAND = (240, 244, 241)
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
            d.text((px, py + 9), s, font=f13, fill=INK, anchor="ma")

    def yticks(self, vals, labels):
        for v, s in zip(vals, labels):
            px, py = self.pt(self.xlim[0], v)
            d.line([(px - 5, py), (px, py)], fill=INK, width=1)
            d.text((px - 9, py), s, font=f12, fill=INK, anchor="rm")

    def curve(self, ws, ys, color, width=2):
        d.line([self.pt(w, y) for w, y in zip(ws, ys)], fill=color, width=width, joint="curve")


A, B = 0.6, 0.2          # x[−1] 与 x[1]


def re_x(w):
    return 1 + (A + B) * np.cos(w)


def im_x(w):
    return -(A - B) * np.sin(w)


def mag(w):
    return np.hypot(re_x(w), im_x(w))


def phase(w):
    return np.arctan2(im_x(w), re_x(w))


ws = np.linspace(-2 * np.pi, 2 * np.pi, 1400)
w0 = np.pi / 2

# ---------------- (a) 幅度谱 ----------------
box = (112, 100, 932, 246)
ax = Ax(box, (-2 * np.pi, 2 * np.pi), (0, 2.0))
for a, b in ((-2, -1), (0, 1)):
    d.rectangle([ax.pt(a * np.pi, 2.0)[0], box[1], ax.pt(b * np.pi, 0)[0], box[3]], fill=BAND)
ax.frame()
ax.xticks([-2 * np.pi, -np.pi, 0, np.pi, 2 * np.pi], ["−2π", "−π", "0", "π", "2π"])
ax.yticks([0, 0.5, 1, 1.5, 2], ["0", "0.5", "1", "1.5", "2"])
ax.curve(ws, mag(ws), TEAL)

for sgn in (1, -1):
    px, py = ax.pt(sgn * w0, mag(w0))
    d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=PLUM)
    d.line([(px, py), (px, box[3])], fill=PLUM, width=1)
px1, px2 = ax.pt(-w0, 0)[0], ax.pt(w0, 0)[0]
pyy = ax.pt(0, mag(w0))[1]
d.line([(px1 + 6, pyy), (px2 - 6, pyy)], fill=PLUM, width=1)
rich((px1 + px2) / 2, pyy + 8, [("ω 与 −ω 一样高：偶函数", None)], font=f12, fill=PLUM, anchor="ma")
d.line([(ax.pt(0, 2.0)[0], box[1] - 4), (ax.pt(0, 2.0)[0], box[3])], fill=GHOST, width=1)
rich(box[0] - 4, box[1] - 36, [("(a) 幅度谱 ", None), ("|X", None), ("(", None), ("e", None), ("jω", "sup"),
                               (")|", None)], font=f15, fill=INK)
rich(box[2], box[1] - 36, [("绕 ω = 0 对折重合", None)], font=f12, fill=GREY, anchor="ra")

# ---------------- (b) 相位谱 ----------------
box = (112, 330, 932, 440)
ax2 = Ax(box, (-2 * np.pi, 2 * np.pi), (-0.8, 0.8))
for a, b in ((-2, -1), (0, 1)):
    d.rectangle([ax2.pt(a * np.pi, 0.8)[0], box[1], ax2.pt(b * np.pi, -0.8)[0], box[3]], fill=BAND)
ax2.frame()
ax2.xticks([-2 * np.pi, -np.pi, 0, np.pi, 2 * np.pi], ["−2π", "−π", "0", "π", "2π"])
ax2.yticks([-0.25 * np.pi, 0, 0.25 * np.pi], ["−π/4", "0", "π/4"])
d.line([(ax2.pt(0, 0)[0], box[1]), (ax2.pt(0, 0)[0], box[3])], fill=GHOST, width=1)
d.line([(box[0], ax2.pt(0, 0)[1]), (box[2], ax2.pt(0, 0)[1])], fill=LIGHT, width=1)
ax2.curve(ws, phase(ws), BLUE)

for sgn in (1, -1):
    px, py = ax2.pt(sgn * w0, phase(sgn * w0))
    d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=PLUM)
    d.line([(px, py), (px, box[3])], fill=PLUM, width=1)
rich(ax2.pt(w0, 0)[0] + 10, ax2.pt(w0, phase(w0))[1] - 20, [("−0.38 rad", None)], font=f12, fill=PLUM)
rich(ax2.pt(-w0, 0)[0] - 10, ax2.pt(-w0, phase(-w0))[1] + 8, [("+0.38 rad", None)],
     font=f12, fill=PLUM, anchor="ra")
rich(box[0] - 4, box[1] - 36, [("(b) 相位谱 arg", None), (" X", None), ("(", None), ("e", None),
                               ("jω", "sup"), (")", None)], font=f15, fill=INK)
rich(box[2], box[1] - 36, [("ω 与 −ω 的取值差一个负号：奇函数", None)], font=f12, fill=GREY, anchor="ra")

# ---------------- 页脚 ----------------
rich(112, 42, [("实序列 ", None), ("x[n]", None), ("：幅度谱偶对称、相位谱奇对称，两者仍以 2π 为周期", None)],
     font=f15, fill=INK)
rich(112, 476, [("示例取 ", None), ("x[n] = 0.6δ[n+1] + δ[n] + 0.2δ[n−1]", None),
                ("；浅色列是一个周期，左右各一份副本。", None)], font=f12, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/离散时间傅里叶变换-对称性-幅度谱偶与相位谱奇-本机生成-09.png")
print("ok")
