# 同一个 H(z) 配三个不同的收敛域：因果与稳定各要一个，给出的 h[n] 也不一样
# H(z) = 1/(1-0.5z^-1) + 1/(1+2z^-1)，极点在 z = 0.5 与 z = -2
# 运行：/home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×880）
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 880
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (205, 202, 195)
GREY = (120, 118, 112)
TEAL = (40, 92, 74)
PLUM = (128, 70, 110)
ORANGE = (196, 110, 40)
FILL = (206, 226, 244)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
f10 = ImageFont.truetype(FONT_PATH, 10)
f11 = ImageFont.truetype(FONT_PATH, 11)
f12 = ImageFont.truetype(FONT_PATH, 12)
f13 = ImageFont.truetype(FONT_PATH, 13)
f15 = ImageFont.truetype(FONT_PATH, 15)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def disc(cx, cy, r, fill):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)


def dash_circle(cx, cy, r, color, width=1, dash=6, gap=5):
    circ = 2 * math.pi * r
    step = dash + gap
    n = max(1, int(circ / step))
    for i in range(n):
        a0 = 360.0 * i / n
        a1 = a0 + 360.0 * dash / circ
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=color, width=width)


def cross(cx, cy, r=4, color=INK, width=2):
    d.line([cx - r, cy - r, cx + r, cy + r], fill=color, width=width)
    d.line([cx - r, cy + r, cx + r, cy - r], fill=color, width=width)


