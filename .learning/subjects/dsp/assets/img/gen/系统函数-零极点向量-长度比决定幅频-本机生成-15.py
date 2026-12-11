# 零极点几何：|H(e^{jω})| 是「零点向量长度之积 / 极点向量长度之积」
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×600）
# 示例：H(z) = (1 − 0.9z⁻¹) / (1 − 0.85z⁻¹ + 0.7225z⁻²)，零点 0.9，极点在 0.85∠±60°
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 600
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
            d.text((px, py + 9), s, font=f13, fill=INK, anchor="ma")

    def yticks(self, vals, labels):
        for v, s in zip(vals, labels):
            px, py = self.pt(self.xlim[0], v)
            d.line([(px - 5, py), (px, py)], fill=INK, width=1)
            d.text((px - 9, py), s, font=f12, fill=INK, anchor="rm")

    def curve(self, ws, ys, color, width=2):
        d.line([self.pt(w, y) for w, y in zip(ws, ys)], fill=color, width=width, joint="curve")


def arrow(a, b, color, width=2, head=7):
    d.line([a, b], fill=color, width=width)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (1, -1):
        d.line([b, (b[0] - head * math.cos(ang - s * 0.4), b[1] - head * math.sin(ang - s * 0.4))],
               fill=color, width=width)


def dashed_circle(ax, r, color, dash=18, gap=9):
    pts = []
    n = 720
    for i in range(n):
        t = 2 * math.pi * i / n
        pts.append(ax.pt(r * math.cos(t), r * math.sin(t)))
    step = dash + gap
    for i in range(0, n, step):
        seg = pts[i:i + dash]
        if len(seg) > 1:
            d.line(seg, fill=color, width=1)


def cross(ax, x, y, color, s=6):
    px, py = ax.pt(x, y)
    d.line([(px - s, py - s), (px + s, py + s)], fill=color, width=2)
    d.line([(px - s, py + s), (px + s, py - s)], fill=color, width=2)


def circle(ax, x, y, color, s=5):
    px, py = ax.pt(x, y)
    d.ellipse([px - s, py - s, px + s, py + s], outline=color, width=2)


# ------------------------------ 数据 ------------------------------
Z1 = 0.9                                    # 实数零点
R_P, TH_P = 0.85, math.pi / 3               # 一对共轭极点
P1 = (R_P * math.cos(TH_P), R_P * math.sin(TH_P))
P2 = (R_P * math.cos(-TH_P), R_P * math.sin(-TH_P))
W_PT = math.pi / 4                          # 单位圆上取的观察点


def Hz(z):
    return (1 - Z1 * z ** -1) / (1 - 0.85 * z ** -1 + 0.7225 * z ** -2)


def mag(w):
    z = np.exp(1j * w)
    return np.abs(Hz(z))


# ------------------------------ 左：z 平面 ------------------------------
ax = Ax((72, 96, 472, 496), (-1.25, 1.25), (-1.25, 1.25))
d.line([ax.pt(-1.2, 0), ax.pt(1.2, 0)], fill=GHOST, width=1)
d.line([ax.pt(0, -1.2), ax.pt(0, 1.2)], fill=GHOST, width=1)
dashed_circle(ax, 1.0, (150, 146, 138))
d.text((ax.pt(1.02, 0)[0] + 4, ax.pt(0, 0)[1] + 2), "Re", font=f12, fill=GREY)
d.text((ax.pt(0, 1.02)[0] + 6, ax.pt(0, 1.02)[1] - 16), "Im", font=f12, fill=GREY)

circle(ax, Z1, 0, TEAL)
d.text((ax.pt(Z1, 0)[0] - 4, ax.pt(Z1, 0)[1] + 8), "z1 = 0.9", font=f12, fill=TEAL, anchor="ra")
cross(ax, P1[0], P1[1], BLUE)
cross(ax, P2[0], P2[1], BLUE)
d.text((ax.pt(P1[0], P1[1])[0] - 10, ax.pt(P1[0], P1[1])[1] - 18), "p1 = 0.85∠60°", font=f12, fill=BLUE, anchor="ra")
d.text((ax.pt(P2[0], P2[1])[0] + 10, ax.pt(P2[0], P2[1])[1] + 6), "p2 = 0.85∠−60°", font=f12, fill=BLUE)

