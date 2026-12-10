# 2π 周期性：ω 增大 2π 就是沿单位圆转过一整圈，回到同一个角，X 取同一个值
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×400，示意数据）
# 说明：字体里没有下标数字，用 rich() 的小字号偏移代替
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 980, 400
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (196, 193, 186)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
BAND = (237, 243, 239)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
FONT_BOLD = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Bold.otf"
f10 = ImageFont.truetype(FONT_PATH, 10)
f11 = ImageFont.truetype(FONT_PATH, 11)
f12 = ImageFont.truetype(FONT_PATH, 12)
f13 = ImageFont.truetype(FONT_PATH, 13)
f14 = ImageFont.truetype(FONT_PATH, 14)
f15 = ImageFont.truetype(FONT_PATH, 15)
f17 = ImageFont.truetype(FONT_BOLD, 17)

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
        f = small if k else font
        dy = -4 if k == "sup" else (3 if k == "sub" else 0)
        d.text((x, y + dy), s, font=f, fill=fill)
        x += w(s, k)
    return total


# ---------------- 左半：ω 轴上的一个周期与两份副本 ----------------
AX_Y = 172
X0, X1 = 66, 556            # ω 从 −3π 到 3π
PP = (X1 - X0) / 6.0        # 每个 π 的像素宽
XC = X0 + 3 * PP            # ω = 0


def wx(w_over_pi):
    return XC + w_over_pi * PP


for a, b in ((-3, -1), (1, 3)):
    d.rectangle([wx(a), AX_Y - 56, wx(b), AX_Y + 26], fill=(246, 243, 237))
d.rectangle([wx(-1), AX_Y - 56, wx(1), AX_Y + 26], fill=BAND)

d.line([(X0, AX_Y), (X1, AX_Y)], fill=INK, width=2)
d.polygon([(X1 + 9, AX_Y), (X1 + 1, AX_Y - 5), (X1 + 1, AX_Y + 5)], fill=INK)
for k in range(-3, 4):
    d.line([(wx(k), AX_Y), (wx(k), AX_Y + 5)], fill=INK, width=1)
for k, s in {0: "0", -1: "−π", 1: "π", -2: "−2π", 2: "2π", -3: "−3π", 3: "3π"}.items():
    d.text((wx(k), AX_Y + 11), s, font=f13, fill=INK, anchor="ma")
rich(X1 + 16, AX_Y - 7, [("ω", None)], font=f14, fill=INK)

for wv, tag in ((0.5, "ω"), (2.5, "ω + 2π"), (-1.5, "ω − 2π")):
    px = wx(wv)
    d.line([(px, AX_Y - 10), (px, AX_Y - 30)], fill=PLUM, width=1)
    d.ellipse([px - 5.5, AX_Y - 5.5, px + 5.5, AX_Y + 5.5], fill=PLUM)
    d.text((px, AX_Y - 50), tag, font=f13, fill=PLUM, anchor="ma")

rich(wx(-0.5), AX_Y - 92, [("同样三个紫点：", None), ("X", None), ("(", None), ("e", None), ("jω", "sup"),
                           (")", None), (" 取同一个值", None)], font=f13, fill=PLUM, anchor="ms")
rich(XC, AX_Y + 34, [("一个周期长 2π，向右整体重复；画全 ", None), ("[−π, π]", None), (" 就够", None)],
     font=f13, fill=GREY, anchor="ma")
rich(X0 - 6, AX_Y - 132, [("ω 轴：把一整条谱按 2π 切成段，每一段都是同一张图", None)], font=f15, fill=INK)

# ---------------- 右半：单位圆上的同一个角 ----------------
CX, CY, R = 772, 196, 96
d.ellipse([CX - R, CY - R, CX + R, CY + R], outline=INK, width=2)
d.line([(CX - R - 30, CY), (CX + R + 30, CY)], fill=GHOST, width=1)
d.line([(CX, CY - R - 22), (CX, CY + R + 26)], fill=GHOST, width=1)
rich(CX + R + 34, CY - 7, [("实轴", None)], font=f11, fill=GREY)
rich(CX - 8, CY - R - 22, [("虚轴", None)], font=f11, fill=GREY, anchor="ra")

ang = math.radians(58)
px, py = CX + R * math.cos(ang), CY - R * math.sin(ang)
d.line([(CX, CY), (px, py)], fill=BLUE, width=2)
d.ellipse([px - 5.5, py - 5.5, px + 5.5, py + 5.5], fill=BLUE)
# ω 角：从实轴量到这条射线（PIL 的角度顺时针为正，取 302°→360° 才是第一象限那段）
d.arc([CX - 46, CY - 46, CX + 46, CY + 46], 302, 360, fill=INK, width=1)
rich(CX + 54, CY - 30, [("ω", None)], font=f13, fill=INK)
rich(px - 14, py + 4, [("e", None), ("jω", "sup")], font=f14, fill=BLUE, anchor="ra")

# 一整圈的回转箭头（自绘折线，箭头方向按最后一段算）
ar = R + 30
pts = []
for i in range(0, 241, 5):
    a = math.radians(300 - i * 260 / 240)   # 从 300° 扫到 40°，箭头落右上
    pts.append((CX + ar * math.cos(a), CY - ar * math.sin(a)))
d.line(pts, fill=PLUM, width=2)
(x0, y0), (x1, y1) = pts[-2], pts[-1]
dx, dy = x1 - x0, y1 - y0
n = math.hypot(dx, dy)
ux, uy = dx / n, dy / n
d.polygon([(x1 + 7 * ux, y1 + 7 * uy), (x1 - 5 * ux - 5 * uy, y1 - 5 * uy + 5 * ux),
           (x1 - 5 * ux + 5 * uy, y1 - 5 * uy - 5 * ux)], fill=PLUM)
rich(CX, CY - R - 54, [("ω 加 2π：沿圆再走一整圈，回到同一个点", None)], font=f13, fill=PLUM, anchor="ma")
rich(CX, CY + R + 34, [("ω 只记角的位置（模 2π）", None)], font=f13, fill=GREY, anchor="ma")

# ---------------- 页脚 ----------------
rich(66, 344, [("X", None), ("(", None), ("e", None), ("jω", "sup"), (")", None),
               (" 是 ω 的周期函数，周期 2π：", None),
               ("X", None), ("(", None), ("e", None), ("j(ω+2π)", "sup"), (")", None),
               (" = ", None),
               ("X", None), ("(", None), ("e", None), ("jω", "sup"), (")", None)],
     font=f15, fill=INK)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/离散时间傅里叶变换-数字角频率-周期绕圈与单位圆-本机生成-08.png")
print("ok")