def text(x, y, s, font=f12, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


# ---------- 标题 ----------
text(28, 16, "同一个 H(z) 的三个收敛域：因果与稳定各要一个", f15)
text(28, 40, "H(z) = 1 / (1 − 0.5z^-1) + 1 / (1 + 2z^-1)，极点在 z = 0.5 与 z = −2", f12, GREY)

ROW_TOP = [74, 322, 570]
CX, HALF, SCALE = 148, 100, 42
R1, R2 = 0.5 * SCALE, 2.0 * SCALE     # 21 / 84
UNIT = 1.0 * SCALE
BASE_OFF = 152
VSCALE = 10
CLIP = 8.4
N_MIN, N_MAX = -6, 6
PX0, PX1 = 338, 944
DX = (PX1 - PX0) / (N_MAX - N_MIN)


def n_x(n):
    return PX0 + (n - N_MIN) * DX


def v_y(base, v):
    return base - v * VSCALE


def zpanel(top, roc):
    """roc: 'out' | 'ring' | 'in'"""
    cx, cy = CX, top + 118
    d.rectangle([cx - HALF, cy - HALF, cx + HALF, cy + HALF], fill=BG, outline=GHOST)
    if roc == "out":
        d.rectangle([cx - HALF + 1, cy - HALF + 1, cx + HALF - 1, cy + HALF - 1], fill=FILL)
        disc(cx, cy, R2, BG)
    elif roc == "ring":
        disc(cx, cy, R2, FILL)
        disc(cx, cy, R1, BG)
    else:
        disc(cx, cy, R1, FILL)
    # 坐标轴
    d.line([cx - HALF, cy, cx + HALF, cy], fill=INK, width=1)
    d.line([cx, cy - HALF, cx, cy + HALF], fill=INK, width=1)
    d.line([cx + HALF - 12, cy - 3, cx + HALF, cy], fill=INK, width=1)
    d.line([cx + HALF - 12, cy + 3, cx + HALF, cy], fill=INK, width=1)
    d.line([cx - 3, cy - HALF + 12, cx, cy - HALF], fill=INK, width=1)
    d.line([cx + 3, cy - HALF + 12, cx, cy - HALF], fill=INK, width=1)
    text(cx + 5, cy - HALF + 4, "Im", f10, GREY, "la")
    text(cx + HALF - 8, cy + 6, "Re", f10, GREY, "ra")
    # 极点圆、单位圆
    dash_circle(cx, cy, R1, PLUM, 1)
    dash_circle(cx, cy, R2, PLUM, 1)
    d.arc([cx - UNIT, cy - UNIT, cx + UNIT, cy + UNIT], 0, 360, fill=ORANGE, width=1)
    # 收敛域边界画在极点所在圆上
    if roc in ("out", "ring"):
        d.arc([cx - R2, cy - R2, cx + R2, cy + R2], 0, 360, fill=TEAL, width=2)
    if roc in ("in", "ring"):
        d.arc([cx - R1, cy - R1, cx + R1, cy + R1], 0, 360, fill=TEAL, width=2)
    # 极点
    cross(cx + R1, cy)
    cross(cx - R2, cy)
    text(cx + R1 + 5, cy - 13, "0.5", f10, GREY, "la")
    text(cx - R2 - 5, cy - 13, "−2", f10, GREY, "ra")
    text(cx, cy - UNIT - 13, "单位圆 |z| = 1", f10, ORANGE, "ma")
    return cx, cy


def stems(base, xs, ns):
    d.line([PX0 - 8, base, PX1 + 8, base], fill=GHOST, width=1)
    d.line([n_x(0), base - CLIP * VSCALE - 8, n_x(0), base + 22], fill=GHOST, width=1)
    for n in ns:
        v = xs(n)
        if abs(v) < 1e-12:
            continue
        x = n_x(n)
        clipped = abs(v) > CLIP
        vv = CLIP if v > 0 else -CLIP
        d.line([x, base, x, v_y(base, vv)], fill=TEAL, width=2)
        yy = v_y(base, vv)
        if clipped:
            # 箭头：这一支还在往外长
            up = 1 if v > 0 else -1
            d.polygon([(x, yy - 6 * up), (x - 4, yy + 2 * up), (x + 4, yy + 2 * up)], fill=TEAL)
        else:
            d.ellipse([x - 3, yy - 3, x + 3, yy + 3], fill=TEAL)
    for n in range(N_MIN, N_MAX + 1):
        if n % 2 == 0:
            text(n_x(n), base + 6, str(n), f10, GREY, "ma")
    text(PX1 + 10, base - 6, "n", f11, GREY, "la")


def causal(n):
    return 0.5 ** n + (-2.0) ** n if n >= 0 else 0.0


def ring(n):
    if n >= 0:
        return 0.5 ** n
    return -((-2.0) ** n)


def anticausal(n):
    return -(0.5 ** n) - ((-2.0) ** n) if n < 0 else 0.0


rows = [
    (
        "out",
        "ROC：|z| > 2，含 z = ∞",
        causal,
        range(0, 4),
        "h[n] = (0.5)^n μ[n] + (−2)^n μ[n]",
        "因果；极点 −2 在单位圆外 → 不稳定",
    ),
    (
        "ring",
        "ROC：0.5 < |z| < 2，含单位圆",
        ring,
        range(N_MIN, N_MAX + 1),
        "h[n] = (0.5)^n μ[n] − (−2)^n μ[−n−1]",
        "稳定；n < 0 也有样点 → 非因果",
    ),
    (
        "in",
        "ROC：|z| < 0.5，含 z = 0",
        anticausal,
        range(-3, 0),
        "h[n] = −(0.5)^n μ[−n−1] − (−2)^n μ[−n−1]",
        "非因果；不含单位圆 → 不稳定",
    ),
]

for i, (roc, roc_text, xs, ns, formula, verdict) in enumerate(rows):
    top = ROW_TOP[i]
    cx, cy = zpanel(top, roc)
    text(CX - HALF, cy + HALF + 7, roc_text, f11, INK)
    text(PX0, top + 6, formula, f12, INK)
    text(PX0, top + 26, verdict, f12, PLUM)
    stems(top + BASE_OFF, xs, ns)
    if i == 0:
        text(PX0 + 4 * DX + 12, top + BASE_OFF - CLIP * VSCALE - 6, "2^n 继续增长", f10, GREY, "la")
    if i == 2:
        text(PX0 - 4, top + BASE_OFF - CLIP * VSCALE - 8, "往 n < 0 增长", f10, GREY, "la")

text(28, H - 30, "H(z) 的式子一字不改；三种收敛域给出三条 h[n]，因果与稳定各只能挑中其中一种。", f11, GREY)

out = "/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/系统函数-同一个系统函数三种收敛域-因果与稳定结论-本机生成-23.png"
img.save(out)
print(out, img.size)
