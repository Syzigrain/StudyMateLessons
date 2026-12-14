# 四类线性相位 FIR：h[n] 的对称方式 × 长度奇偶
# 运行：用 DSH 自带 Python（含 Pillow、numpy）
#   /home/syzigrain/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 <本文件>
# 产出：同目录上一级 pool/ 里的同名 .png（1000×760）
# 四格各自画一条 h[n]：对称中心 α=(N)/2 用竖虚线标出，成对的样点用虚线连起来；
# 每格脚下写这一类的必零位置与适用滤波类型。
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 760
BG = (251, 250, 247)
INK = (32, 36, 40)
GHOST = (200, 197, 190)
LIGHT = (226, 223, 216)
TEAL = (40, 92, 74)
BLUE = (52, 86, 140)
PLUM = (128, 70, 110)
GREY = (118, 116, 110)
FONT_PATH = "/usr/share/fonts/adobe-source-han-sans/SourceHanSansCN-Regular.otf"
ftitle = ImageFont.truetype(FONT_PATH, 20)
fsub = ImageFont.truetype(FONT_PATH, 12)
fhead = ImageFont.truetype(FONT_PATH, 14)
fbody = ImageFont.truetype(FONT_PATH, 12)
ftick = ImageFont.truetype(FONT_PATH, 11)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def text(xy, s, font=fbody, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


class Ax:
    def __init__(self, box, xlim, ylim):
        self.x0, self.y0, self.x1, self.y1 = box
        self.xlim, self.ylim = xlim, ylim

    def pt(self, x, y):
        px = self.x0 + (x - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * (self.x1 - self.x0)
        py = self.y1 - (y - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * (self.y1 - self.y0)
        return (px, py)

    def frame(self):
        d.line([(self.x0, self.y1), (self.x1, self.y1)], fill=INK, width=2)
        d.line([(self.x0, self.y0), (self.x0, self.y1)], fill=INK, width=2)


text((44, 26), "四类线性相位 FIR：h[n] 的对称方式 × 长度奇偶", ftitle)
text((44, 56), "对称中心 α=N/2（阶数 N 与长度 N+1）；成对的样点用虚线相连，竖虚线是 α。", fsub, GREY)

# 四类：h, 阶数 N, 类型名
cases = [
    ("第一类", "h[n]=h[N−n]（偶对称），阶数 N=4（长度 5）", [1, 2, 3, 2, 1], 4,
     "z=±1 都没有必零", "低通 / 高通 / 带通 / 带阻 都能设计", 1),
    ("第二类", "h[n]=h[N−n]（偶对称），阶数 N=3（长度 4）", [1, 2, 2, 1], 3,
     "z=−1 必有零点", "低通 / 带通（不能高通、带阻）", 2),
    ("第三类", "h[n]=−h[N−n]（奇对称），阶数 N=4（长度 5）", [1, 2, 0, -2, -1], 4,
     "z=1 与 z=−1 都必有零点", "只能设计带通", 3),
    ("第四类", "h[n]=−h[N−n]（奇对称），阶数 N=3（长度 4）", [1, 2, -2, -1], 3,
     "z=1 必有零点", "高通 / 带通（不能低通、带阻）", 4),
]

positions = [(70, 96), (520, 96), (70, 426), (520, 426)]
PW, PH = 400, 300

for (name, line, h, N, zeros, use, num), (px, py) in zip(cases, positions):
    ax = Ax((px + 44, py + 66, px + PW, py + 236), (-0.7, N + 0.7), (-3.2, 3.6))
    text((px, py), f"{name} · {line}", fhead)
    # 网格零线
    axis_y = ax.pt(0, 0)[1]
    d.line([(ax.x0, axis_y), (ax.x1, axis_y)], fill=INK, width=1)
    ax.frame()
    # 对称中心
    cx = ax.pt(N / 2, 0)[0]
    d.line([(cx, ax.y0), (cx, ax.y1)], fill=PLUM, width=1)
    text((cx, ax.y0 - 14), f"α={N/2:g}", ftick, PLUM, anchor="ma")
    # 对称连线
    for n in range(N // 2 + 1):
        m = N - n
        if m == n:
            continue
        p1, p2 = ax.pt(n, h[n]), ax.pt(m, h[m])
        d.line([p1, p2], fill=GHOST, width=1)
    # 样点
    for n, v in enumerate(h):
        x, y = ax.pt(n, v)
        d.line([(x, axis_y), (x, y)], fill=GREY, width=2)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=TEAL)
        text((x, axis_y + 10 if v >= 0 else axis_y - 10), str(n), ftick, GREY, anchor="ma")
    # 脚下两行
    text((px + 2, py + 244), f"必零：{zeros}", fbody, BLUE)
    text((px + 2, py + 264), f"适用：{use}", fbody, BLUE)

text((44, 726), "四格的 h[n] 都关于同一条竖线成对：偶对称是 h[n]=h[N−n]，奇对称是 h[n]=−h[N−n]；长度奇偶决定 α 是整数还是半整数。", fsub, GREY)

img.save("/home/syzigrain/StudyMate/.learning/subjects/dsp/assets/img/pool/线性相位FIR-四类对称条件-hn对称与长度奇偶-本机生成-24.png")
print("ok")
