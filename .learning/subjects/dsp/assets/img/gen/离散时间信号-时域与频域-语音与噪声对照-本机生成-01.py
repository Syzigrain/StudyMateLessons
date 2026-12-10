# 手机通话录音：语音与噪声在时域叠在一起、在频域分开
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1024×420，示意数据，非真实测量）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 420
BG = (251, 250, 247)
INK = (32, 36, 40)
GRID = (206, 204, 198)
SPEECH = (176, 84, 42)
NOISE = (70, 96, 140)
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


# ---- (a) 时域：语音（3 个音节包络内的多频成分）+ 宽带噪声 ----
ax_a = Ax((78, 70, 520, 332), (0, 40), (-1.15, 1.15))
t = np.linspace(0, 40, 4000)  # ms
env = np.zeros_like(t)
for c, amp in ((10, 1.0), (21, 0.9), (31, 0.75)):
    env += amp * np.exp(-0.5 * ((t - c) / 4.0) ** 2)
carrier = (np.sin(2 * np.pi * 0.22 * t) + 0.55 * np.sin(2 * np.pi * 0.66 * t + 1.0)
           + 0.35 * np.sin(2 * np.pi * 1.32 * t + 2.0) + 0.22 * np.sin(2 * np.pi * 2.2 * t))
voice = 0.55 * env * carrier
rng = np.random.default_rng(7)
noise = 0.16 * rng.standard_normal(t.size) + 0.10 * np.sin(2 * np.pi * 0.40 * t)
x = np.clip(voice + noise, -1.12, 1.12)
ax_a.frame()
d.text((40, (70 + 332) / 2), "幅度", font=f13, fill=INK, anchor="mm")
ax_a.xticks([0, 10, 20, 30, 40], lambda v: str(int(v)), "时间 t（ms）")
ax_a.yticks([-1, 0, 1], lambda v: f"{int(v)}")
ax_a.polyline(t, x, INK, 1)
px, py = ax_a.pt(21, 1.05)
d.text((px, py), "语音", font=f14, fill=SPEECH, anchor="ma")
px, py = ax_a.pt(5.5, -0.85)
d.text((px, py), "噪声", font=f14, fill=NOISE, anchor="ma")
d.text((78, 30), "(a) 时域：两种成分叠成一条线", font=f15, fill=INK, anchor="la")

# ---- (b) 频域：语音谱峰 + 噪声底 + 一条窄带干扰 ----
ax_b = Ax((628, 70, 990, 332), (0, 8), (0, 1.0))
ax_b.frame()
f = np.linspace(0, 8, 2000)


def peak(center, height, width):
    return height * np.exp(-0.5 * ((f - center) / width) ** 2)


speech_spec = peak(0.22, 0.90, 0.05) + peak(0.66, 0.72, 0.08) + peak(1.32, 0.55, 0.12) + peak(2.20, 0.34, 0.16)
speech_spec += peak(3.1, 0.18, 0.22)
ax_b.polyline(f, speech_spec, SPEECH, 2)
ax_b.polyline([0, 8], [0.22, 0.22], NOISE, 2)
narrow = 0.50 * np.exp(-0.5 * ((f - 0.40) / 0.035) ** 2)
ax_b.polyline(f, narrow, NOISE, 2)
ax_b.xticks([0, 2, 4, 6, 8], lambda v: str(int(v)), "频率 f（kHz）")
ax_b.yticks([0, 0.5, 1], lambda v: f"{v:g}")
px, py = ax_b.pt(1.7, 0.80)
d.text((px, py), "语音谱峰", font=f14, fill=SPEECH, anchor="ma")
px, py = ax_b.pt(5.55, 0.30)
d.text((px, py), "宽带噪声底", font=f14, fill=NOISE, anchor="ma")
px, py = ax_b.pt(0.40, 0.56)
d.text((px + 18, py), "窄带干扰", font=f14, fill=NOISE, anchor="lm")
d.text((628, 30), "(b) 频域：两类成分各占一片", font=f15, fill=INK, anchor="la")

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/离散时间信号-时域与频域-语音与噪声对照-本机生成-01.png")
print("saved", img.size)
