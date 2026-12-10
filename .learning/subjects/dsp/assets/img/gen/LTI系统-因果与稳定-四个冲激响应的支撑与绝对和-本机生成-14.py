# 因果性与稳定性是两条判据：一条看 h[n] 的支撑在不在 n>=0，一条看 Σ|h[n]| 收不收敛
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×700，示意数据）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 980, 740
BG = (251, 250, 247)
INK = (32, 36, 40)
LIGHT = (206, 204, 198)
GHOST = (196, 193, 186)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
RUST = (150, 62, 48)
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

    def stems(self, pairs, color, labels=None, lw=2, lw_ghost=False):
        for x, y in pairs:
            px, py = self.pt(x, y)
            p0 = self.pt(x, 0)
            d.line([p0, (px, py)], fill=color, width=1 if lw_ghost else lw)
            d.ellipse([px - 3.0, py - 3.0, px + 3.0, py + 3.0], fill=color)
            if labels and x in labels:
                d.text((px, py - 9), labels[x], font=f12, fill=color, anchor="ms")


def panel(box, title, verdict, color, sub, xlim=(-6.6, 6.6), ylim=(0, 1.25)):
    ax = Ax(box, xlim, ylim)
    ax.frame()
    ax.zero()
    d.text((box[0], box[1] - 48), title, font=f14, fill=INK, anchor="la")
    d.text((box[0], box[1] - 28), verdict, font=f13, fill=color, anchor="la")
    d.text((box[0], box[3] + 34), sub, font=f12, fill=GREY, anchor="la")
    return ax


def decay(a, lo, hi, leftward):
    """h[n] = a^n 在 support（n>=0 或 n<=0）上的样点"""
    out = []
    for n in range(lo, hi + 1):
        if leftward and n <= 0:
            out.append((n, float(a) ** n))
        elif (not leftward) and n >= 0:
            out.append((n, float(a) ** n))
    return out


# (a) 0.8^n μ[n]：支撑在 n>=0，等比和收敛
ax = panel((110, 158, 440, 318), "(a) h[n] = 0.8^n μ[n]", "因果：支撑在 n ≥ 0　·　稳定：Σ|h| = 5",
           TEAL, "h[n] = 0, n < 0；Σ|h[n]| = 1/(1−0.8) = 5 < ∞", ylim=(0, 1.16))
ax.xticks(range(-6, 7))
ax.stems([(n, 0.8 ** n) for n in range(0, 7)], TEAL, labels={0: "1", 1: "0.8", 2: "0.64"})
ax.stems([(-n, 0) for n in range(1, 7)], LIGHT, lw=1, lw_ghost=True)

# (b) 2^n μ[n]：支撑在 n>=0，等比和发散
ax = panel((550, 158, 880, 318), "(b) h[n] = 2^n μ[n]", "因果：支撑在 n ≥ 0　·　不稳定：Σ|h| = ∞",
           RUST, "h[n] = 0, n < 0；Σ|h[n]| = Σ 2^n 逐项变大，和发散", ylim=(0, 37))
ax.xticks(range(-6, 7))
ax.stems([(n, 2.0 ** n) for n in range(0, 6)], RUST,
         labels={0: "1", 1: "2", 2: "4", 3: "8", 4: "16", 5: "32"})
ax.stems([(-n, 0) for n in range(1, 7)], LIGHT, lw=1, lw_ghost=True)

# (c) 3^n μ[−n]：支撑在 n<=0，往左衰减，等比和收敛
ax = panel((110, 494, 440, 654), "(c) h[n] = 3^n μ[−n]", "非因果：n < 0 处有值　·　稳定：Σ|h| = 3/2",
           BLUE, "h[n] ≠ 0 于 n ≤ 0；Σ|h[n]| = Σ 3^n (n ≤ 0) = 1/(1−1/3) = 3/2 < ∞", ylim=(0, 1.16))
ax.xticks(range(-6, 7))
ax.stems([(n, 0) for n in range(1, 7)], LIGHT, lw=1, lw_ghost=True)
ax.stems(decay(3.0, -6, 0, leftward=True), BLUE,
         labels={0: "1", -1: "1/3", -2: "1/9", -3: "1/27"})

# (d) μ[−n]：支撑在 n<=0，和发散
ax = panel((550, 494, 880, 654), "(d) h[n] = μ[−n]", "非因果：n < 0 处有值　·　不稳定：Σ|h| = ∞",
           RUST, "h[n] = 1 于 n ≤ 0；Σ|h[n]| 一项一项都是 1，和发散", ylim=(0, 1.3))
ax.xticks(range(-6, 7))
ax.stems([(n, 1.0) for n in range(-6, 1)], RUST)
ax.stems([(n, 0) for n in range(1, 7)], LIGHT, lw=1, lw_ghost=True)

d.text((110, 52), "因果看支撑，稳定看绝对和：两条判据各判各的", font=f15, fill=INK, anchor="la")
d.text((110, 78), "四张图两两成对：上排支撑在 n ≥ 0，下排支撑铺到 n < 0；左列 Σ|h[n]| 收得住，右列收不住。四个组合都出现得到，说明两条性质互不决定", font=f12, fill=GREY, anchor="la")
d.text((110, 710), "判法：先看 n < 0 处有没有非零样点定因果；再把 |h[n]| 逐项加起来看是不是有限值，只有 LTI 系统这两条才等价于因果性与稳定性", font=f12, fill=GREY, anchor="la")

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/LTI系统-因果与稳定-四个冲激响应的支撑与绝对和-本机生成-14.png")
print("saved", img.size)
