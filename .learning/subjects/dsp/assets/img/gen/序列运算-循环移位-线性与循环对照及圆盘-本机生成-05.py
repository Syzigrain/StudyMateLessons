# 圆周移位：线性移位把多出来的一格空成 0，圆周移位把它折回 0 号位
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（980×760，示意数据）
# 说明：字体里没有 ⟨⟩ 与下标数字，用 U+3008/3009（〈〉）加手绘下标代替
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 980, 760
BG = (251, 250, 247)
INK = (32, 36, 40)
LIGHT = (206, 204, 198)
GHOST = (196, 193, 186)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
FONT_BOLD = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Bold.otf"
f10 = ImageFont.truetype(FONT_PATH, 10)
f11 = ImageFont.truetype(FONT_PATH, 11)
f12 = ImageFont.truetype(FONT_PATH, 12)
f13 = ImageFont.truetype(FONT_PATH, 13)
f15 = ImageFont.truetype(FONT_PATH, 15)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def text_sub(x, y, parts, font=f13, font_sub=f10, fill=INK, anchor="la"):
    """parts = [(串, 是否下标)]；下标整体下移 4px、用更小的字号。"""
    total = sum(d.textlength(s, font=font_sub if sub else font) for s, sub in parts)
    if anchor[0] == "m":
        x -= total / 2
    elif anchor[0] == "r":
        x -= total
    for s, sub in parts:
        f = font_sub if sub else font
        d.text((x, y + (4 if sub else 0)), s, font=f, fill=fill)
        x += d.textlength(s, font=f)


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

    def zeroline(self):
        py = self.pt(self.xlim[0], 0)[1]
        d.line([(self.x0, py), (self.x1, py)], fill=GHOST, width=1)

    def xticks(self, vals):
        for v in vals:
            px, py = self.pt(v, self.ylim[0])
            d.line([(px, py), (px, py + 4)], fill=INK, width=1)
            d.text((px, py + 6), f"{v:g}", font=f12, fill=INK, anchor="ma")

    def stems(self, xs, ys, color, label=True):
        for x, y in zip(xs, ys):
            px, py = self.pt(x, y)
            d.line([self.pt(x, 0), (px, py)], fill=color, width=2)
            d.ellipse([px - 3.4, py - 3.4, px + 3.4, py + 3.4], fill=color)
            if label:
                d.text((px, py - 8), f"{y:g}", font=f12, fill=color, anchor="ms")

    def hollow(self, xs, color):
        for x in xs:
            px, py = self.pt(x, 0)
            d.ellipse([px - 3.0, py - 3.0, px + 3.0, py + 3.0], outline=color, width=1)
            d.text((px, py - 8), "0", font=f12, fill=color, anchor="ms")


X = [1, 2, 3, 4, 5, 6]      # x[n] = {1,2,3,4,5,6}, 0 <= n <= 5, N = 6
YL = (-1.6, 7.6)
XL = (-0.9, 6.9)


def panel(box, title_parts, sub):
    d.text((box[0], box[1] - 46), "", font=f15, fill=INK)
    text_sub(box[0], box[1] - 44, title_parts, font=f15, font_sub=f11, fill=INK)
    d.text((box[0], box[1] - 22), sub, font=f12, fill=GREY)
    return Ax(box, XL, YL)


# (a) 原序列
ax = panel((90, 140, 410, 330), [("(a) x[n] 原序列", False)], "长度 N = 6，定义在 0 ≤ n ≤ 5")
ax.frame(); ax.zeroline(); ax.xticks(range(0, 7)); ax.stems(range(6), X, TEAL)

# (b) 线性移位 x[n-1]
ax = panel((540, 140, 860, 330), [("(b) x[n−1] 线性右移", False)], "下标整体加 1；0 号位与 6 号位都补 0")
ax.frame(); ax.zeroline(); ax.xticks(range(0, 7))
ax.stems(range(1, 7), X, BLUE)
ax.hollow([0, 6], GHOST)

# (c) 圆周移位 x< n-1 >_6
ax = panel((90, 400, 410, 590), [("(c) x〈n−1〉", False), ("6", True), (" 圆周右移", False)],
           "0 号位不再补 0，改成接回 x[5] = 6")
ax.frame(); ax.zeroline(); ax.xticks(range(0, 7))
ax.stems(range(1, 6), X[:5], PLUM)
ax.stems([0], [X[5]], PLUM)
d.line([ax.pt(5, 6.2), ax.pt(5.4, 7.1), ax.pt(0.4, 7.1), ax.pt(0.0, 6.4)],
       fill=PLUM, width=1, joint="curve")
d.text((ax.pt(2.7, 7.1)[0], ax.pt(2.7, 7.1)[1] - 4), "x[5] 折回 0 号位", font=f11, fill=PLUM, anchor="ms")

# (d) 圆盘
cx0, cy0 = 620, 490
cx1, cy1 = 848, 490
R = 72
text_sub(500, 356, [("(d) 圆周上的同一件事", False)], font=f15, font_sub=f11, fill=INK)
d.text((500, 378), "左：x[n] 排在圆上；右：每个样点挪一格", font=f12, fill=GREY)

for cx, cy, vals, col, name in (
    (cx0, cy0, X, TEAL, [("x[n]", False)]),
    (cx1, cy1, [X[5]] + X[:5], PLUM, [("x〈n−1〉", False), ("6", True)]),
):
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=LIGHT, width=2)
    for k in range(6):
        th = math.radians(60 * k)
        px, py = cx + R * math.cos(th), cy - R * math.sin(th)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=col)
        lx, ly = cx + (R + 23) * math.cos(th), cy - (R + 23) * math.sin(th)
        ha = "lm" if math.cos(th) > 0.2 else ("rm" if math.cos(th) < -0.2 else "mm")
        d.text((lx, ly), f"n={k}", font=f11, fill=GREY, anchor=ha)
        vx, vy = cx + (R - 27) * math.cos(th), cy - (R - 27) * math.sin(th)
        d.text((vx, vy), f"{vals[k]:g}", font=f13, fill=col, anchor="mm")
    text_sub(cx, cy + R + 38, name, font=f13, font_sub=f10, fill=col, anchor="ma")

# 圆盘之间的方向箭头与说明
d.arc([cx0 + 84, cy0 - 12, cx1 - 84, cy0 + 12], 200, 340, fill=PLUM, width=2)
d.polygon([(cx1 - 90, cy0 + 2), (cx1 - 100, cy0 - 2), (cx1 - 100, cy0 + 6)], fill=PLUM)
d.text(((cx0 + cx1) / 2, cy0 + 20), "沿下标增大的方向", font=f10, fill=PLUM, anchor="ma")

# 说明
d.text((90, 52), "同一条右移：线性移位给空出来的位补 0，圆周移位把折出界的那一格接回 0 号位", font=f15, fill=INK)
d.text((90, 640),
       "从右圆按 n = 0…5 读出来：y[n] = ｛6, 1, 2, 3, 4, 5｝，与 (c) 一致。圆盘把「越界」画成了「绕一圈」，读法与逐项代下标完全一样。",
       font=f13, fill=GREY)
d.text((90, 676), "取 N = 6 时，x〈n−1〉6 与 x〈n+5〉6 是同一个序列——相差 6 的整数倍，取模后就落在同一处。", font=f13, fill=GREY)
d.text((90, 712), "x[n] = ｛1, 2, 3, 4, 5, 6｝，0 ≤ n ≤ 5。", font=f13, fill=GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/序列运算-圆周移位-线性与圆周对照及圆盘-本机生成-05.png")
print("saved", img.size)
