# 复习 PPT · 宋浩然_DSP_复习shr(第7章_第11章)

> 本地资料 · 原始文件：`宋浩然_DSP_复习shr(第7章_第11章).pptx`。由 PDF 机械抽取文本，公式中的部分符号（ω、π、上下标）可能丢失，遇到公式请对照原 PDF。

## 第 1 页

Chapter 5  离散频域
matrix form
§5.2
DFT
IDFT
matlab函数   fft(x,M)        ifft(X,M)

## 第 2 页


## 第 3 页


## 第 4 页

求序列                                         的4点DFT。

## 第 5 页

§5.3 relation between DTFT and DFT
§5.3.4  sampling the Fourier transform
习题 5.25, 5.68

## 第 6 页


## 第 7 页


## 第 8 页


## 第 9 页


## 第 10 页

§5.4 circular convolution 圆周卷积
习题 5.32, 5.76
圆周卷积的计算
    时域按定义计算                  EXAMPLE 5.7
    Tabular Method                  EXAMPLE 5.9
    DFT-based approach          EXAMPLE 5.11

## 第 11 页


## 第 12 页


## 第 13 页


## 第 14 页


## 第 15 页


## 第 16 页


## 第 17 页


## 第 18 页


## 第 19 页


## 第 20 页


## 第 21 页


## 第 22 页

§5.6  DFT对称性
习题 5.45,
         5.46
Table 5.2
real sequence
习题 5.43

## 第 23 页


## 第 24 页

§5.7 DFT定理
习题 5.55
§5.10
Table 5.3
L点圆周卷积和线性卷积的关系
    L点圆周卷积是线性卷积以L为周期的周期延拓，再取
    主值序列。
    当L     线性卷积的长度时，圆周卷积等于线性卷积
用DFT求线性卷积
Figure 5.11

## 第 25 页


## 第 26 页

通常也称为快速卷积，因为计算DFT有快速算法FFT(§11.3.2 ) 。
对x[n]，h[n]补零延长到L点，
(1) X[k]=DFT{x[n]} ，L点
(2) H[k]=DFT{h[n]} ，L点
(3) Y[k]= X[k]H[k]
(4) y[n]=IDFT{Y[k]} ，L点
若x[n]长度为N， h[n]长度为M，
用DFT求线性卷积的步骤：

## 第 27 页


## 第 28 页


## 第 29 页


## 第 30 页

Chapter 11  FFT
§11.3
DFT
习题 11.12, 11.32

## 第 31 页

DFT 与DTFT的关系：
DFT 与z-transform的关系：
DTFT 与z-transform的关系：

## 第 32 页


## 第 33 页


## 第 34 页


## 第 35 页


## 第 36 页

§11.3.2
N=8时基2按时间抽取的FFT运算流图
N=8时基2按频率抽取的FFT运算流图
N=4时基2按时间抽取的FFT运算流图
N=4时基2按频率抽取的FFT运算流图
●   FFT(fast Fourier transform):
   fast algorithms for computing the DFT
The basic idea is to decompose successively the N-point DFT computation into computations of smaller-size DFTs and to take advantage of the    periodicity and symmetry properties of

## 第 37 页

 Fig 11.24  Flow-graph of the decimation-in-time(DIT)
                  FFT algorithm for N=8

## 第 38 页

 Fig 11.28  Flow-graph of the decimation-in-frequency
                  (DIF) FFT algorithm for N=8

## 第 39 页

Flow-graph of decimation-in-time(DIT) FFT algorithm for N=4
Flow-graph of decimation-in-frequency (DIF) FFT algorithm for N=4

## 第 40 页

x[n] = { 1, 2, 0, 1 }
4-point DFT  X[k] = ?
N=4

## 第 41 页

§11.3.4
用FFT实现IDFT的步骤
FFT的应用
快速卷积(见§5.10 用DFT求线性卷积)

## 第 42 页


## 第 43 页


## 第 44 页


## 第 45 页


## 第 46 页

        Chapter 7 LTI Discrete-Time Systems in the                           Transform-Domain
4种理想滤波器的频谱响应
4类线性相位FIR滤波器
    h[n]特点
            特点
    零点特性
几种简单滤波器
    3dB截止频率
    FIR notch filter
    会判断是哪一种滤波器(低通、高通、带通或者带阻)

## 第 47 页


## 第 48 页


## 第 49 页


## 第 50 页


## 第 51 页


## 第 52 页


## 第 53 页


## 第 54 页


## 第 55 页

ideal digital filters
4种理想滤波器的频谱响应
lowpass
highpass
bandpass
bandstop
低通
高通
带通
带阻

## 第 56 页


## 第 57 页

The condition for linear-phase FIR filters
The phase response of four types of linear-phase FIR filters
(7.48)    P323
(7.62)    P328
(7.52)    P323
4类线性相位FIR滤波器

## 第 58 页

four types of linear-phase FIR filters
     举例如下
P324-325
Type 1
Type 2
Type 3
Type 4
odd length, degree N is even
even length, degree N is odd
odd length, degree N is even
even length, degree N is odd
习题 7.45

## 第 59 页

线性相位FIR滤波器的零点特性
习题 7.39
EXAMPLE 7. 8

## 第 60 页

线性相位FIR滤波器有一个零点           ,  则                 ，
                        和                     必然也是其零点。

## 第 61 页


## 第 62 页


## 第 63 页


