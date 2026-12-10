# 复习 PPT · 宋浩然_DSP_复习shr(第1章_第6章)

> 本地资料 · 原始文件：`宋浩然_DSP_复习shr(第1章_第6章).pptx`。由 PDF 机械抽取文本，公式中的部分符号（ω、π、上下标）可能丢失，遇到公式请对照原 PDF。

## 第 1 页

数字信号处理A（双语）复习1宋浩然

## 第 2 页

目录
1.信号的描述
2.离散时间信号的时域分析
3.连续时间信号的数字处理（采样）
4.离散时间信号的频域分析DTFT
5.z变换
6.离散时间系统分析
7.z域与频域系统分析

## 第 3 页

按时间和振幅的连续/离散 信号分为4类
Chapter 1  概述

## 第 4 页

Chapter 2  离散时间信号的时域分析
Elementary Operations
convolution sum，也称 linear convolution(线性卷积)
   计算两个有限长序列的线性卷积:
    列表法  (见§4.4.2),   多项式相乘 (见§6.6.1)
    matlab函数   conv(x,h)
有限长序列的圆周反转运算、圆周移位运算
    EXAMPLE 2.7
§2.2
§2.3

## 第 5 页


## 第 6 页


## 第 7 页


## 第 8 页

复序列的共轭对称性（可由实序列的奇偶对称性推广得到）
    conjugate-symmetric(共轭对称序列)与
    conjugate-antisymmetric(共轭反对称序列)
    习题 2.22(b)
复序列的共轭对称及共轭反对称部分
                                        conjugate-symmetric part and
                                        conjugate-antisymmetric part
  习题 2.21(a) (c)
§2.3.3

## 第 9 页


## 第 10 页


## 第 11 页

正弦序列的周期性判断，如果为周期序列，求出
    fundamental period
    EXAMPLE 2.12
  习题 2.39(d)
典型序列
             作为基本信号表示任意时域序列
§2.4

## 第 12 页


## 第 13 页


## 第 14 页


## 第 15 页

§2.5
数字角频率是模拟角频率对采样频率的归一化
sampling
  采样频率FT 、采样周期T、模拟频率F (Hz)、模拟角频率
      (rad/sec)和normalized angular frequency     的对应关系
采样周期过大，会造成混叠(aliasing)现象。 EXAMPLE 2.15
采样频率满足一定条件，可无混叠，见§3.8 采样定理

## 第 16 页


## 第 17 页

采样前后信号在频域上的关系
Sampling theorem(采样定理)
§ 3.8 连续信号的数字处理
EXAMPLE 3.18
习题 3.60, 3.61
rad/sec
Hz

## 第 18 页


## 第 19 页


## 第 20 页


## 第 21 页


## 第 22 页

前后两个滤波器的类型：模拟低通滤波器
各自的作用：前者抗混叠，后者平滑
Complete block-diagram

## 第 23 页


## 第 24 页


## 第 25 页


## 第 26 页

Chapter 3  离散时间信号的频域分析
 DTFT特性（连续性、周期性；幅度谱和相位谱）
§3.2 DTFT
The DTFT X(ej) of a sequence x[n] is a continuous function of ,
It is also a periodic function of  with a period       :
for any integer k

## 第 27 页

  DTFT对称性
   实序列的频谱对称性
Table 3.1
实偶      实偶
实奇      虚奇
实          共轭对称
时域   频域
习题 3.30, 3.31(c)

## 第 28 页


## 第 29 页

   Sequence                        DTFT
Table 3.3: Commonly used DTFT pairs

## 第 30 页


## 第 31 页


## 第 32 页


## 第 33 页


## 第 34 页


## 第 35 页

  DTFT定理
Table 3.4
Theorem                     Sequence             DTFT
Parseval’s Theorem
Modulation                     g[n]h[n]
Differentiation-in-frequency      ng[n]                j dG(e j)/d
Frequency-shifting       e j0ng[n]              G(e j( −0))
h[n]                    H(e j)
g[n]                    G(e j)

## 第 36 页


## 第 37 页


## 第 38 页


## 第 39 页


## 第 40 页


## 第 41 页

Chapter 6  z变换
§6.1  z变换定义、计算（含确定ROC）、和DTFT关系
§6.2  零点、极点的概念
§6.3  几类序列的z变换ROC特点
§6.4  逆z变换:部分分式展开法
§6.5  z变换定理
§6.6  利用多项式相乘求卷积
§6.7  传递函数
           可用H(z)的零极点分布估计           的形状
判断LTI系统的稳定性和因果性

## 第 42 页

§6.1 z变换定义
z变换和DTFT关系

## 第 43 页


## 第 44 页


## 第 45 页


