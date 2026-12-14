# 线性相位 FIR 的零点：四元组与三种退化
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×830）
# 左：一个零点 z0=0.5+0.5j 带出的四个零点（z0、z0*、1/z0、1/z0*）；
# 下：三种退化（在单位圆上、在实轴上、落在 z=±1）。
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 830
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (198, 195, 188)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (118, 116, 110)
ORANGE = (176, 102, 42)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
ftitle = ImageFont.truetype(FONT_PATH, 20)
fsub = ImageFont.truetype(FONT_PATH, 12)
fhead = ImageFont.truetype(FONT_PATH, 14)
fbody = ImageFont.truetype(FONT_PATH, 12)
fmark = ImageFont.truetype(FONT_PATH, 13)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def text(xy, s, font=fbody, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


class Ax:
    def __init__(self, box, lim):
        self.x0, self.y0, self.x1, self.y1 = box
        self.lim = lim

    def pt(self, re, im):
        px = self.x0 + (re + self.lim) / (2 * self.lim) * (self.x1 - self.x0)
        py = self.y1 - (im + self.lim) / (2 * self.lim) * (self.y1 - self.y0)
        return (px, py)

    def frame(self):
        cx, cy = self.pt(0, 0)
        d.line([(self.x0, cy), (self.x1, cy)], fill=INK, width=1)
        d.line([(cx, self.y0), (cx, self.y1)], fill=INK, width=1)
        r = (self.x1 - self.x0) / (2 * self.lim)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GHOST, width=1)
        text((self.x1 + 5, cy), "Re", fsub, GREY, anchor="lm")
        text((cx + 5, self.y0), "Im", fsub, GREY, anchor="la")

    def zero(self, re, im, fill=TEAL, r=5):
        x, y = self.pt(re, im)
        d.ellipse([x - r, y - r, x + r, y + r], outline=fill, width=2)
        return (x, y)


text((44, 24), "实系数 + 线性相位：一个零点带出四个（退化时只剩两个或一个）", ftitle)
text((44, 52), "左图取 z0=0.5+0.5j；虚线是两条约束——共轭对来自实系数，倒数镜像来自相位线性。", fsub, GREY)

ax = Ax((70, 96, 430, 456), 1.62)
ax.frame()
p1 = ax.zero(0.5, 0.5)
p2 = ax.zero(0.5, -0.5)
p3 = ax.zero(1.0, -1.0)
p4 = ax.zero(1.0, 1.0)
d.line([p1, p2], fill=PLUM, width=1)
d.line([p2, p3], fill=GHOST, width=1)
d.line([p1, p4], fill=ORANGE, width=1)
text((p1[0] + 9, p1[1] + 4), "z0", fmark, TEAL)
text((p2[0] + 9, p2[1] + 8), "z0*", fmark, TEAL)
text((p3[0] - 9, p3[1] + 8), "1/z0", fmark, TEAL, anchor="ra")
text((p4[0] + 11, p4[1] - 4), "1/z0*", fmark, TEAL)
text((p1[0] - 8, (p1[1] + p2[1]) / 2 - 14), "共轭对（实系数）", fsub, PLUM, anchor="rm")
text((p4[0] + 26, (p1[1] + p4[1]) / 2 - 12), "同一方向", fsub, ORANGE)
text((p4[0] + 26, (p1[1] + p4[1]) / 2 + 2), "半径互为倒数", fsub, ORANGE)
text((70, 470), "z0=0.5+0.5j、z0*=0.5−0.5j、1/z0=1−j、1/z0*=1+j", fsub, GREY)

tx = 490
text((tx, 96), "两条约束，各补一个零点", fhead)
text((tx, 126), "① 实系数：系数是实数 → 零点共轭成对，z0 出现则 z0* 也在。", fbody)
text((tx, 148), "② 线性相位：H(z)=±z^−N·H(1/z) → z0 出现则 1/z0 也在。", fbody)
text((tx, 170), "两条一起用，才得到 1/z0*；只补其中一条就会漏项。", fbody, BLUE)
text((tx, 206), "补齐的步骤（卷面填空照这四步写）", fhead)
for i, s in enumerate([
    "1. 先判类型：定出 z=1、z=−1 有没有必零；",
    "2. 每个零点写三份：取共轭、取倒数、两者都取；",
    "3. 与已有零点去重，落在圆上或实轴上的会自己重合；",
    "4. 必零缺了就按该类型的规律补到正确重数。",
]):
    text((tx, 234 + i * 22), s, fbody)
text((tx, 336), "阶数 = 零点总个数：凑出 H(z)=A·∏(1−z_k·z^−1)，再由", fbody)
text((tx, 358), "h[0]=A 或某个给定样点定出 A。", fbody)

degen = [
    ("(a) 在单位圆上", "只剩一对共轭：z0、z0*"),
    ("(b) 在实轴上", "只剩一对倒数：z0、1/z0"),
    ("(c) 落在 z=±1", "单独出现，不成对"),
]
boxes = [(60, 600, 300, 760), (380, 600, 620, 760), (700, 600, 940, 760)]
for (title, note), (x0, y0, x1, y1) in zip(degen, boxes):
    text((x0, y0 - 56), title, fhead)
    text((x0, y0 - 36), note, fsub, BLUE)

sub = Ax(boxes[0], 1.45)
sub.frame()
a = math.pi / 3
q1 = sub.zero(math.cos(a), math.sin(a))
q2 = sub.zero(math.cos(a), -math.sin(a))
text((q1[0] + 8, q1[1] - 6), "e^jπ/3", fsub, TEAL)
text((q2[0] + 8, q2[1] + 6), "e^−jπ/3", fsub, TEAL)

sub = Ax(boxes[1], 2.35)
sub.frame()
q1 = sub.zero(0.5, 0)
q2 = sub.zero(2.0, 0)
text((q1[0] + 8, q1[1] - 18), "0.5", fsub, TEAL)
text((q2[0] - 4, q2[1] - 18), "2 = 1/0.5", fsub, TEAL, anchor="rm")

sub = Ax(boxes[2], 1.45)
sub.frame()
q1 = sub.zero(1.0, 0, PLUM, 6)
q2 = sub.zero(-1.0, 0, PLUM, 6)
text((q1[0], q1[1] - 16), "z=1", fsub, PLUM, anchor="ms")
text((q2[0], q2[1] - 16), "z=−1", fsub, PLUM, anchor="ms")

text((60, 786), "退化不是例外：共轭与取倒数在圆周、实轴上把伙伴指回自己，四个零点就缩成两个或一个。", fsub, GREY)
text((60, 806), "○ 零点　　虚线圆：单位圆 |z|=1", fsub, GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/线性相位FIR-零点四元组-镜像与共轭及退化-本机生成-25.png")
print("ok")
