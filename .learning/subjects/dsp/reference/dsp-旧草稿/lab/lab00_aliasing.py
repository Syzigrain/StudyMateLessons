"""lab00 —— 第 1 周实验：混叠、DFT 的两个基本现象

依赖：仅 numpy。运行：python lab00_aliasing.py

目标不是"跑出结果"，而是：先预测，再运行，再逐行解释数字。
"""

import numpy as np


def section(title: str) -> None:
    print("\n" + "=" * 64)
    print(title)
    print("=" * 64)


# ---------------------------------------------------------------- 实验 1
section("实验 1：1 kHz 正弦以 1.5 kHz 采样 —— 混叠")

fs = 1500.0          # 采样率 Hz
f0 = 1000.0          # 信号频率 Hz
Nyquist = fs / 2     # 奈奎斯特频率
n = np.arange(20)    # 取 20 个样本
t = n / fs

print(f"采样率 fs = {fs:.0f} Hz，奈奎斯特频率 = {Nyquist:.0f} Hz")
print(f"信号频率 f0 = {f0:.0f} Hz  ->  f0 > fs/2 ? {f0 > Nyquist}  (违反采样定理)")
print(f"样本时刻 t[n] = n/fs，前 5 个：{np.round(t[:5], 6)} s")

x = np.cos(2 * np.pi * f0 * t)

# 混叠频率公式：f_alias = |f0 - fs * round(f0/fs)|，结果落在 [0, fs/2]
k = round(f0 / fs)
f_alias = abs(f0 - k * fs)
print(f"\n混叠频率 f_alias = |{f0:.0f} - {fs:.0f}*{k}| = {f_alias:.0f} Hz")

y = np.cos(2 * np.pi * f_alias * t)   # 一个"低得多"的正弦

err = np.max(np.abs(x - y))
print(f"两个信号的样本最大差异 max|x - y| = {err:.3e}")
print("前 6 个样本 x[n] =", np.round(x[:6], 6))
print("前 6 个样本 y[n] =", np.round(y[:6], 6))
print("\n结论：采样后无法区分 1000 Hz 与 500 Hz —— 混叠不是错觉，是信息已被丢弃。")

# 提高采样率后不再混叠
fs2 = 3000.0
f_alias2 = abs(f0 - round(f0 / fs2) * fs2)
print(f"\n若 fs = {fs2:.0f} Hz（> 2*f0 = {2*f0:.0f} Hz）：round(f0/fs) = {round(f0/fs2)}，"
      f"公式给出 f_alias = {f_alias2:.0f} Hz")
print("即采样后它还是它自己，没有别的频率来'冒充'它 —— 这就是不混叠。")


# ---------------------------------------------------------------- 实验 2
section("实验 2：cos(2*pi*7*n/64) 的 64 点 DFT —— 为什么有两个峰")

N = 64
k0 = 7
nn = np.arange(N)
xn = np.cos(2 * np.pi * k0 * nn / N)

X = np.fft.fft(xn)
mag = np.abs(X)
peak_bins = np.argsort(mag)[::-1][:4]

print(f"N = {N}, 信号恰好在第 k0 = {k0} 个 bin 上（整数个周期）")
print("|X[k]| 最大的 4 个 bin 及幅度：")
for b in peak_bins:
    print(f"   k = {b:2d}   |X[k]| = {mag[b]:.6f}   归一化 = {mag[b]/N:.6f}")
print(f"\n理论：实数余弦 -> 两个共轭对称的峰，各为 N/2 = {N/2:.0f}，其余为 0。")
print(f"第 {N-k0} 个 bin 对应角频率 2*pi*{N-k0}/{N} = {-2*np.pi*k0/N:.4f} rad/sample")
print(f"与 -2*pi*{k0}/{N} 相差 2*pi，在离散频率里是同一个点 -> 这就是'负频率'。")


# ---------------------------------------------------------------- 实验 3
section("实验 3：频率不在 bin 上时发生什么 —— 频谱泄漏")

N = 64
for cycles in (8.0, 8.5):
    nn = np.arange(N)
    xn = np.cos(2 * np.pi * cycles * nn / N)
    mag = np.abs(np.fft.fft(xn)) / N
    top = np.argsort(mag)[::-1][:6]
    print(f"\n信号含 {cycles} 个周期（{cycles:g} 个 bin 宽）：")
    print("   |X[k]|/N 最大的 6 个 bin：", [(int(b), round(float(mag[b]), 4)) for b in top])
    print(f"   峰值 = {mag.max():.4f}，非零 bin 数 = {(mag > 1e-9).sum()}")
print("\n结论：整周期截断 -> 能量集中；非整周期截断 -> 能量扩散到所有 bin（泄漏）。")
print("这正是模块 M2 要解决的'加窗'问题：泄漏来自截断，不来自 DFT 本身。")
