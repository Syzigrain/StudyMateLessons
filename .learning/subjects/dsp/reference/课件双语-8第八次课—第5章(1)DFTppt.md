# 双语课件 · 8第八次课—第5章(1)DFTppt

> 本地资料 · 原始文件：`8第八次课—第5章(1)DFTppt.pdf`。由 PDF 机械抽取文本，公式中的部分符号（ω、π、上下标）可能丢失，遇到公式请对照原 PDF。

Review
   Input sequence                                     Output sequence

 x[n]                       Discrete-Time                          y[n]
X ( e j )                     System
                                                              Y ( e j )


    频域：h[ n]  H ( e j )


             H ( e j )  Y ( e j ) / X ( e j )
                                  j k                           j
                 j   M
                           p
                       k 0 k  e          p     M
                                                 k 1 (1     e      )
             H (e )  N           j k
                                           0
                                               N            k

                     k 0 d k e          d 0  k 1 (1  k e  j )
                            p0 j ( N  M )  kM1 (e j   k )
                              e            N        j
                            d0               k 1 (e  k )

                            Review

4.8节重要结论：

  e j0 n 
           H
              H (e j0 ) e j0 n  H (e j0 ) e j (0 n  (0 ))   （4.69）
  cos(0 n) 
             H
                H (e j0 ) cos(0 n   ( 0 ))               (4.86)
  sin(0 n) 
             H
                H (e j0 ) sin(0 n   (0 ))              (4.86)


                                            切记：输入输出信号都是时域信号

                                Review
                     系统频响对系统分析的意义
                                     
                                1
                                  
                                           j     j n
                        x[n]        X ( e    ) e      d      信号分解为基信
                               2                            号的线性叠加


                        e j0 n 
                                 H
                                    H (e j0 ) e j0n          基信号通过
                                                                系统的响应


                           1 
                                                              d
                                         j         j    j n
                   y[n]           H ( e    ) X ( e    )e           线性系统：输出
                          2    
                                                                    为各个基信号响
                                                                    应的线性叠加
•Thus, by appropriately choosing the values of the magnitude function
|H(ej)| of the LTI digital filter at frequencies corresponding to the frequencies
of the sinusoidal components of the input, some of these components can be
selectively heavily attenuated or filtered with respect to the others

           Chapter 5
Finite-Length Discrete Transforms

