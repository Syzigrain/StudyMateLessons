# N 点 DFT：把 DTFT 的连续谱在 N 个等间隔频点上取样，等价于把时域序列以 N 为周期延拓
# 运行：用 DSH 自带 Python（含 numpy、Pillow）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×620）
# 示例：x[n] = {1, 0.5, −0.3, 0.8}，0 ≤ n ≤ 3；补零到 N = 8 后取 8 点 DFT
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 620
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (196, 193, 186)
LIGHT = (224, 221, 214)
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

    def xticks(self, vals, labels, f=f13):
        for v, s in zip(vals, labels):
            px, py = self.pt(v, self.ylim[0])
            d.line([(px, py), (px, py + 5)], fill=INK, width=1)
            d.text((px, py + 9), s, font=f, fill=INK, anchor="ma")

    def yticks(self, vals, labels):
        for v, s in zip(vals, labels):
            px, py = self.pt(self.xlim[0], v)
            d.line([(px - 5, py), (px, py)], fill=INK, width=1)
            d.text((px - 9, py), s, font=f12, fill=INK, anchor="rm")

    def curve(self, xs, ys, color, width=2):
        d.line([self.pt(x, y) for x, y in zip(xs, ys)], fill=color, width=width, joint="curve")

    def stem(self, x, y, color, top=INK, r=4, width=2):
        px, py = self.pt(x, y)
        _, p0 = self.pt(x, 0)
        d.line([(px, p0), (px, py)], fill=color, width=width)
        d.ellipse([px - r, py - r, px + r, py + r], fill=color, outline=top)


x = np.array([1.0, 0.5, -0.3, 0.8])
L = 4
N = 8


def dtft(w):
    return sum(x[n] * np.exp(-1j * w * n) for n in range(L))


ws = np.linspace(-2 * np.pi, 2 * np.pi, 1600)
mags = np.abs(dtft(ws))
ymax = 2.8

# ---------------- (a) 连续谱与 N 个频点 ----------------
box = (120, 100, 940, 316)
ax = Ax(box, (-2 * np.pi, 2 * np.pi), (0, ymax))
for a, b in ((-2, -1), (0, 1)):
    d.rectangle([ax.pt(a * np.pi, ymax)[0], box[1], ax.pt(b * np.pi, 0)[0], box[3]], fill=BAND)
ax.frame()
ax.xticks([-2 * np.pi, -np.pi, 0, np.pi, 2 * np.pi], ["−2π", "−π", "0", "π", "2π"])
ax.yticks([0, 1, 2], ["0", "1", "2"])
ax.curve(ws, mags, BLUE)

for k in range(-N, N):
    wk = 2 * np.pi * k / N
    ax.stem(wk, abs(dtft(wk)), PLUM, r=3, width=1)

# 谱线间隔标注
wa, wb = 0.0, 2 * np.pi / N
pax, pay = ax.pt(wa, 2.55)
pbx, pby = ax.pt(wb, 2.55)
d.line([(pax, pay), (pbx, pby)], fill=PLUM, width=1)
d.line([(pax, pay - 4), (pax, pay + 4)], fill=PLUM, width=1)
d.line([(pbx, pby - 4), (pbx, pby + 4)], fill=PLUM, width=1)
rich((pax + pbx) / 2, pay - 20, [("谱线间隔 2π/N", None)], font=f12, fill=PLUM, anchor="ma")
rich(box[0] - 4, box[1] - 32, [("(a) DTFT 的连续谱，与 N = 8 个等间隔频点上的取值", None)], font=f15, fill=INK)
rich(box[2], box[1] - 32, [("浅色列是一个周期", None)], font=f12, fill=GREY, anchor="ra")
rich(box[0] + 8, box[1] + 6, [("|X(e", None), ("jω", "sup"), (")|", None), ("  蓝线：连续谱", None)],
     font=f12, fill=GREY)

# ---------------- (b) 时域周期延拓 ----------------
box = (120, 414, 940, 540)
ax2 = Ax(box, (-8.6, 15.6), (-0.55, 1.35))
d.rectangle([ax2.pt(-0.45, 1.35)[0], box[1], ax2.pt(7.45, 0)[0], ax2.pt(0, 0)[1]], fill=BAND)
ax2.frame()
ax2.xticks(list(range(-8, 16, 2)), [str(v) for v in range(-8, 16, 2)], f=f11)
ax2.yticks([0, 1], ["0", "1"])
d.line([(box[0], ax2.pt(0, 0)[1]), (box[2], ax2.pt(0, 0)[1])], fill=INK, width=1)

for n in range(-8, 16):
    m = n % N
    val = x[m] if m < L else 0.0
    if 0 <= n <= N - 1:
        ax2.stem(n, val, TEAL, r=4, width=2)
    else:
        ax2.stem(n, val, GHOST, top=GREY, r=4, width=2)

rich(box[0] - 4, box[1] - 32, [("(b) 频域取样带来的时域周期延拓：整条序列以 N = 8 为周期重复", None)], font=f15, fill=INK)
rich(ax2.pt(3.5, 0)[0], ax2.pt(0, 1.26)[1], [("0 ≤ n ≤ N−1：主值区间", None)], font=f12, fill=TEAL, anchor="ma")
rich(ax2.pt(-8.4, 1.30)[0], ax2.pt(0, 1.30)[1], [("N 点 DFT 只算主值这一段，变换时按周期序列对待", None)], font=f11, fill=GREY)

# ---------------- 页脚 ----------------
rich(120, 40, [("N 点 DFT = DTFT 在 ", None), ("ω", None), ("k", "sub"), (" = 2πk/N 上的 N 个取值", None),
               ("，等价于把 x[n] 以 N 为周期延拓后取一个周期", None)], font=f15, fill=INK)
rich(120, 586, [("示例 x[n] = {1, 0.5, −0.3, 0.8}（L = 4），补零到 N = 8；频点上的紫点就是这 8 个 DFT 值。", None)],
     font=f12, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/离散傅里叶变换-频谱取样-周期延拓与主值区间-本机生成-18.png")
print("ok")
