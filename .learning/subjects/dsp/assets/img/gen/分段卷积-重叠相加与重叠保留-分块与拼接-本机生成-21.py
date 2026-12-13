# 长序列分段卷积：重叠相加（块长 L = N − M + 1）与重叠保留（块长 N、重叠 M − 1）
# 运行：用 DSH 自带 Python（含 numpy、Pillow）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×880）
# 数值：x = {1..8}（长 8），h = {1,1,1}（长 M = 3），圆周卷积点数 N = 6 → L = 6 − 3 + 1 = 4
#       线性卷积 y = {1,3,6,9,12,15,18,21,15,8}
#       重叠相加：y1 = {1,3,6,9,7,4}、y2 = {5,11,18,21,15,8}，错开 4 点相加
#       重叠保留：块 {0,0,1,2,3,4} 的 6 点圆周卷积 {7,4,1,3,6,9}，丢前 2 留 {1,3,6,9}
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 880
BG = (251, 250, 247)
INK = (32, 36, 40)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (120, 118, 112)
BAND = (222, 236, 228)
DROP = (210, 206, 198)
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


def boxes(x0, colw, y, offset, values, color=INK, fills=None, edge=INK, h=28, lw=1):
    out = []
    for i, v in enumerate(values):
        px = x0 + (offset + i) * colw
        fill = (fills[i] if fills else BG)
        d.rectangle([px, y, px + colw - 4, y + h], fill=fill, outline=edge, width=lw)
        if v is not None:
            text(px + (colw - 4) / 2, y + h / 2 - 1, v, font=f12, fill=color, anchor="mm")
        out.append(px)
    return out


def bracket(xa, xb, y, color, label=None, lab_y=None, lab_anchor="ma"):
    d.line([(xa, y), (xb, y)], fill=color, width=1)
    d.line([(xa, y - 6), (xa, y)], fill=color, width=1)
    d.line([(xb, y - 6), (xb, y)], fill=color, width=1)
    if label:
        text((xa + xb) / 2, lab_y if lab_y is not None else y + 4, label,
             font=f10, fill=color, anchor=lab_anchor)


# ---------- 标题 ----------
text(40, 24, "长序列分段卷积：两种分法的块长与拼接", font=f15)
text(40, 48, "x = {1, 2, 3, 4, 5, 6, 7, 8}（长 8），h = {1, 1, 1}（长 M = 3），圆周卷积点数 N = 6 "
             "→ 块长 L = N − M + 1 = 4", font=f12, fill=GREY)

# ---------- (a) 重叠相加 ----------
COLW = 46
X0 = 108
text(40, 84, "(a) 重叠相加法：分块不重叠，结果重叠相加", font=f13)
text(40, 112, "x", font=f12, fill=BLUE)
xs = boxes(X0, COLW, 106, 0, [str(v) for v in range(1, 9)], edge=BLUE)
bracket(xs[0], xs[3] + COLW - 4, 148, BLUE)
bracket(xs[4], xs[7] + COLW - 4, 148, BLUE)
text((xs[0] + xs[3]) / 2 + COLW / 2, 152, "块 1，长 L = 4", font=f10, fill=BLUE)
text((xs[4] + xs[7]) / 2 + COLW / 2, 152, "块 2，长 L = 4", font=f10, fill=BLUE)

text(46, 194, "块 1\n∗ h", font=f10, fill=TEAL)
text(46, 238, "块 2\n∗ h", font=f10, fill=TEAL)
boxes(X0, COLW, 190, 0, ["1", "3", "6", "9", "7", "4"], color=TEAL, edge=TEAL)
boxes(X0, COLW, 234, 4, ["5", "11", "18", "21", "15", "8"], color=TEAL, edge=TEAL)
for c in (4, 5):
    px = X0 + c * COLW
    d.rectangle([px, 184, px + COLW - 4, 268], outline=PLUM, width=1)
text(X0 + 6 * COLW + 8, 268, "这两列要相加：7 + 5 = 12，4 + 11 = 15", font=f10, fill=PLUM)

text(40, 300, "y", font=f12, fill=INK)
yr = ["1", "3", "6", "9", "12", "15", "18", "21", "15", "8"]
boxes(X0, COLW, 292, 0, yr, edge=INK)
for c in (4, 5):
    px = X0 + c * COLW
    d.rectangle([px, 292, px + COLW - 4, 320], fill=(238, 232, 240), outline=PLUM, width=1)
    text(px + (COLW - 4) / 2, 306, yr[c], font=f12, fill=PLUM, anchor="mm")