5.2 The Discrete Fourier Transform
  (5.2.2小节和5.2.4小节不看）

5.3 Relation Between the DTFT and the DFT
    and Their Inverses

5.2 The Discrete Fourier Transform
5.2.1 Definition
                         
            j                     j n
DTFT： X ( e    )        x[ n ]e
                       n  
                                    序列 x[n] 的长度变为有限长，长度为N
                       N 1
         X N (e j )   x[n]e  j n
                       n 0

                                     连续频率  的长度变为离散的频率
                                          2
                                     k     k k 0 N 1
                                          N
                N 1               2 k
                              j
        X [k ]   x[n]e
                                        n
                                    N
                                            k 0   N 1
                n 0

5.2 The Discrete Fourier Transform
5.2.1 Definition
● Definition - The Discrete Fourier Transform (DFT) of
the length-N time-domain sequence x[n] ( 0  n  N  1 ) is
                  N 1           2 k
                            j
         X [k ]   x[n]e
                                      n
                                  N
                                          k 0    N 1
                  n 0

IDFT:
                       2 k
          1 N 1               1 N 1
                                                       2 k
    x[n]   X [k ]e            X [k ]e
                     j      n
                                          jk n
                        N
                                                  k         k 0   N 1
          N n 0               N k 0                   N

§5.2 The Discrete Fourier Transform
 5.2.1 Definition
                N 1             2 k
                            j
         X [k ]   x[n]e
                                      n
                                  N
                                          k 0   N 1
                n 0

  在DFT定义式中 X [k ] 里的k代表的实际频率位置为多少？
                   2 k
        k 代表频率k =      k  0 N 1
                       N
  x[n] 的序号n代表的实际时间位置是什么（采样间隔为T） ？
         n代表时间nT
  在DFT的定义式里时域信号是什么类型的信号(连续或离散)，长度是多少？通过
  定义式的哪个参数可以看出来？
   时域信号x[n]是离散时间信号,长度为N , 可通过定义式中参数n看出

  计算出的 X [k ]是什么类型的信号(连续或离散)，长度是多少?通过定义式的哪个参数可
  以看出来？

   频域信号X [k ]是离散时间信号,长度为N , 可通过定义式中参数k 看出

§5.2 The Discrete Fourier Transform
 5.2.1 Definition

 DFT作为一种傅里叶变换，它把信号做分解的基信号是什么？

                   2 k
       1 N 1             1 N 1
                                             2 k
 x[n]   X [k ]e N   X [k ]e jk n
                 j      n
                                        k         k 0   N 1
       N n 0             N k 0              N
                                基信号：时域离散频率也离散的复正弦信号

5.2.1 Definition
   X[k]是实函数还是复函数，是否是周期函数，周期是多少？

  Since e  j 2kn / N is a periodic sequence in k with a period N, it follows from
  Eq(5.7) that X[k] can also be considered as a periodic sequence with a
  period N in k in the range    k   ，
                   N 1             2 ( k  N )      N 1            2 k                N 1               2 k
                               j                                j                                     j
        X [k  N ]   x[n]e                           x[n]e                  e  j 2 n   x[n]e
                                                 n                         n                                      n
                                         N                             N                                      N

                   n 0                               n 0                                n 0

                 X [k ] k  0             N 1

  However, we shall consider the DFT X[k] to be a length-N sequence in
  the transform domain by restricting the frequency domain integer
  variable k to be in the range 0  k  N  1 , Often, the length-N DFT
  sequence is referred to as the N-point DFT

                       5.2.1 Definition
DFT:                            2 k
                N 1       j
       X [k ]   x[n]e
                                     n
                                 N
                                         k 0   N 1
                n 0
                   N 1
       X (e jk )   x[n]e  jk n      k 0   N 1
                   n 0

问题： DFT存在的 条件？


 Since the computation of the DFT samples involves a
 finite sum, for a finite-length time-domain sequence
 with finite sample values, the DFT always exists .

5.2.1 Definition
  引入变量 WN 后，DFT的表示形式 ，WN的表达式。


                         记住

  5.2.1 Definition (N-point DFT of a length-N sequence)

             DFT的三种形式                                               IDFT的三种形式
                              2 k                                N 1          2 k
             N 1                                              1
                                                         x[n]   X [k ]e
                           j                                               j        n
X [k ]   x[n]e                                                                         0  n  N 1
                                   n
                                         0  k  N 1
                               N                                                 N

             n 0
                                                               N k 0
                    N 1
                                                2 k
X (e   jk
             )   x[n]e        jk n
                                           k                 1 N 1
                    n 0                         N       x[n]   X [k ]e jk n          0  n  N 1
                                                               N k 0
                                          0  k  N 1
             N 1
                                                               1 N 1
X [k ]   x[n]WNkn                    0  k  N 1      x[n]   X [k ]WN
                                                                          kn
                                                                                         0  n  N 1
             n 0                                              N k 0

5.2.1 Definition

5.2.1 Definition

5.2.1 Definition

5.2.1 Definition


                   0  r  N 1

5.2.1 Definition
             N 1
                       1  W  Nm
                                   N ,       for m  N
            
                                                                                2
                   mn
                 WN        N
                              m
                                                            (WN N  e
                                                                           j
                                                                                N
                                                                                   (  N )
                                                                                               e j 2  1)
            n 0       1  WN      0,       otherwise

    N 1
                          N ,    for k  r  N ,        an integer
    W     ( k r ) n
           N             
    n 0                  0,    otherwise
    N 1
                       N ,       for k  r  N ,       an integer
    W     (k r )n
           N          
    n 0               0,       otherwise


                                               0  r  N 1

5.2.2 Computational Complexity Issue
                 N 1             2 k
                             j
          X [k ]   x[n]e
                                       n
                                   N
                                           0  k  N 1
                 n 0


                                                          2
复数乘法次数（the number of complex multiplication）：N


复数加法次数（the number of complex addition）： N  ( N  1)

    5.2.3 Matrix Relations
         N 1
X [k ]   x[n] e  j 2kn / N   0  k  N 1
         n 0


        x[0]       X [0] 
        x[1]  DFT  X [1] 
                            
                             
                             
        x[ N  1]  X [ N  1]

            5.2.3 Matrix Relations
                             N 1                 N 1             2 k      N 1
                                                              j
   X (e jk )  X [k ]   x[n]e  jk n   x[n]e                            x[n]WNkn
                                                                        n
                                                                    N

                             n 0                 n 0                       n 0


                                                                                         x[0] 
                                                                                         x[1] 
                  2 k              2 k                              2 k
X [k ]  [exp(- j       0) exp(- j      1)                  exp(- j       ( N  1))]           
                   N                 N                                 N                          
                                                                                                  
                                                                                         x[ N  1]
                                                     x[0] 
                                                     x[1] 
   X [k ]  [WNk 0 WNk 1          WNk ( N 1) )]           
                                                              
                                                              
                                                     x[ N  1]

         5.2.3 Matrix Relations

 X [0]   W       00
                    N      W   01
                               N         W  0( N 1)
                                            N
                                                          x[0] 
 X [1]           10        11          1( N 1)               
             W  N      W   N         W  N             x[1] 
                                                                 
             ( N 1)0               ( N 1)( N 1)             
 X [ N  1] WN
                           ( N 1)1
                          WN           WN                 x[ N  1]

