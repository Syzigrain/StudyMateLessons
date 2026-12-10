# 正弦序列的周期：两个分量的周期取最小公倍数
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×740，示意数据）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 790
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (206, 204, 198)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
f10 = ImageFont.truetype(FONT_PATH, 10)
f11 = ImageFont.truetype(FONT_PATH, 11)
f12 = ImageFont.truetype(FONT_PATH, 12)
f13 = ImageFont.truetype(FONT_PATH, 13)
f15 = ImageFont.truetype(FONT_PATH, 15)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def rich(x, y, parts, font=f13, small=f10, fill=INK, anchor="la"):
    def fnt(kind):
        return small if kind else font

    total = sum(d.textlength(s, font=fnt(k)) for s, k in parts)
    if anchor[0] == "m":
        x -= total / 2
    elif anchor[0] == "r":
        x -= total
    for s, kind in parts:
        dy = 4 if kind == "sub" else (-6 if kind == "sup" else 0)
        d.text((x, y + dy), s, font=fnt(kind), fill=fill)
        x += d.textlength(s, font=fnt(kind))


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

    def zeroline(self):
        py = self.pt(self.xlim[0], 0)[1]
        d.line([(self.x0, py), (self.x1, py)], fill=GHOST, width=1)

    def xticks(self, vals):
        for v in vals:
            px, py = self.pt(v, self.ylim[0])
            d.line([(px, py), (px, py + 4)], fill=INK, width=1)
            d.text((px, py + 6), f"{v:g}", font=f11, fill=INK, anchor="ma")

    def stems(self, xs, ys, color):
        for x, y in zip(xs, ys):
            px, py = self.pt(x, y)
            d.line([self.pt(x, 0), (px, py)], fill=color, width=2)
            d.ellipse([px - 2.8, py - 2.8, px + 2.8, py + 2.8], fill=color)

    def bracket(self, n_from, n_to, y, text, color):
        p0, p1 = self.pt(n_from, y), self.pt(n_to, y)
        d.line([p0, p1], fill=color, width=1)
        d.line([(p0[0], p0[1] - 4), (p0[0], p0[1] + 4)], fill=color, width=1)
        d.line([(p1[0], p1[1] - 4), (p1[0], p1[1] + 4)], fill=color, width=1)
        d.text(((p0[0] + p1[0]) / 2, p0[1] - 6), text, font=f12, fill=color, anchor="ms")


N = 20
ns = np.arange(N)
x1 = np.sin(0.2 * np.pi * ns)
x2 = np.cos(np.pi * ns)
xs = x1 + x2

# (a) sin(0.2πn)
box = (90, 130, 920, 290)
rich(box[0], box[1] - 44, [("(a) ", None), ("x", None), ("1", "sub"), ("[n] = sin(0.2πn)", None)],
     font=f15, small=f10, fill=INK)
d.text((box[0], box[1] - 22), "每 10 个样点回到同一串值：周期 N = 10", font=f12, fill=GREY)
ax = Ax(box, (-0.8, 19.8), (-1.5, 1.5))
ax.frame(); ax.zeroline(); ax.xticks(range(0, 20, 2))
ax.stems(ns, x1, TEAL)
ax.bracket(0, 10, 1.28, "一个周期 = 10 个样点", TEAL)

# (b) cos(πn)
box = (90, 370, 920, 480)
rich(box[0], box[1] - 44, [("(b) ", None), ("x", None), ("2", "sub"), ("[n] = cos(πn) = (−1)", None), ("n", "sup")],
     font=f15, small=f10, fill=INK)
d.text((box[0], box[1] - 22), "只取 ±1 两个值，隔一个样点就重复：周期 N = 2", font=f12, fill=GREY)
ax = Ax(box, (-0.8, 19.8), (-1.5, 1.5))
ax.frame(); ax.zeroline(); ax.xticks(range(0, 20, 2))
ax.stems(ns, x2, BLUE)
ax.bracket(0, 2, 1.28, "2", BLUE)

# (c) 相加
box = (90, 570, 920, 710)
rich(box[0], box[1] - 44, [("(c) ", None), ("x[n] = ", None), ("x", None), ("1", "sub"), ("[n] + ", None),
                            ("x", None), ("2", "sub"), ("[n]，合起来的最小重复长度 = 10", None)],
     font=f15, small=f10, fill=INK)
ax = Ax(box, (-0.8, 19.8), (-2.4, 2.4))
ax.frame(); ax.zeroline(); ax.xticks(range(0, 20, 2))
ax.stems(ns, xs, PLUM)
ax.bracket(0, 10, 2.05, "10 是 10 与 2 的最小公倍数", PLUM)

d.text((90, 50), "正弦序列的周期：两个分量各自重复，合起来要等两边同时对齐", font=f15, fill=INK)
d.text((90, 736),
       "n = 0…19 的样点值。0.2πn 每 10 步回到同一相位，cos(πn) 每 2 步回到同一值，两边同时回到原样的最小步数是 10。",
       font=f13, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/正弦序列-周期-两分量与合成的最小公倍数-本机生成-07.png")
print("saved", img.size)
