# 同一个 X(z) 配三个不同的收敛域，得到三条不同的序列
# X(z) = 1/((1-0.8z^-1)(1-1.25z^-1))，极点在 0.8 与 1.25
# 运行：用 DSH 自带 Python（含 Pillow）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×900）
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 900
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (205, 202, 195)
GREY = (120, 118, 112)
TEAL = (40, 92, 74)
PLUM = (128, 70, 110)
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


def arc_circle(cx, cy, r, color, width=1, dash=6, gap=5):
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
text(28, 16, "同一个 X(z) 配三个不同的收敛域，得到三条不同的序列", f15)
text(28, 40, "X(z) = 1 / [ (1 − 0.8z^-1)(1 − 1.25z^-1) ]，两个极点在 z = 0.8 与 z = 1.25", f12, GREY)

ROW_TOP = [78, 328, 578]
ROW_H = 250
CX, HALF, SCALE = 140, 98, 60
R1, R2 = 0.8 * SCALE, 1.25 * SCALE   # 54.4, 85
BASE_OFF = 150
VSCALE = 19
N_MIN, N_MAX = -7, 7
PX0, PX1 = 340, 942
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
    d.line([cx + HALF - 14, cy - 3, cx + HALF, cy], fill=INK, width=1)
    d.line([cx + HALF - 14, cy + 3, cx + HALF, cy], fill=INK, width=1)
    d.line([cx - 3, cy - HALF + 14, cx, cy - HALF], fill=INK, width=1)
    d.line([cx + 3, cy - HALF + 14, cx, cy - HALF], fill=INK, width=1)
    text(cx + HALF - 4, cy - 15, "Re", f10, GREY, "ra")
    text(cx + 5, cy - HALF + 3, "Im", f10, GREY, "la")
    # 单位圆与两条极点圆
    arc_circle(cx, cy, SCALE, GREY, 1)
    arc_circle(cx, cy, R1, PLUM, 1)
    arc_circle(cx, cy, R2, PLUM, 1)
    # 收敛域边界：画在极点所在圆上
    if roc in ("out", "ring"):
        d.arc([cx - R2, cy - R2, cx + R2, cy + R2], 0, 360, fill=TEAL, width=2)
    if roc in ("in", "ring"):
        d.arc([cx - R1, cy - R1, cx + R1, cy + R1], 0, 360, fill=TEAL, width=2)
    # 极点
    cross(cx + R1, cy)
    cross(cx + R2, cy)
    text(cx + R1, cy + 7, "0.8", f10, GREY, "ma")
    text(cx + R2, cy + 7, "1.25", f10, GREY, "ma")
    text(cx - SCALE + 2, cy + 6, "1", f10, GREY, "la")
    return cx, cy


def stems(base, xs, label):
    # 零线
    d.line([PX0 - 6, base, PX1 + 6, base], fill=GHOST, width=1)
    d.line([n_x(0), base - 100, n_x(0), base + 16], fill=GHOST, width=1)
    for n in range(N_MIN, N_MAX + 1):
        v = xs(n)
        if abs(v) < 1e-12:
            continue
        x = n_x(n)
        d.line([x, base, x, v_y(base, v)], fill=TEAL, width=2)
        yy = v_y(base, v)
        d.ellipse([x - 3, yy - 3, x + 3, yy + 3], fill=TEAL)
    for n in (N_MIN, -4, 0, 4, N_MAX):
        text(n_x(n), base + 8, str(n), f10, GREY, "ma")
    text(PX1 + 8, base - 10, "n", f11, GREY, "la")
    text(PX0, base - 104, label, f12)


def s1(n):
    return 0.8 ** n + 1.25 ** n if n >= 0 else 0.0


def s2(n):
    return 0.8 ** n if n >= 0 else -(1.25 ** n)


def s3(n):
    return -(0.8 ** n + 1.25 ** n) if n < 0 else 0.0


rows = [
    ("out", "ROC：|z| > 1.25，含 z = ∞", s1, "x[n] = (0.8^n + 1.25^n) μ[n]（右边、因果）"),
    ("ring", "ROC：0.8 < |z| < 1.25，0 与 ∞ 都不含", s2, "x[n] = 0.8^n μ[n] − 1.25^n μ[−n−1]（双边）"),
    ("in", "ROC：|z| < 0.8，含 z = 0", s3, "x[n] = −(0.8^n + 1.25^n) μ[−n−1]（左边、反因果）"),
]

for i, (roc, roc_text, xs, label) in enumerate(rows):
    top = ROW_TOP[i]
    cx, cy = zpanel(top, roc)
    text(CX - HALF, cy + HALF + 8, roc_text, f11, INK)
    text(PX0, top + 10, label, f12, INK)
    stems(top + BASE_OFF, xs, "x[n]")

text(28, H - 34, "三条序列的 z 变换表达式完全相同；分开它们的只有收敛域。", f11, GREY)

out = "/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/收敛域-z平面-同一变换式三种收敛域对应三条序列-本机生成-22.png"
img.save(out)
print(out, img.size)
