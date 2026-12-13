# 补零只加密谱线、不改频率分辨率：同一段 16 点数据做 16 点与 64 点 DFT
# 运行：用 DSH 自带 Python（含 numpy、Pillow）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×560）
# 示例：x[n] = cos(3πn/8)，0 ≤ n ≤ 15（L = 16），N = 16 与 N = 64（补零到 64）两点数各算一次
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 575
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

    def stem(self, x, y, color, top=INK, r=3, width=2):
        px, py = self.pt(x, y)
        _, p0 = self.pt(x, 0)
        d.line([(px, p0), (px, py)], fill=color, width=width)
        d.ellipse([px - r, py - r, px + r, py + r], fill=color, outline=top)

    def dashed_v(self, x, color, dash=5, gap=4):
        px = self.pt(x, 0)[0]
        y = self.y0
        while y < self.y1:
            d.line([(px, y), (px, min(y + dash, self.y1))], fill=color, width=1)
            y += dash + gap

    def bracket(self, xa, xb, y, color, width=1):
        pa, py = self.pt(xa, y)
        pb, _ = self.pt(xb, y)
        d.line([(pa, py), (pb, py)], fill=color, width=width)
        d.line([(pa, py - 4), (pa, py + 4)], fill=color, width=width)
        d.line([(pb, py - 4), (pb, py + 4)], fill=color, width=width)


L = 16
x = np.array([np.cos(3 * np.pi * n / 8) for n in range(L)])
wz = np.linspace(0, np.pi, 1600)


def mag(w):
    return abs(sum(x[n] * np.exp(-1j * w * n) for n in range(L)))


mags = np.array([mag(w) for w in wz])
ymax = 9.2
N16 = 16
N64 = 64


def panel(box, N, label, note, bin_marks):
    ax = Ax(box, (0, np.pi), (0, ymax))
    ax.frame()
    ax.xticks([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi],
              ["0", "π/4", "π/2", "3π/4", "π"])
    ax.yticks([0, 4, 8], ["0", "4", "8"])
    ax.curve(wz, mags, BLUE, width=2)

    # 主瓣区间：零点在 π/4 与 π/2
    d.rectangle([ax.pt(np.pi / 4, ymax)[0], box[1], ax.pt(np.pi / 2, 0)[0], box[3]], fill=BAND)
    ax.dashed_v(np.pi / 4, GHOST)
    ax.dashed_v(np.pi / 2, GHOST)

    for k in range(0, N // 2 + 1):
        wk = 2 * np.pi * k / N
        ax.stem(wk, mag(wk), PLUM, r=3, width=2)

    # 主瓣宽度括注
    ax.bracket(np.pi / 4, np.pi / 2, 8.35, INK)
    rich(ax.pt(3 * np.pi / 8, 8.35)[0], ax.pt(0, 8.35)[1] - 16,
         [("主瓣宽 4π/L = π/4", None)], font=f11, fill=INK, anchor="ma")

    # 一根间隔的括注（放在谱线稀疏的空处）
    ax.bracket(*bin_marks, 1.6, PLUM)
    rich(ax.pt((bin_marks[0] + bin_marks[1]) / 2, 1.6)[0], ax.pt(0, 1.6)[1] - 20,
         [("一个间隔", None)], font=f10, fill=PLUM, anchor="ma")

    rich(box[0] - 4, box[1] - 30, [(label, None)], font=f15, fill=INK)
    rich(box[2], box[1] - 28, [(note, None)], font=f12, fill=GREY, anchor="ra")
    return ax


panel((148, 118, 940, 258), N16, "(a) N = 16：不补零，谱线间隔 2π/16 = π/8",
      "主瓣只跨 2 个间隔", (0.0, 2 * np.pi / N16))
panel((148, 372, 940, 500), N64, "(b) N = 64：补零到 64 点，谱线间隔 2π/64 = π/32",
      "同一个主瓣跨 8 个间隔", (2 * np.pi * 20 / N64, 2 * np.pi * 21 / N64))

rich(148, 40, [("同一段 ", None), ("L", None), (" = 16 的数据，只把 DFT 点数从 16 加到 64", None)],
     font=f15, fill=INK)
rich(148, 62, [("蓝线是这条序列的连续谱，两格里的谱线都落在它上面；主瓣宽度 4π/L 一点没变", None)],
     font=f12, fill=GREY)

rich(148, 548, [("谱线间隔由 DFT 点数 N 定，频率分辨率由数据长度 L 定；补零只加谱线、不加分辨率。", None)],
     font=f12, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/离散傅里叶变换-补零加密谱线-谱线间隔与分辨率-本机生成-19.png")
print("ok")