## 第 46 页


## 第 47 页


## 第 48 页


## 第 49 页


## 第 50 页


## 第 51 页


## 第 52 页

Finite-length sequence
§6.3 几类序列的z变换ROC特点
§6.2  零点、极点的概念

## 第 53 页

Infinite-length sequence
right-sided sequence
left-sided sequence
two-sided sequence
习题 6.7
§6.3 几类序列的z变换ROC特点

## 第 54 页

习题 6.13(a)
§6.4 逆z变换:部分分式展开法
§6.5
Table 6.2

## 第 55 页


## 第 56 页

Chapter 4  离散时间系统
线性、时不变性、因果性、稳定性的判断
   linear?
   time-invariant?
   causal?
   stable?
§4.2
习题 4.3 (b)
§4.3
input
output

## 第 57 页


## 第 58 页


## 第 59 页


## 第 60 页


## 第 61 页


## 第 62 页


## 第 63 页


## 第 64 页


## 第 65 页


## 第 66 页


## 第 67 页

 i/o
LTI系统的因果性、稳定性条件
§4.4  LTI system
EXAMPLE 4.14

## 第 68 页

cascade connection(级联)
i/o
parallel connection
§4.5

## 第 69 页

FIR系统(h[n]有限长) ,   IIR系统(h[n]无限长) i/o
recursive 递归系统 ,    nonrecursive 非递归系统
§4.7
§4.8  （可与§ 6.7一起复习）
frequency response
input
output

## 第 70 页

frequency response
（也具有DTFT谱的特点）
（经DTFT卷积定理得到，反映了滤波概念）

## 第 71 页


## 第 72 页


## 第 73 页

习题 6.47(a)(b)
§6.6 利用多项式相乘求线性卷积
§6.7 传递函数

## 第 74 页


## 第 75 页


## 第 76 页

6.7.4
频响的几何估计法——利用H(z)的零极点估计频响形状
x

## 第 77 页


## 第 78 页


## 第 79 页


## 第 80 页


## 第 81 页

LTI系统的因果性、稳定性条件
习题 6.81 (a)(b)
因果稳定的LTI系统，所有极点均在单位圆内部。

## 第 82 页

Determine the difference equation;
Determine the impulse response;
Determine the causality.
Consider a LTI stable system

## 第 83 页

(a)
difference equation
(b)
stable system
(c)
不满足因果系统的条件( ROC：                    )，
是非因果系统

## 第 84 页

一个具有下列系统函数的线性时不变因果系统
画出零极点分布图，指出收敛区域；
求系统的单位脉冲响应h[n]；
写出差分方程；
系统稳定吗？如不稳定，请给出一个满足同样差分方程的稳定系统的单位脉冲响应。

## 第 85 页

零点
极点
收敛域
(1)
因果系统

## 第 86 页

收敛域
(2)

## 第 87 页

差分方程
(3)

## 第 88 页

不包含单位圆，该系统不稳定。
收敛域
满足同样差分方程的稳定系统:
(4)
收敛域           ，

## 第 89 页


## 第 90 页

零点
极点
(1)

## 第 91 页

当收敛域为
(2)
非因果、不稳定系统
非因果、不稳定系统
因果、稳定系统
当收敛域为
当收敛域为

## 第 92 页

(3)
(4)
选因果、稳定系统，收敛域为
(5)   高通

## 第 93 页

Chapter 5  离散频域
matrix form
§5.2
DFT
IDFT
matlab函数   fft(x,M)        ifft(X,M)

## 第 94 页

求序列                                         的4点DFT。

## 第 95 页

§5.3 relation between DTFT and DFT
§5.3.4  sampling the Fourier transform
习题 5.25, 5.68

## 第 96 页

§5.4 circular convolution 圆周卷积
习题 5.32, 5.76
圆周卷积的计算
    时域按定义计算                  EXAMPLE 5.7
    Tabular Method                  EXAMPLE 5.9
    DFT-based approach          EXAMPLE 5.11

## 第 97 页

§5.6  DFT对称性
习题 5.45,
         5.46
Table 5.2
real sequence
习题 5.43

## 第 98 页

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

## 第 99 页

通常也称为快速卷积，因为计算DFT有快速算法FFT(§11.3.2 ) 。
对x[n]，h[n]补零延长到L点，
(1) X[k]=DFT{x[n]} ，L点
(2) H[k]=DFT{h[n]} ，L点
(3) Y[k]= X[k]H[k]
(4) y[n]=IDFT{Y[k]} ，L点
若x[n]长度为N， h[n]长度为M，
用DFT求线性卷积的步骤：

## 第 100 页

§5.10.3
Overlap-Add method
长序列的重叠相加法、重叠保留法