5.2.3 Matrix Relations

             5.2.3 Matrix Relations
      X [0]   WN00          WN01           WN0( N 1)   x[0] 
      X [1]          10          
                                    11             1( N 1)  
                                                                        x[1]  
                    W
                  N          W   N           WN                          
                                                                         
                  ( N 1)0                  ( N 1)( N 1)             
      X [ N  1]  
                   N
                    W          WN
                                 ( N 1)1
                                               WN                 x[ N  1]


                                             矩阵行数是DFT的点数，矩阵列数是时域
1. 矩阵维数和什么有关 ?                               序列的长度
2. 矩阵元素是什么，有什么规律 ?                           WNkn：k是行-1，n是列-1

5.2.3 Matrix Relations

5.2.3 Matrix Relations
1
  DN DN  I
      *

N


                 1 *
              x  DN X
                 N

            5.2.3 Matrix Relations

• Example: Compute 4 points DFT of sequences x[n]={5,0,-3,4}
                      1 1 1 1   5   6 
                      1  j 1 j   0  8  j 4
           X  D4 x                         
                      1 1 1 1  3  2 
                                              
                      1 j 1  j   4  8  j 4 


                 1 1 1 1 
                 1  j 1 j       说说为什么此处值是 –j ？
            D4               
                 1 1 1 1                                j
                                                                 2
                                   W4(行-1)(列-1)=W41 =e         4
                                                                      j
                 1  j  1  j 

§5.3 Relation Between the DTFT and the DFT and
      Their Inverses
5.3.1 Relation with DTFT (用数学表达式说说DTFT与DFT之间的关系)
                 N 1                 2 k
                                 j
     X [k ]   x[n]e
                                           n
                                       N
                                                  k 0   N 1
                 n 0


                          
            j                            j n
     X (e        )       x[n]e
                        n  

§5.3 Relation Between the DTFT and the DFT and
      Their Inverses
5.3.1 Relation with DTFT (用语言说说DTFT与DFT之间的关系)


    The N-point DFT sequence X [k ] is precisely the set of
                                                      j
    frequency samples of the Fourier transform  X ( e    ) of
    the length-N sequence x[n] at N equally spaced
    frequencies

 5.3.2 Numerical Computation of the
       DTFT Using the DFT

这一节的标题中的数值计算（Numerical Computation）是
什么意思？

数值计算 指有效使用数字计算机求数学问题近似解的方法与过
程，以及由相关理论构成的学科。数值计算主要研究如何利用
计算机更好的解决各种数学问题。

是否可以在数字设备上计算存储DTFT所有频率点上的频谱值？

                          
         X ( e j )      x[ n ]e  j n
                        n  

    5.3.2 Numerical Computation of the
          DTFT Using the DFT
                             j
             j   p    p e            pM e  j M
了解：计算并画出 H (e )   0     1
                                                     给出的离散
                  d 0  d1e  j       dNe  j N
   时间傅里叶变换
% Program P3_1
% Evaluation of the DTFT
clf;
% Compute the frequency samples of the DTFT
w = -4*pi:8*pi/511:4*pi;
num = [2 1];den = [1 -0.6];
h = freqz(num, den, w);
plot(w/pi,abs(h))（或者stem(w/pi,abs(h))）

    5.3.2 Numerical Computation of the
          DTFT Using the DFT
                                 j
                    p     p  e          pM e  j M
了解：计算并画出 H (e j )  0      1
                                 j            j N
                                                       给出的离散时
   间傅里叶变换            d 0  d 1e          dNe
    plot(w/pi,abs(H))                     stem(w/pi,abs(H))

