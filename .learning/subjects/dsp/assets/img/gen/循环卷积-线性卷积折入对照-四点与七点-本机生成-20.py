# 4 点圆周卷积把线性卷积的后三点折回前三点；7 点时不再折，两者相等
# 运行：用 DSH 自带 Python（含 numpy、Pillow）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×690）
# 数值：x = {1,2,0,1}，h = {2,2,1,1}；y_L = {2,6,5,5,4,1,1}（长 7）
#       N=4 时 y_C = {6,7,6,5} = y_L[0..3] + y_L[4..6]；N=7 时 y_C = y_L
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 690
BG = (251, 250, 247)
INK = (32, 36, 40)
LIGHT = (224, 221, 214)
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


def text(x, y, s, font=f12, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


yL = [2, 6, 5, 5, 4, 1, 1]
yC4 = [6, 7, 6, 5]
sums = ["2 + 4", "6 + 1", "5 + 1", "5"]
UNIT = 26


def stem(x, baseline, v, unit, color, r=4):
    top = baseline - v * unit
    d.line([(x, baseline), (x, top)], fill=color, width=2)
    d.ellipse([x - r, top - r, x + r, top + r], fill=color, outline=INK)
    return top


def row(x0, x1, baseline, values, unit, color):
    n = len(values)
    step = (x1 - x0) / n
    xs = []
    d.line([(x0 - 16, baseline), (x1 + 12, baseline)], fill=INK, width=2)
    for i, v in enumerate(values):
        px = x0 + step * (i + 0.5)
        top = stem(px, baseline, v, unit, color)
        text(px, top - 21, str(v), font=f13, fill=color, anchor="ma")
        text(px, baseline + 8, str(i), font=f12, fill=GREY, anchor="ma")
        xs.append(px)
    return xs, step


def bracket(xa, xb, y, color):
    d.line([(xa, y), (xb, y)], fill=color, width=1)
    d.line([(xa, y - 6), (xa, y)], fill=color, width=1)
    d.line([(xb, y - 6), (xb, y)], fill=color, width=1)


def dashed_curve(p0, p1, ctrl, color, dashes=6, gap=5):
    pts = []
    for t in range(0, 101):
        u = t / 100
        bx = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * ctrl[0] + u ** 2 * p1[0]
        by = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * ctrl[1] + u ** 2 * p1[1]
        pts.append((bx, by))
    acc, on = 0.0, True
    prev = pts[0]
    run = dashes
    for p in pts[1:]:
        seg = ((p[0] - prev[0]) ** 2 + (p[1] - prev[1]) ** 2) ** 0.5
        if on:
            d.line([prev, p], fill=color, width=2)
        run -= seg
        if run <= 0:
            on = not on
            run = gap if not on else dashes
        prev = p
    # 箭头
    dx, dy = p1[0] - ctrl[0], p1[1] - ctrl[1]
    k = (dx * dx + dy * dy) ** 0.5
    dx, dy = dx / k, dy / k
    d.polygon([(p1[0], p1[1]),
               (p1[0] - 10 * dx - 5 * dy, p1[1] - 10 * dy + 5 * dx),
               (p1[0] - 10 * dx + 5 * dy, p1[1] - 10 * dy - 5 * dx)],
              fill=color)


# ---------- 标题 ----------
text(40, 24, "两个长度 4 的序列做圆周卷积：点数不够时后三点折回前三点", font=f15)
text(40, 48, "x = {1, 2, 0, 1}，h = {2, 2, 1, 1}；线性卷积 y_L 长 4 + 4 − 1 = 7", font=f12, fill=GREY)

# ---------- (a) N = 4 ----------
text(40, 84, "(a) N = 4：点数不足，尾巴折回", font=f13)
text(46, 132, "y_L", font=f12, fill=BLUE)
xs1, step1 = row(90, 560, 285, yL, UNIT, BLUE)
for i in (4, 5, 6):
    px = 90 + step1 * (i + 0.5)
    top = 285 - yL[i] * UNIT
    d.ellipse([px - 4, top - 4, px + 4, top + 4], fill=PLUM, outline=INK)

# 折回：右段括注 → 左段括注，中间一条虚线箭头
bx_tail_a = 90 + step1 * 4.05
bx_tail_b = 90 + step1 * 6.95
bx_head_a = 90 + step1 * 0.05
bx_head_b = 90 + step1 * 2.95
bracket(bx_tail_a, bx_tail_b, 336, PLUM)
text(bx_tail_b + 10, 329, "y_L[4]、y_L[5]、y_L[6]", font=f10, fill=PLUM)
bracket(bx_head_a, bx_head_b, 392, PLUM)
text((bx_head_a + bx_head_b) / 2, 398, "折回 0、1、2 号位相加", font=f10, fill=PLUM, anchor="ma")
dashed_curve((bx_tail_a - 4, 348), (bx_head_b + 6, 388),
             ((bx_tail_a + bx_head_b) / 2 + 24, 384), PLUM)

xs2, step2 = row(90, 560, 600, yC4, UNIT, TEAL)
for i in range(4):
    text(xs2[i], 620, sums[i], font=f10, fill=GREY, anchor="ma")
text(46, 448, "y_C", font=f12, fill=TEAL)
text(40, 636, "y_C = {6, 7, 6, 5}", font=f13, fill=TEAL)
text(40, 664, "4 点圆周卷积只剩 0 到 3 号位：后三点被折进来相加，原来的位置看不到了。", font=f11, fill=GREY)

# ---------- (b) N = 7 ----------
text(640, 84, "(b) N = 7：点数够，不折", font=f13)
text(640, 106, "y_C", font=f12, fill=TEAL)
row(668, 962, 285, yL, UNIT, TEAL)
text(640, 636, "7 点圆周卷积 = y_L", font=f13, fill=TEAL)
text(640, 664, "N ≥ N_x + N_h − 1 时两者相等，七点各归各位。", font=f11, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/圆周卷积-线性卷积折入对照-四点与七点-本机生成-20.png")
print("ok")
