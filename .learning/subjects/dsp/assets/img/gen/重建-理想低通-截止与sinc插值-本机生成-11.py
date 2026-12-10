# 重建：上排是采样后谱的复本与理想重建低通（截止 f_s/2，增益 T），下排是 sinc 插值重建
# 运行：用 DSH 自带 Python（含 Pillow）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×560，示意数据）
# 说明：字体里没有下标字符，用 rich() 的小字号偏移代替
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 560
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (196, 193, 186)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
BAND = (237, 243, 239)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
f10 = ImageFont.truetype(FONT_PATH, 10)
f11 = ImageFont.truetype(FONT_PATH, 11)
f12 = ImageFont.truetype(FONT_PATH, 12)
f13 = ImageFont.truetype(FONT_PATH, 13)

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
        if k == "sup":
            d.text((x, y - 4), s, font=small, fill=fill)
        elif k == "sub":
            d.text((x, y + 3), s, font=small, fill=fill)
        else:
            d.text((x, y), s, font=font, fill=fill)
        x += w(s, k)
    return x


def dash_line(pts, fill=GHOST, width=1, on=5, off=4):
    """把折线点列按 on/off 画成虚线。"""
    acc = 0.0
    pen = True
    prev = pts[0]
    for cur in pts[1:]:
        seg = math.hypot(cur[0] - prev[0], cur[1] - prev[1])
        if seg < 1e-9:
            continue
        t = 0.0
        while t < seg:
            step = min((on if pen else off) - acc, seg - t)
            a = (prev[0] + (cur[0] - prev[0]) * t / seg, prev[1] + (cur[1] - prev[1]) * t / seg)
            b = (prev[0] + (cur[0] - prev[0]) * (t + step) / seg,
                 prev[1] + (cur[1] - prev[1]) * (t + step) / seg)
            if pen:
                d.line((a, b), fill=fill, width=width)
            acc += step
            t += step
            if acc >= (on if pen else off) - 1e-9:
                acc = 0.0
                pen = not pen
        prev = cur


# ---------------------------------------------------------------- 上排：频谱里的复本
FS, FM = 8.0, 2.0        # 信号带限 2 Hz，f_s = 8 Hz
X0, X1 = 74, 950
FMIN, FMAX = -20.0, 20.0
Y_AX, Y_H = 196, 92


def px(f):
    return X0 + (f - FMIN) / (FMAX - FMIN) * (X1 - X0)


def py(v):
    return Y_AX - v / 1.30 * (Y_AX - Y_H)


rich(X0, 40, [("f", None), ("s", "sub"), (" = 8 Hz 采样后：原谱的复本每隔 f", None), ("s", "sub"),
              (" 出现一份，重建低通只留 0 附近那一份", None)], font=f12, fill=GREY)
d.rectangle((px(-FS / 2), py(1.16), px(FS / 2), Y_AX), fill=BAND)
d.line((X0 - 8, Y_AX, X1 + 8, Y_AX), fill=INK, width=1)
d.text((X0, Y_AX + 10), "f / Hz", font=f12, fill=INK)

for k in (-2, -1, 0, 1, 2):
    c = k * FS
    pts = [(px(c - FM), Y_AX), (px(c), py(1.0)), (px(c + FM), Y_AX)]
    if k == 0:
        d.polygon(pts, fill=(213, 228, 215))
        d.line(pts, fill=TEAL, width=2)
    else:
        d.line(pts, fill=BLUE, width=2)
    if k:
        rich(px(c), Y_AX + 10, [("%d" % k, None), ("f", None), ("s", "sub")],
             font=f11, fill=GREY, anchor="ma")
    else:
        rich(px(c), Y_AX + 10, [("0", None)], font=f11, fill=GREY, anchor="ma")

# 理想重建低通（虚线框）
for x in (px(-FS / 2), px(FS / 2)):
    dash_line([(x, Y_AX), (x, py(1.16))], fill=PLUM)
dash_line([(px(-FS / 2), py(1.16)), (px(FS / 2), py(1.16))], fill=PLUM)
rich(px(-FS / 2) - 60, py(1.16) - 24,
     [("重建低通：|f| < f", None), ("s", "sub"), ("/2 时增益 T，其余为 0", None)],
     font=f11, fill=PLUM)
rich(px(FS / 2) + 6, py(1.16) + 2, [("f", None), ("s", "sub"), ("/2", None)], font=f11, fill=GREY)

# ---------------------------------------------------------------- 下排：sinc 插值
T = 0.125
Y0, YS = 470, 84        # 零线与每单位高度的像素数
T0, T1 = -0.375, 0.375


def tx(t):
    return X0 + (t - T0) / (T1 - T0) * (X1 - X0)


def vy(v):
    return Y0 - v * YS


def sinc(u):
    return 1.0 if abs(u) < 1e-9 else math.sin(math.pi * u) / (math.pi * u)


def xa(t):
    return math.cos(2 * math.pi * 1.5 * t) + 0.3 * math.cos(2 * math.pi * 0.7 * t)


d.line((X0 - 8, Y0, X1 + 8, Y0), fill=INK, width=1)
d.text((X0 + 8, Y0 - 20), "t / s", font=f12, fill=INK)
rich(X0, 300, [("用 sinc 重建：g", None), ("a", "sub"), ("(t) ≈ Σ g[n]·sinc((t − nT)/T)", None)],
     font=f12, fill=INK)

# 原信号（灰虚线）与重建曲线（实线）：带限低于 f_s/2 时两者重合
pts_orig, pts_rec = [], []
t = T0
while t <= T1 + 1e-9:
    pts_orig.append((tx(t), vy(xa(t))))
    s = sum(xa(n * T) * sinc(t / T - n) for n in range(-8, 9))
    pts_rec.append((tx(t), vy(s)))
    t += 0.003
dash_line(pts_orig, fill=(150, 146, 138), width=2, on=6, off=5)
d.line(pts_rec, fill=TEAL, width=2)

# 样点与其中一支 sinc
for n in range(-3, 4):
    x = tx(n * T)
    v = xa(n * T)
    d.line((x, Y0, x, vy(v)), fill=BLUE, width=1)
    d.ellipse((x - 3, vy(v) - 3, x + 3, vy(v) + 3), fill=BLUE)
pts = [(tx(t), vy(xa(0.0) * sinc(t / T))) for t in [T0 + 0.003 * i for i in range(int((T1 - T0) / 0.003))]]
d.line(pts, fill=(176, 173, 165), width=1)
rich(tx(-0.20), vy(1.14), [("那一支 sinc 的峰在 t = 0，在其他采样时刻取 0", None)], font=f10, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/"
         "重建-理想低通-截止与sinc插值-本机生成-11.png")
print("ok")