5.3.2 Numerical Computation of the DTFT Using DFT
    如果要用DFT完成DTFT的数值计算,对DFT定义式
    中的参数有何要求?


                   （时域序列长度和频域采样点数可以不相等）

        5.3.2 Numerical Computation of the
              DTFT Using the DFT
  • Example


                                            15

x[n]  cos(3 n / 8)   n  0 15   X [k ]   x[n]e  j 2 kn /16   k  0 15
                                           n 0

     5.3.2 Numerical Computation of the
           DTFT Using the DFT


                                            15
x[n]  cos(3 n / 8)   n  0 15   X [k ]   x[n]e  j 2 kn /128   k  0 127
                                           n 0

     5.3.2 Numerical Computation of the
           DTFT Using the DFT


                                            15
x[n]  cos(3 n / 8)   n  0 15   X [k ]   x[n]e  j 2 kn /512   k  0 511
                                           n 0

      5.3.2 Numerical Computation of the
            DTFT Using the DFT


                                                     
                                         j                    j n
x[n]  cos(3 n / 8)   n  0 15   X (e        )     x[ n ]e
                                                   n  

5.3.2 Numerical Computation of the
      DTFT Using the DFT


                          通过补零时域序列长度和
                          频域采样点数相等

       5.3.2 Numerical Computation of the
             DTFT Using the DFT
DFT在数字信号处理中的作用是什么？
                    
• DTFT X (e )   x[n]e  j n is the Fourier Transform of
             j

                   n 
  discrete-time sequence. The spectrum is continuous. Thus
  it can not be processed by digital system because the
  digital system could only process discrete sequence.

• The DTFT can only be evaluated by the digital system
  at discrete frequency point.
                   N 1             2 k
                               j
            X [k ]   x[n]e
                                         n
                                     N
                                             k 0   N 1
                   n 0

5.3.3 DTFT from DFT by Interpolation


               ?
      X [k ]       X (e j )

5.3.3 DTFT from DFT by Interpolation


                                    2 k
                              (       )
                                     N

5.3.3 DTFT from DFT by Interpolation
           1 N 1         2k
   X (e )   X [k ]( 
        j
                              )
           N k 0          N


                                                          j
                                              X [k ]   X (e )


                      1      0
    ( )  2 / N  
                      0    1   N 1


   X (e j )  2 / N  X [ ]   0   N 1

  5.3.3 DTFT from DFT by Interpolation
把这一小节的内容和公式（3.82）的含义联系在一起对照理解。


                回顾：时域采样恢复


                              公式（3.82）

5.3.4 Sampling the Fourier Transform

   5.3.4 Sampling the Fourier Transform


1 N 1  k ( n ) 1   for      n  mN 或n   mN
      WN        
N k 0            0   otherwise

 5.3.4 Sampling the Fourier Transform
                                         x[n]
                                             DTFT
                                       X ( e j )
               频域采样点数                         一个周期
                                              N点采样
                                 Y [ k ]  X ( e j k )
                                             IDFT
                                         y[n]


结论：频域采样带来时域序列的周期复制

   5.3.4 Sampling the Fourier Transform
周期信号


                                                      x[n  N ]
                                              x[n]        M
                                x[n  N ]      M
                                    M           N


                                                      x[n  N ]
                                               x[n]     M
                                  x[n  N ]      M
                                        M
                                                N

这一小节要讲的内容就是频域采样带来的时域信号的周期复制，根据傅
里叶变换的时频域对偶性，大家可以和3.8.1这一小节联系对照理解。

        5.3.4 Sampling the Fourier Transform


             y[n]     x[n  4]  x[n]  x[n  4]    0 n3


x[n  4] 

5.3.4 Sampling the Fourier Transform
y[n]     x[n  4]  x[n]  x[n  4]            0 n3


         2 3    4 6 2 3       4   6       2   3

补充：
      Periodicity in one domain corresponds
      to discreteness in another domain
      Time domain               Frequency domain
  Continuous aperiodic CTFT  Continuous aperiodic
  Discrete   aperiodic  DTFT  periodic   continuous

  Discrete   periodic  DFT  periodic     discrete
          (DFT隐含时域的周期性)

