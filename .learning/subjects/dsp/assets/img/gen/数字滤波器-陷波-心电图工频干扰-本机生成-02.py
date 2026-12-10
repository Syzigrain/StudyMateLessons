# 心电图：50 Hz 工频干扰与基线漂移，在频域是一条窄峰加一片低频
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1024×470，合成波形，示意数据）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 470
BG = (251, 250, 247)
INK = (32, 36, 40)
CLEAN = (40, 92, 74)
DIRTY = (150, 60, 52)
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

    def xticks(self, vals, fmt, label):
        for v in vals:
            px, py = self.pt(v, self.ylim[0])
            d.line([(px, py), (px, py + 4)], fill=INK, width=1)
            d.text((px, py + 6), fmt(v), font=f12, fill=INK, anchor="ma")
        d.text(((self.x0 + self.x1) / 2, self.y1 + 34), label, font=f13, fill=INK, anchor="ma")

    def yticks(self, vals, fmt):
        for v in vals:
            px, py = self.pt(self.xlim[0], v)
            d.line([(px - 4, py), (px, py)], fill=INK, width=1)
            d.text((px - 7, py), fmt(v), font=f12, fill=INK, anchor="rm")

    def polyline(self, xs, ys, color, width=2):
        pts = [self.pt(x, y) for x, y in zip(xs, ys)]
        d.line(pts, fill=color, width=width, joint="curve")


# ---- 心电波形：P、QRS、T 三个高斯峰叠在一个心动周期里 ----
def ecg(t):
    y = np.zeros_like(t)
    period = 0.8
    for k in range(-1, 6):
        c = 0.12 + k * period
        y += 0.06 * np.exp(-0.5 * ((t - c + 0.18) / 0.030) ** 2)
        y += -0.16 * np.exp(-0.5 * ((t - c + 0.035) / 0.012) ** 2)
        y += 1.00 * np.exp(-0.5 * ((t - c) / 0.011) ** 2)
        y += -0.22 * np.exp(-0.5 * ((t - c - 0.035) / 0.013) ** 2)
        y += 0.22 * np.exp(-0.5 * ((t - c - 0.24) / 0.055) ** 2)
    return y


t = np.linspace(0, 4, 8000)
clean = ecg(t)
dirty = clean + 0.14 * np.sin(2 * np.pi * 0.30 * t) + 0.11 * np.sin(2 * np.pi * 50 * t)

ax_a = Ax((96, 74, 560, 360), (0, 4), (-2.1, 2.9))
ax_a.frame()
ax_a.xticks([0, 1, 2, 3, 4], lambda v: str(int(v)), "时间 t（s）")
ax_a.yticks([], lambda v: "")
ax_a.polyline(t, clean + 1.45, CLEAN, 2)
ax_a.polyline(t, dirty - 1.45, DIRTY, 1)
d.text((214, 90), "干净的心电", font=f14, fill=CLEAN, anchor="la")
d.text((104, 236), "受工频与基线漂移污染", font=f14, fill=DIRTY, anchor="la")
d.text((78, 32), "(a) 时域：干扰叠在每次心跳上", font=f15, fill=INK, anchor="la")

# ---- 频域：低频一片 + 50 Hz 一条窄峰 ----
ax_b = Ax((690, 74, 986, 360), (0, 100), (0, 1.35))
ax_b.frame()
ax_b.xticks([0, 25, 50, 75, 100], lambda v: str(int(v)), "频率 f（Hz）")
ax_b.yticks([0, 0.5, 1], lambda v: f"{v:g}")
f = np.linspace(0, 100, 3000)
low = 0.92 * np.exp(-0.5 * (f / 2.2) ** 2) + 0.30 * np.exp(-0.5 * ((f - 1.2) / 1.6) ** 2) \
    + 0.16 * np.exp(-0.5 * ((f - 3.6) / 1.0) ** 2)
spike = 0.66 * np.exp(-0.5 * ((f - 50) / 0.55) ** 2)
ax_b.polyline(f, np.maximum(low, spike), INK, 2)
px, py = ax_b.pt(6, 0.90)
d.text((px, py), "心搏与基线漂移", font=f13, fill=INK, anchor="lm")
px, py = ax_b.pt(50, 0.88)
d.text((px, py), "50 Hz 工频", font=f14, fill=DIRTY, anchor="ma")
d.text((690, 32), "(b) 频域：一条窄峰就能定位它", font=f15, fill=INK, anchor="la")

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/数字滤波器-陷波-心电图工频干扰-本机生成-02.png")
print("saved", img.size)
