# 混叠频率的折回：模拟频率轴上的三角折返图 + 数字角频率轴上的折回（主值区间）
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
f15 = ImageFont.truetype(FONT_PATH, 15)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def rich(x, y, parts, font=f13, small=f10, fill=INK, anchor="la"):
    """parts = [(串, None|"sup"|"sub")]；上标抬 4px、下标压 3px，都用小字号。"""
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


# ---------------------------------------------------------------- 上排：模拟频率折返
FS = 10.0
X0, X1 = 66, 962
FMAX = 28.0
Y_BASE = 246          # 折回后频率 = 0
Y_TOP = 96            # 折回后频率 = f_s/2 = 5
HALF = FS / 2


def px(f):
    return X0 + f / FMAX * (X1 - X0)


def py(a):
    return Y_BASE - a / HALF * (Y_BASE - Y_TOP)


d.rectangle((X0, Y_TOP, X1, Y_BASE), fill=BAND)
d.line((X0, Y_BASE, X1, Y_BASE), fill=INK, width=1)
d.line((X0, Y_TOP, X1, Y_TOP), fill=GHOST, width=1)
d.text((X0, Y_BASE + 20), "f / Hz", font=f12, fill=INK)
rich(X1 - 96, Y_BASE - 18, [("纵轴 = 折回后的频率", None)], font=f11, fill=GREY)
rich(X1 - 118, Y_TOP - 17, [("折叠频率 f", None), ("s", "sub"), ("/2 = 5 Hz", None)],
     font=f11, fill=GREY)
rich(X0, 58, [("以 f", None), ("s", "sub"),
              (" = 10 Hz 采样：折返图把每个 f 映到它在 0–5 Hz 里的位置", None)],
     font=f12, fill=GREY)

# 三角折返曲线：a(f) = |((f + f_s/2) mod f_s) - f_s/2|
pts = []
f = 0.0
while f <= FMAX + 1e-9:
    a = abs(((f + HALF) % FS) - HALF)
    pts.append((px(f), py(a)))
    f += 0.04
d.line(pts, fill=TEAL, width=2)

for fv in range(0, 29, 5):
    d.line((px(fv), Y_BASE, px(fv), Y_BASE + 5), fill=INK)
    d.text((px(fv) - 5, Y_BASE + 7), str(fv), font=f10, fill=GREY)

# 四个频率都折回 3 Hz
for fv in (3, 7, 13, 23):
    a = abs(((fv + HALF) % FS) - HALF)
    cx, cy = px(fv), py(a)
    d.line((cx, Y_BASE, cx, cy), fill=GHOST, width=1)
    d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=PLUM)
    rich(cx, Y_BASE + 7, [(str(fv), None)], font=f11, fill=PLUM, anchor="ma")
d.line((px(0), py(3), px(5), py(3)), fill=GHOST, width=1)
d.ellipse((px(3) - 4, py(3) - 4, px(3) + 4, py(3) + 4), fill=BLUE)
rich(px(0) + 8, py(3) - 18, [("折回 3 Hz", None)], font=f12, fill=BLUE)

# ---------------------------------------------------------------- 下排：数字角频率折回
W0, W1 = 96, 930
OM_L, OM_R = -math.pi, 3 * math.pi
K = (W1 - W0) / (OM_R - OM_L)


def wx(w):
    return W0 + (w - OM_L) * K


Y1 = 372   # 原始 ω
Y2 = 462   # 折回后

for y, tag in ((Y1, "原始 ω"), (Y2, "折回后")):
    d.rectangle((wx(-math.pi), y - 30, wx(math.pi), y + 20), fill=BAND)
    d.line((W0 - 8, y, W1 + 8, y), fill=INK, width=1)
    d.text((X0 - 4, y - 30), tag, font=f11, fill=GREY)

d.line((wx(-math.pi), Y1 - 30, wx(-math.pi), Y1 + 20), fill=GHOST, width=1)
d.line((wx(math.pi), Y1 - 30, wx(math.pi), Y1 + 20), fill=GHOST, width=1)
d.line((wx(-math.pi), Y2 - 30, wx(-math.pi), Y2 + 20), fill=GHOST, width=1)
d.line((wx(math.pi), Y2 - 30, wx(math.pi), Y2 + 20), fill=GHOST, width=1)
rich((wx(-math.pi) + wx(math.pi)) / 2, Y1 - 26, [("主值区间 (−π, π]", None)],
     font=f11, fill=TEAL, anchor="ma")
d.text((X0 - 4, Y2 + 24), "ω / （rad 每采样）", font=f12, fill=INK)
d.text((wx(0) - 3, Y1 + 6), "0", font=f11, fill=GREY)
d.text((wx(0) - 3, Y2 + 6), "0", font=f11, fill=GREY)

# 原始：0.6π、1.4π、2.6π；折回后：−0.6π、0.6π（1.4π 先落 −0.6π，再由 cos 为偶变回）
SOURCES = ((0.6, "0.6π", TEAL, 0.6), (1.4, "1.4π", PLUM, -0.6), (2.6, "2.6π", BLUE, 0.6))
for mult, txt, col, tgt in SOURCES:
    xa, xb = wx(mult * math.pi), wx(tgt * math.pi)
    d.line((xa, Y1 + 6, xb, Y2 - 6), fill=GHOST, width=1)
    d.ellipse((xa - 4, Y1 - 4, xa + 4, Y1 + 4), fill=col)
    d.ellipse((xb - 4, Y2 - 4, xb + 4, Y2 + 4), fill=col)
    rich(xa, Y1 + 8, [(txt, None)], font=f11, fill=col, anchor="ma")

rich(wx(-0.6 * math.pi), Y2 + 8, [("−0.6π", None)], font=f11, fill=PLUM, anchor="ma")
rich(wx(0.6 * math.pi) + 16, Y2 - 4, [("0.6π", None)], font=f11, fill=TEAL)
rich(X0, 508, [("1.4π 先落到 −0.6π；cos 为偶（cos(−θ) = cos θ），所以三条都是 cos(0.6πn)", None)],
     font=f12, fill=INK)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/"
         "混叠-频率折叠-三个频率折回同一基带频率-本机生成-10.png")
print("ok")
