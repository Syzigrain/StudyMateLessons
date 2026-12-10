# 四类信号：时间与振幅各自连续/离散，波形上怎么一眼看出来
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（960×700，示意波形）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 960, 700
BG = (251, 250, 247)
INK = (32, 36, 40)
LIGHT = (206, 204, 198)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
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

    def xticks(self, vals, fmt, label=None):
        for v in vals:
            px, py = self.pt(v, self.ylim[0])
            d.line([(px, py), (px, py + 4)], fill=INK, width=1)
            d.text((px, py + 6), fmt(v), font=f12, fill=INK, anchor="ma")
        if label:
            d.text(((self.x0 + self.x1) / 2, self.y1 + 34), label, font=f13, fill=INK, anchor="ma")

    def yticks(self, vals, fmt):
        for v in vals:
            px, py = self.pt(self.xlim[0], v)
            d.line([(px - 4, py), (px, py)], fill=INK, width=1)
            d.text((px - 7, py), fmt(v), font=f12, fill=INK, anchor="rm")

    def polyline(self, xs, ys, color, width=2):
        d.line([self.pt(x, y) for x, y in zip(xs, ys)], fill=color, width=width, joint="curve")

    def dots(self, xs, ys, color, r=3.0):
        for x, y in zip(xs, ys):
            px, py = self.pt(x, y)
            d.ellipse([px - r, py - r, px + r, py + r], fill=color)


def signal(t):
    return 0.85 * np.sin(2 * np.pi * 1.6 * t) + 0.22 * np.sin(2 * np.pi * 4.8 * t + 0.6)


T = 0.05
tk = np.arange(0, 2.0001, T)
yk = signal(tk)
qk = np.round(yk / 0.4) * 0.4          # 量化到 0.4 的整数倍
tc = np.linspace(0, 2, 2000)

panels = [
    ("(a) 模拟信号", "时间连续 · 振幅连续", (100, 96, 470, 300), TEAL),
    ("(b) 采样数据信号", "时间离散 · 振幅连续　本课主要研究", (560, 96, 930, 300), TEAL),
    ("(c) 数字信号", "时间离散 · 振幅离散", (100, 446, 470, 650), BLUE),
    ("(d) 量化矩形信号", "时间连续 · 振幅离散", (560, 446, 930, 650), PLUM),
]
for title, sub, box, color in panels:
    ax = Ax(box, (0, 2), (-1.15, 1.15))
    ax.frame()
    d.text((box[0], box[1] - 44), title, font=f15, fill=INK, anchor="la")
    d.text((box[0], box[1] - 24), sub, font=f12, fill=(120, 118, 112), anchor="la")

# (a) 连续曲线
ax = Ax(panels[0][2], (0, 2), (-1.15, 1.15))
ax.xticks([0, 0.5, 1, 1.5, 2], lambda v: f"{v:g}", "时间 t（s）")
ax.yticks([-1, 0, 1], lambda v: f"{v:g}")
ax.polyline(tc, signal(tc), TEAL, 2)

# (b) 采样点
ax = Ax(panels[1][2], (0, 2), (-1.15, 1.15))
ax.xticks([0, 0.5, 1, 1.5, 2], lambda v: f"{v:g}", "时间 t（s）")
ax.polyline(tc, signal(tc), (214, 210, 200), 1)
ax.dots(tk, yk, TEAL)

# (c) 量化后的采样点
ax = Ax(panels[2][2], (0, 2), (-1.15, 1.15))
ax.xticks([0, 0.5, 1, 1.5, 2], lambda v: f"{v:g}", "时间 t（s）")
ax.yticks([-1, 0, 1], lambda v: f"{v:g}")
for lev in np.arange(-0.8, 0.81, 0.4):
    py = ax.pt(0, lev)[1]
    d.line([(ax.x0, py), (ax.x1, py)], fill=LIGHT, width=1)
ax.dots(tk, qk, BLUE)

# (d) 采样保持阶梯
ax = Ax(panels[3][2], (0, 2), (-1.15, 1.15))
ax.xticks([0, 0.5, 1, 1.5, 2], lambda v: f"{v:g}", "时间 t（s）")
for k in range(tk.size - 1):
    px0, py = ax.pt(tk[k], qk[k])
    px1, _ = ax.pt(tk[k + 1], qk[k])
    d.line([(px0, py), (px1, py)], fill=PLUM, width=2)
    d.line([(px1, py), (px1, ax.pt(tk[k + 1], qk[k + 1])[1])], fill=PLUM, width=2)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/离散时间信号-分类-时间振幅连续性四联波形-本机生成-03.png")
print("saved", img.size)