## 第 64 页


## 第 65 页


## 第 66 页


## 第 67 页

几种简单滤波器
    3-dB cutoff frequency
    FIR notch filter
notch frequency
判断是哪一种滤波器(低通、高通、带通或者带阻)
低通
低通
高通
高通
习题 7.57(a)

## 第 68 页

Chapter 8 滤波器结构
FIR滤波器实现结构
    direct form 直接型
    cascade form 级联型
    linear-phase FIR structures 线性相位型 (线性相位FIR
                                                                      滤波器)
IIR滤波器实现结构
    direct form I     直接I型
    direct form II    直接II型 (canonic)
    cascade form     级联型
    parallel form I  并联I型
习题 8.13 (a) (b) (c)
习题 8.24(a) , 8.28 (a) (b) (c) (d)

## 第 69 页

Figure 8.5(a)
FIR滤波器实现结构
direct form 直接型

## 第 70 页

Figure 8.6
FIR滤波器实现结构
cascade form 级联型

## 第 71 页

Figure 8.9(a) Type 1
Figure 8.9(b) Type 2
linear-phase FIR structures 线性相位型

## 第 72 页

IIR滤波器实现结构
Figure 8.13(a)
 direct form I
Figure 8.14(a) direct form II
canonic

## 第 73 页

direct form II

## 第 74 页

IIR滤波器实现结构
Figure 8.18 cascade form

## 第 75 页

cascade form

## 第 76 页

IIR滤波器实现结构
Figure 8.20(a) parallel form I

## 第 77 页

parallel form I

## 第 78 页

Chapter 9  IIR滤波器设计
双线性变换的特点
双线性变换设计法的思路
基于双线性变换法、用Butterworth模拟低通原型或其它给定的模拟滤波器设计IIR数字滤波器
IIR和FIR的比较
§9.2~9.3 bilinear transformation

## 第 79 页

Simplified Bilinear Transformation

## 第 80 页


## 第 81 页

s-plane
z-plane
1
-1
the imaginary axis
in the s-plane
left-half s-plane
bilinear transformation

## 第 82 页

causal and stable Ha(s)
causal and stable  G(z)
a pole in the left-half s-plane
a pole inside the unit circle
in the z-plane

## 第 83 页

Nonlinear mapping introduces a distortion in the frequency axis called frequency warping
prewarping(预畸变) is required in Step 1

## 第 84 页

双线性变换法只适合设计piecewise constant magnitude 滤波器。
预畸变不能在整个频率段消除非线性畸变，只能消除滤波器在特征频率点的畸变。

## 第 85 页


## 第 86 页


## 第 87 页


## 第 88 页


## 第 89 页


## 第 90 页


## 第 91 页


## 第 92 页


## 第 93 页


## 第 94 页

用双线性变换法设计一个三阶(third-order)巴特沃思数字低通滤波器, 采样频率为 4 kHz，3dB截止频率为 1 kHz。
Butterworth polynomial

## 第 95 页

解：
third-order,

## 第 96 页


## 第 97 页

Supplementary Problem 1:
Using the bilinear transformation and a lowpass analog Butterworth prototype filter, design a lowpass digital filter operating at a rate of 40 kHz and having the following specifications: passband edge frequency being 10 kHz with the attenuation 3 dB, stopband edge frequency being 15 kHz with the attenuation 35 dB.

## 第 98 页

Supplementary Problem 2:
Using the bilinear transformation and a normalized lowpass analog Butterworth filter                                  .
Design a second-order lowpass digital filter with 3-dB cutoff frequency 3kHz and operating at a sample rate of 12kHz.
Determine the system function of the desired lowpass digital filter.
Draw the canonical realization form of the designed filter.

## 第 99 页

Chapter 10  FIR滤波器设计

## 第 100 页


## 第 101 页


## 第 102 页


## 第 103 页


## 第 104 页

窗口法设计FIR滤波器的步骤
§10.2
习题 10.17 (a)

## 第 105 页

影响性能的因素
  窗口长度、窗口形状
  → 窗谱参数（主瓣宽度、相对旁瓣电平）
  → 滤波器过渡带宽度、最小阻带衰减
                                     Gibbs现象
rectangular window
  主瓣宽度
a main lobe centered at ω = 0

## 第 106 页


## 第 107 页

吉布斯现象

## 第 108 页

10.2.4  Fixed Window Functions
Example 10.6(修改):  Desired specifications of a lowpass filter: passband edge p= 0.3 , stopband edge s= 0.5 , minimum stopband attenuation s=40dB.
Design an FIR filter with the smallest length meeting
the specifications using the approach based on fixed window functions.
Table 10.2: Properties of some fixed window functions

## 第 109 页

Solution：
(1)
Hann(Hanning):
Hamming:
Blackman:

## 第 110 页

(2)
From Table 10.2, s  = 40dB can be achieved using Hann, Hamming and Blackman windows.  Hann window will have the smallest length.
length

## 第 111 页

(3)

## 第 112 页

Example: Designing FIR digital filter with window method:
a) Using the inverse DTFT, derive the  impulse response of an ideal lowpass digital filter with cutoff frequency ωc .
b) Using a rectangular window, design a length
    N=11 lowpass FIR filter of cutoff frequency
    ωc = 0.3 π.

## 第 113 页

Solution：
a)
b)

## 第 114 页

length  11

## 第 115 页


## 第 116 页