补充：   Make a signal discrete and periodic
                 x(t)            X ( j )


                                                   CTFT
                                 P ( j )
                 p(t)
       …                …
                                                   周  2 / T采
                 T采                         周
       x[nT采 ]                     X(jω)

                                                   DTFT        T采
                 q(t)            Q(jω)  周
                             …       …
                                                   采  2 / T周
                        T周       采

                                                       周  N  采 
                                                 DFT
                                                       2      2
                                                           N     T周  N  T采
                 (DFT隐含时域的周期性)                         T采      T周

    问题：DFT 时域序列长度和频域采样点数是否必须相等？
                   N 1                      2 k
                                        j
DFT: X [k ]   x[n]e
                                                  n
                                              N
                                                        k 0            N 1
                   n 0
                          N 1                              2 k
DFT: X (e    jk
                   )   x[n]e                jk n
                                                       k                      k 0            N 1         k  [0, 2 )
                          n 0
                                                             N
       不一定相等，DFT的表达式也可以写成
           L 1                2 k
                          j
    X [k ]   x[n]e
                                    n
                                N
                                             k 0      N 1         （时域序列长度L不一定等于DFT点数N）
           n 0


                                                                        15
                                                              X [k ]   x[n]e  j 2 kn /128    k  0 127
                                                                       n 0

 问题： 在DFT定义式中时域序列长度和频域采样点数相等的意义是什么？
           L 1          2 k
                    j
 X [k ]   x[n]e
                              n
                          N
                                       k 0   N 1
           n 0

             N 1             2 k
      1
y[n]   X [k ]e
                          j        n
                               N
                                        n0    L 1
      N n 0
                                                       L=N
y[n]=  x[n  mN ]                       频域离散性带来时域周期性   y[n]  x[n]   0  n  N 1
     m 

LN         y[n]  x[n]               n0    N 1
LN         y[n]  x[n]               n0    N 1
当时域序列长度与DFT频域采样点数相等时，IDFT定义
式等号左边才能为 x[n]
                        2 k
           1 N 1                                       LN
     x[n]   X [k ]e
                      j      n
                         N
                                          n0    N 1   y[n]  x[n]   0  n  N 1
           N n 0

 思考题：
           1 N 1
比较公式 x[n]   X [k ]e k 与
                     j n

           N k 0
有何不同？

                                   2 k
1. IDFT用 0    2 范围内N个频率（k 
                             k  0 N 1
                                    N   ）的复正弦信号
   就可以组合出有限长的时域信号，而不是用所有频率的复正弦信号。

2. IDFT 组合出的时域序列隐含是周期序列的一个周期，而IDTFT
   组合出的时域序列不是周期的。

补充了解——
           DFS（Discrete Fourier Series 离散傅里叶级数）

一个周期为N的周期序列表示为 x[n] ，其应满足

         x[n]=x[n +kN ], 0  n  N  1, k 为任意整数

 x[n] 的DFS 和IDFS为
                             N 1               2 k
                                           j
         X [k ]  DFS(x[n])   x[n]e
                                                     n
                                                 N

                             n 0

                                    N 1               2
                               1
         x[n]  IDFS( X [k ])   X [k ]e
                                                   j      kn
                                                       N
                               N k 0

                                             第八次课 要点
1. DFT定义式的全面理解。
2. DFT的存在问题。
3.DFT和IDFT的三种表示形式
                                2 k                                          2 k
             N 1
                                                                 1 N 1
                                                           x[n]   X [k ]e
                           j
X [k ]   x[n]e
                                     n                                      j      n
                                 N
                                           0  k  N 1                        N
                                                                                       0  n  N 1
             n 0                                                N k 0
                    N 1
                                                  2 k           1 N 1
X (e   jk
             )   x[n]e          jk n
                                             k           x[n]   X [k ]e jk n      0  n  N 1
                    n 0                           N             N k 0
                                            0  k  N 1
             N 1                                                1 N 1
X [k ]   x[n]WNkn                      0  k  N 1      x[n]   X [k ]WN kn         0  n  N 1
             n 0                                                N k 0
4. 按定义式计算时域序列的DFT
5. DFT的复数乘法运算次数和复数加法运算次数
6. DFT和IDFT的矩阵形式（矩阵元素的规律），会用矩阵形式计算DFT
7. DFT、DTFT、Z变换之间的关系
8. 5.3 小节所讲内容画一下DFT与DTFT之间关系的思维导图。

第八次课第五章(1)DFT作业：
5.9(a)


5.25

第八次课第五章(1)DFT作业：
读书笔记：

根据5.3 小节所讲内容画一下DFT与DTFT之间关系的思维导图。


        DFT             DTFT

        IDFT


           y[n]        x[n]
