"""生成 lab00 配图：混叠示意（仅依赖 numpy + Pillow）

运行：python plot_aliasing.py
输出：aliasing.png
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = 3  # 超采样倍数，用于抗锯齿
W, H = 1100, 600
img = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(img)


def font(size, bold=False):
    path = ("/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc" if bold
            else "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc")
    return ImageFont.truetype(path, size * S)


X0, X1, Y0, Y1 = 95, 1040, 100, 430
tmax = 6.0                 # 横轴 6 ms
vmin, vmax = -1.3, 1.3     # 纵轴


def PX(t_ms):
    return (X0 + (t_ms / tmax) * (X1 - X0)) * S


def PY(v):
    return (Y0 + (1 - (v - vmin) / (vmax - vmin)) * (Y1 - Y0)) * S


GRAY = (215, 215, 215)
BLUE = (40, 90, 200)
RED = (205, 45, 45)
GREEN = (30, 150, 90)
INK = (45, 45, 45)

# ---- 标题
d.text((X0 * S, 28 * S), "混叠：1 kHz 正弦以 1.5 kHz 采样", font=font(26, True), fill=INK)
d.text((X0 * S, 66 * S), "采样点与 500 Hz 正弦完全重合 —— 采样之后，这两个信号无法区分",
       font=font(15), fill=(110, 110, 110))

# ---- 网格
for v in (-1, -0.5, 0, 0.5, 1):
    y = PY(v)
    d.line([(PX(0), y), (PX(tmax), y)], fill=GRAY, width=1 * S)
for t in range(0, 7):
    x = PX(float(t))
    d.line([(x, PY(vmin)), (x, PY(vmax))], fill=GRAY, width=1 * S)

# ---- 坐标轴
d.line([(PX(0), PY(0)), (PX(tmax), PY(0))], fill=INK, width=2 * S)
d.line([(PX(0), PY(vmin)), (PX(0), PY(vmax))], fill=INK, width=2 * S)

# ---- 刻度文字
for t in range(0, 7):
    d.text((PX(float(t)) - 4 * S, PY(0) + 10 * S), str(t), font=font(14), fill=INK)
for v, label in ((-1, "-1"), (-0.5, "-0.5"), (0, "0"), (0.5, "0.5"), (1, "1")):
    d.text((PX(0) - 40 * S, PY(v) - 8 * S), label, font=font(14), fill=INK)
d.text(((X0 + X1) / 2 * S - 30 * S, 452 * S), "t / ms", font=font(16), fill=INK)
d.text((22 * S, PY(0.95)), "x(t)", font=font(16), fill=INK)

# ---- 曲线
tt = np.linspace(0, tmax, 6000)
blue = [1.0 * np.cos(2 * np.pi * tt)]
pts_blue = [(PX(t), PY(v)) for t, v in zip(tt, blue[0])]
d.line(pts_blue, fill=BLUE, width=3 * S, joint="curve")

green_pts = [(PX(t), PY(np.cos(np.pi * t))) for t in tt]
# 手动画虚线
for i in range(0, len(green_pts) - 1, 12):
    d.line([green_pts[i], green_pts[min(i + 6, len(green_pts) - 1)]], fill=GREEN, width=3 * S)

# ---- 采样点
ts = np.arange(0, tmax + 1e-9, 1 / 1.5)
for t in ts:
    v = np.cos(2 * np.pi * t)
    d.line([(PX(t), PY(0)), (PX(t), PY(v))], fill=(235, 170, 170), width=2 * S)
    r = 7 * S
    d.ellipse([PX(t) - r, PY(v) - r, PX(t) + r, PY(v) + r],
              fill=RED, outline="white", width=2 * S)

# ---- 图例（放在图外下方，一行三项）
entries = [(BLUE, "1 kHz 连续正弦 cos(2π·1000t)"),
           (GREEN, "500 Hz 正弦 cos(2π·500t)（虚线）"),
           (RED, "1.5 kHz 采样点（fs < 2·f0）")]
xpos = [X0, 415, 745]
for (color, label), lx in zip(entries, xpos):
    lx = lx * S
    ly = 520 * S
    if color == RED:
        d.ellipse([lx, ly - 6 * S, lx + 13 * S, ly + 7 * S], fill=RED, outline="white", width=2 * S)
    else:
        d.line([(lx, ly), (lx + 28 * S, ly)], fill=color, width=4 * S)
    d.text((lx + 38 * S, ly - 9 * S), label, font=font(14), fill=INK)

img.resize((W, H), Image.LANCZOS).save("./aliasing.png")
print("saved aliasing.png")
