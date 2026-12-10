# 典型序列：单位采样、单位阶跃、矩形序列、实指数
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×730，示意数据）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 730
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
    """parts = [(串, 种类)]，种类取 None / "sub" / "sup"。"""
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

    def yticks(self, vals):
        for v in vals:
            px, py = self.pt(self.xlim[0], v)
            d.line([(px - 4, py), (px, py)], fill=INK, width=1)
            d.text((px - 7, py), f"{v:g}", font=f11, fill=INK, anchor="rm")

    def stems(self, xs, ys, color, hollow_at=()):
        for x, y in zip(xs, ys):
            px, py = self.pt(x, y)
            d.line([self.pt(x, 0), (px, py)], fill=color, width=2)
            if x in hollow_at:
                d.ellipse([px - 3.0, py - 3.0, px + 3.0, py + 3.0], outline=color, width=1)
            else:
                d.ellipse([px - 3.4, py - 3.4, px + 3.4, py + 3.4], fill=color)


XL = (-4.4, 6.4)
YL = (-1.35, 1.65)


def panel(box, parts, sub):
    rich(box[0], box[1] - 44, parts, font=f15, small=f10, fill=INK)
    d.text((box[0], box[1] - 22), sub, font=f12, fill=GREY)
    return Ax(box, XL, YL)


# (a) 单位采样序列
ax = panel((80, 130, 440, 330), [("(a) 单位采样序列 δ[n]", None)], "只有 n=0 处取 1，其余全为 0")
ax.frame(); ax.zeroline(); ax.xticks(range(-4, 7)); ax.yticks([0, 1])
ax.stems(list(range(-4, 7)), [0] * 4 + [1] + [0] * 6, TEAL, hollow_at=set(list(range(-4, 7))) - {0})

# (b) 单位阶跃序列
ax = panel((540, 130, 900, 330), [("(b) 单位阶跃序列 μ[n]", None)], "n ≥ 0 之后一直取 1")
ax.frame(); ax.zeroline(); ax.xticks(range(-4, 7)); ax.yticks([0, 1])
ax.stems(list(range(-4, 7)), [0] * 4 + [1] * 7, BLUE, hollow_at=set(range(-4, 0)))

# (c) 矩形序列
ax = panel((80, 460, 440, 660), [("(c) 矩形序列 ", None), ("w", None), ("R", "sub"), ("[n]，这里 N=5", None)],
           "0 ≤ n ≤ N−1 内取 1，窗外为 0")
ax.frame(); ax.zeroline(); ax.xticks(range(-4, 7)); ax.yticks([0, 1])
ax.stems(list(range(-4, 7)), [0] * 4 + [1] * 5 + [0] * 2, PLUM,
         hollow_at=set(list(range(-4, 7))) - set(range(0, 5)))

# (d) 实指数序列
ax = panel((540, 460, 900, 660), [("(d) 实指数序列 ", None), ("α", None), ("n", "sup"), ("μ[n]，α = 0.8", None)],
           "|α| < 1 时逐点衰减，0 < α 时始终为正")
ax.frame(); ax.zeroline(); ax.xticks(range(-4, 7)); ax.yticks([0, 1])
ns = np.arange(-4, 7)
ys = np.where(ns >= 0, 0.8 ** np.clip(ns, 0, None), 0.0)
ax.stems(list(ns), list(ys), TEAL, hollow_at=set(range(-4, 0)))

d.text((80, 48), "四种典型序列：离散时间的「冲激、阶跃、窗、指数」，后面各章的式子都由它们搭起来", font=f15, fill=INK)
d.text((80, 692), "空心圈表示该处的值是 0；实心点表示取到非零值。矩形序列 w", font=f13, fill=GREY)
rich(80 + d.textlength("空心圈表示该处的值是 0；实心点表示取到非零值。矩形序列 w", font=f13), 692,
     [("R", "sub"), ("[n] 在加窗时用来截取一段，这里的窗长 N = 5。", None)], font=f13, small=f10, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/典型序列-四种基本序列-冲激阶跃矩形窗指数-本机生成-06.png")
print("saved", img.size)
