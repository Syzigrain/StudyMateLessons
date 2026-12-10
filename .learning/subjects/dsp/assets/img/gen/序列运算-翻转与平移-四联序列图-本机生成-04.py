# 翻转与平移：同一串样点经过 x[n-1]、x[-n]、x[1-n] 之后落到了哪些下标上
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（960×760，示意数据）
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 960, 760
BG = (251, 250, 247)
INK = (32, 36, 40)
LIGHT = (206, 204, 198)
GHOST = (196, 193, 186)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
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

    def zeroline(self):
        py = self.pt(self.xlim[0], 0)[1]
        d.line([(self.x0, py), (self.x1, py)], fill=GHOST, width=1)

    def xticks(self, vals, label=None):
        for v in vals:
            px, py = self.pt(v, self.ylim[0])
            zero = (v == 0)
            d.line([(px, py), (px, py + (7 if zero else 4))], fill=PLUM if zero else INK,
                   width=2 if zero else 1)
            d.text((px, py + (9 if zero else 6)), f"{v:g}", font=f13 if zero else f12,
                   fill=PLUM if zero else INK, anchor="ma")
        if label:
            d.text(((self.x0 + self.x1) / 2, self.y1 + 36), label, font=f13, fill=INK, anchor="ma")

    def stems(self, xs, ys, color, ghost=False, label=False):
        for x, y in zip(xs, ys):
            px, py = self.pt(x, y)
            p0 = self.pt(x, 0)
            d.line([p0, (px, py)], fill=color, width=2 if not ghost else 1)
            if ghost:
                d.ellipse([px - 2.6, py - 2.6, px + 2.6, py + 2.6], outline=color, width=1)
            else:
                d.ellipse([px - 3.4, py - 3.4, px + 3.4, py + 3.4], fill=color)
            if label and y < 0:
                d.text((px, py + 9), f"{y:g}", font=f13, fill=color, anchor="mt")
            elif label:
                d.text((px, py - 8), f"{y:g}", font=f13, fill=color, anchor="ms")

    def zero_marker(self):
        return None


def panel(box, title, sub, xlim=(-3.6, 4.6), ylim=(-2.7, 3.3)):
    ax = Ax(box, xlim, ylim)
    d.text((box[0], box[1] - 44), title, font=f15, fill=INK, anchor="la")
    d.text((box[0], box[1] - 24), sub, font=f12, fill=GREY, anchor="la")
    return ax


# 原序列 x[n] = {2, 0, -1, 1}, -1 <= n <= 2；箭头指在 n=0 处
XS = [-1, 0, 1, 2]
YS = [2, 0, -1, 1]

boxes = {
    "a": (110, 146, 440, 336),
    "b": (570, 146, 900, 336),
    "c": (110, 496, 440, 686),
    "d": (570, 496, 900, 686),
}

# (a) 原序列
ax = panel(boxes["a"], "(a) x[n] 原序列", "−1 ≤ n ≤ 2；紫色的 0 就是 n=0 这个样点")
ax.frame(); ax.zeroline(); ax.xticks(range(-3, 5)); ax.zero_marker()
ax.stems(XS, YS, TEAL, label=True)
ax.stems(XS, YS, TEAL)

# (b) 右移 1 —— 整条原样搬到右边，值不变，下标整体加 1
ax = panel(boxes["b"], "(b) x[n−1] 右移 1", "样点的值不变，每个搬到 n+1 上；浅色圈是原位")
ax.frame(); ax.zeroline(); ax.xticks(range(-3, 5)); ax.zero_marker()
ax.stems(XS, YS, GHOST, ghost=True)
ax.stems([0, 1, 2, 3], YS, BLUE, label=True)

# (c) 翻转 —— 以 n=0 为轴左右对折，n=0 上的样点不动
ax = panel(boxes["c"], "(c) x[−n] 翻转", "以 n=0 为轴对折：下标取反，值跟着走")
ax.frame(); ax.zeroline(); ax.xticks(range(-3, 5)); ax.zero_marker()
ax.stems(XS, YS, GHOST, ghost=True)
ax.stems([-x for x in XS][::-1], YS[::-1], TEAL, label=True)

# (d) 先翻转再右移 —— x[1-n] = x[-(n-1)]
ax = panel(boxes["d"], "(d) x[1−n] 先翻转再右移 1", "x[1−n] = x[−(n−1)]：拿 (c) 再右移 1")
ax.frame(); ax.zeroline(); ax.xticks(range(-3, 5)); ax.zero_marker()
ax.stems([-x for x in XS][::-1], YS[::-1], GHOST, ghost=True)
ax.stems([1 - x for x in XS][::-1], YS[::-1], PLUM, label=True)

# 行标与箭头说明
d.text((58, 240), "平移", font=f14, fill=BLUE, anchor="mm")
d.text((58, 590), "翻转", font=f14, fill=TEAL, anchor="mm")
d.line([(452, 240), (556, 240)], fill=BLUE, width=1)
d.polygon([(556, 240), (548, 235), (548, 245)], fill=BLUE)
d.text((504, 226), "整条右移", font=f12, fill=BLUE, anchor="mm")
d.line([(452, 590), (556, 590)], fill=PLUM, width=1)
d.polygon([(556, 590), (548, 585), (548, 595)], fill=PLUM)
d.text((504, 576), "再右移 1", font=f12, fill=PLUM, anchor="mm")

d.text((110, 52), "同一串样点，x[n−1]、x[−n]、x[1−n] 各落到了哪些下标上", font=f15, fill=INK, anchor="la")
d.text((110, 726),
       "灰色空心圈是原序列 x[n]=｛2, 0, −1, 1｝的位置，用来对照：平移改下标不改值，翻转改下标也改值的落点",
       font=f13, fill=GREY, anchor="la")

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/序列运算-翻转与平移-四联序列图-本机生成-04.png")
print("saved", img.size)