w_pt = (math.cos(W_PT), math.sin(W_PT))
px, py = ax.pt(*w_pt)
d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=PLUM)
rich(px + 9, py - 4, [("e", None), ("jω", "sup")], font=f13, fill=PLUM)

arrow(ax.pt(Z1, 0), (px, py), TEAL)
arrow(ax.pt(*P1), (px, py), BLUE)
lz = ax.pt(0.66, 0.16)
rich(lz[0], lz[1], [("|e", None), ("jω", "sup"), (" − z1| 长 → 分子大", None)],
     font=f11, fill=TEAL, anchor="ra")
lp = ax.pt(0.62, 0.98)
rich(lp[0], lp[1], [("|e", None), ("jω", "sup"), (" − p1| 短 → 分母小", None)],
     font=f11, fill=BLUE, anchor="la")
rich(72, 70, [("(a) z 平面：从每个零点、极点各画一条向量到 ", None), ("e", None), ("jω", "sup")],
     font=f15, fill=INK)
rich(72, 512, [("○ 零点　× 极点　虚线圆是单位圆 ", None), ("|z| = 1", None)],
     font=f12, fill=GREY)

# ------------------------------ 右：幅频 ------------------------------
ax2 = Ax((552, 140, 944, 470), (-math.pi, math.pi), (0, 4.4))
ax2.frame()
ax2.xticks([-math.pi, -math.pi / 2, 0, math.pi / 2, math.pi], ["−π", "−π/2", "0", "π/2", "π"])
ax2.yticks([0, 1, 2, 3, 4], ["0", "1", "2", "3", "4"])
ws = np.linspace(-math.pi, math.pi, 1200)
ax2.curve(ws, mag(ws), TEAL)

for sgn in (1, -1):
    px, py = ax2.pt(sgn * TH_P, mag(TH_P))
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=BLUE)
    d.line([(px, py), (px, 470)], fill=BLUE, width=1)
rich(ax2.pt(TH_P, mag(TH_P))[0] + 6, ax2.pt(TH_P, mag(TH_P))[1] - 18,
     [("极点附近 → 峰 3.97", None)], font=f11, fill=BLUE, anchor="la")

for sgn in (1, -1):
    px, py = ax2.pt(sgn * 0.0 if sgn > 0 else -0.0, mag(0.0))
px, py = ax2.pt(0, mag(0.0))
d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=PLUM)
rich(px + 8, py - 30, [("零点附近 → 谷 0.11", None)], font=f11, fill=PLUM)

rich(552, 118, [("(b) 幅频 ", None), ("|H", None), ("(e", None), ("jω", "sup"), (")|", None),
                ("　同一组零极点算出来的曲线", None)], font=f15, fill=INK)
rich(552, 496, [("|H| = |k| · |e", None), ("jω", "sup"), (" − z1| ÷ (|e", None), ("jω", "sup"),
                (" − p1| · |e", None), ("jω", "sup"), (" − p2|)", None)],
     font=f13, fill=INK)
rich(552, 520, [("越靠近单位圆的极点把分母压得越小，峰越高越尖；零点靠近圆弧则相反。", None)],
     font=f12, fill=GREY)

# ------------------------------ 页脚 ------------------------------
rich(72, 30, [("零极点几何：单位圆上的每个点 ", None), ("e", None), ("jω", "sup"),
              (" 对应一个频率，", None), ("|H|", None), (" 就是这些向量长度的比", None)],
     font=f15, fill=INK)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/"
         "系统函数-零极点向量-长度比决定幅频-本机生成-15.png")
print("ok")