# ---------- (b) 重叠保留 ----------
COLB = 34
XB, XC, XK = 146, 388, 622
text(40, 366, "(b) 重叠保留法：分块首尾重叠 M − 1 = 2 点，每块丢前 M − 1 点", font=f13)
text(40, 390, "相邻块起点相差 N − M + 1 = 4 个样点，所以首尾重叠 2 点；深色两格是同一批样点", font=f11, fill=GREY)
text(XB, 414, "输入块（长 N = 6）", font=f10, fill=GREY)
text(XC, 414, "6 点圆周卷积", font=f10, fill=GREY)
text(XK, 414, "保留", font=f10, fill=GREY)

blocks = [["0", "0", "1", "2", "3", "4"],
          ["3", "4", "5", "6", "7", "8"],
          ["7", "8", "0", "0", "0", "0"]]
convs = [["7", "4", "1", "3", "6", "9"],
         ["18", "15", "12", "15", "18", "21"],
         ["7", "15", "15", "8", "0", "0"]]
keeps = [["1", "3", "6", "9"], ["12", "15", "18", "21"], ["15", "8"]]
fills_in = [[BAND, BAND, BG, BG, BAND, BAND],
            [BAND, BAND, BG, BG, BAND, BAND],
            [BAND, BAND, BG, BG, BG, BG]]
fills_cv = [[DROP, DROP, BAND, BAND, BAND, BAND],
            [DROP, DROP, BAND, BAND, BAND, BAND],
            [DROP, DROP, BAND, BAND, DROP, DROP]]
for bi in range(3):
    y = 432 + bi * 84
    text(40, y + 8, "块 %d" % (bi + 1), font=f11, fill=GREY)
    boxes(XB, COLB, y, 0, blocks[bi], fills=fills_in[bi], edge=GREY)
    d.line([(XB + 6 * COLB + 4, y + 14), (XC - 12, y + 14)], fill=GREY, width=1)
    d.polygon([(XC - 6, y + 14), (XC - 16, y + 9), (XC - 16, y + 19)], fill=GREY)
    boxes(XC, COLB, y, 0, convs[bi], fills=fills_cv[bi], edge=GREY)
    d.line([(XC + 6 * COLB + 4, y + 14), (XK - 12, y + 14)], fill=GREY, width=1)
    d.polygon([(XK - 6, y + 14), (XK - 16, y + 9), (XK - 16, y + 19)], fill=GREY)
    boxes(XK, COLB, y, 0, keeps[bi], fills=[BAND] * len(keeps[bi]), edge=TEAL)
    if bi < 2:
        text(XK + 4 * COLB + 12, y + 6, "丢前 2 点（被折入污染），留后 4 点", font=f10, fill=PLUM)

text(40, 694, "拼起来", font=f12)
yres = ["1", "3", "6", "9", "12", "15", "18", "21", "15", "8"]
boxes(150, COLW, 686, 0, yres, edge=INK)
for a, b, lab in [(0, 3, "块 1 的 4 点"), (4, 7, "块 2 的 4 点"), (8, 9, "块 3 只剩 2 点")]:
    xa = 150 + a * COLW
    xb = 150 + b * COLW + COLW - 4
    bracket(xa, xb, 726, PLUM)
    text((xa + xb) / 2, 730, lab, font=f10, fill=PLUM)

text(40, 760, "两种方法算的是同一个线性卷积：块长与「丢、留」都在 M 与 N 上打转。", font=f11, fill=GREY)
text(40, 782, "重叠相加：每块长 L = N − M + 1，相邻两块的结果重叠 M − 1 点相加。", font=f11, fill=GREY)
text(40, 804, "重叠保留：每块长就是 N，相邻块重叠 M − 1 点，每块丢前 M − 1 点、留后 N − M + 1 点。", font=f11, fill=GREY)
text(40, 834, "M 是 h 的长度：三阶 FIR 的 M = 4，M − 1 = 3。", font=f11, fill=PLUM)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/分段卷积-重叠相加与重叠保留-分块与拼接-本机生成-21.png")
print("ok")
