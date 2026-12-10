# 双语课件 · 1第一次课—第1章绪论ppt

> 本地资料 · 原始文件：`1第一次课—第1章绪论ppt.pdf`。由 PDF 机械抽取文本，公式中的部分符号（ω、π、上下标）可能丢失，遇到公式请对照原 PDF。

数字信号处理
Digital Signal Processing

                评分标准
总评成绩
    = 期末考试成绩（60%）+平时成绩（ 40%）


平时成绩含：考勤、作业、读书报告、课堂测验等


QQ群：755845347

             Digital Signal Processing
教材：Sanjit K. Mitra. 数字信号处理－－基于计算机的方法（第四版）
       （英文改编版）
参考书：
[1] A.V.奥本海姆, R.W.谢弗.（离散时间信号处理（第三版））.
   北京:电子工业出版社,2011 (或;西安交通大学出版社的第二版中译本)
[2] S. J. Orfanidis. Introduction to Signal Processing.
   北京：清华大学出版社/ Prentice Hall 出版公司，2003
   电子版：http://www.ece.rutgers.edu/~orfanidi/intro2sp/
[3] R. G. Lyons. Understanding Digital Signal Processing,
   北京：科学出版社，2003
[4] 程佩青．数字信号处理教程（第三版）. 北京：清华大学出版社，2007
[5] 江志红. 深入浅出数字信号处理.北京航空航天大学出版社,2012
[6] 其它数字信号处理教材

        Chapter 1

Signals and Signal Processing

              Chapter 1
    Signals and Signal Processing
• 1.1 Characterization and Classification of
      Signals
• 1.2 Typical Signal Processing Operations
• 1.4 Typical Signal Processing Applications
• 1.5 Why Digital Signal Processing?

1.1 Characterization and Classification of Signals
                视频1-数字信号处理导论

1.1 Characterization and Classification of Signals

       Digital        Signal     Processing


        1.5            1.1        1.2 1.4
         1. 什么是信号？数学上它可以抽象为什么形式的
            表达？
         2. 信号的种类有哪些？这些分类有什么共同的原
            则？
         3. 重点理解模拟信号，数字信号，采样信号和量
            化矩形窗信号之间的差异。

1.1 Characterization and Classification of Signals

                           函数


                   f ()

独立变量


f ()
f ()

f () the value of the function
                                    连续
 1.
           离散


 2.
            实数值               复数值

f () the value of the function
 3.
                                  f1 ()
              标量

                                                  f1 () 
                                                  f () 
              向量/矢量                        多通道    2 
                                                          
                                                          
                                                  f n () 

f () the value of the function
 4.

                                  确定性信号

                                      我们这门课研究
                                      的信号


                        随机信号

f () independent variables
 1.      一维


                                      f ( x1 )
         多维


                    f ( x1，x2， xn )

图像信号   图片


                            u ( x, y )


                                    r ( x, y ) 
                      u ( x, y )   g ( x, y ) 
                                                
                                    b( x, y ) 
            Vector and Multidimensional signal


视频信号

f () independent variables


                   f (t )

f (t )
         1.


         2.

       1.
            振幅

       2.


f (t ) 3.
                 本课程主要研
                 究的信号     必须记住！！
       4.

                    （量化矩形窗信号）

An analog signal

         1.
f (t )

              An analog signal


         2.

                                 本课程究的信号

        Digital            Signal             Processing


                              1.1
                     本课程主要研究的信号：
         1.5         Sampled-data signal       1.2 1.4
                     & Deterministic signal

注意：本课程研究的是discrete-time signal，其中包括Sampled-data signal和Digital
   signal ,但大部分章节研究的是sampled-data signal，即没考虑信号振幅的离散
   化，实际数字系统的信号是digital signal ，在数字信号处理理论里是把digital
   signal 分解为sampled-data signal 加上量化噪声的形式。所以我们这门课有的
   教材名字叫做离散时间信号处理。

Which of the following statements is true for time signals （   ）
A. Continuous-time signals must be analog signals.

B. Discrete-time signals must be digital signals.

C. Analog signals must be continuous-time signals.
D. Digital signals are discrete in both time and amplitude.


 答案：C、D

1.2 Typical Signal Processing Operations
&1.4 Typical Signal Processing Applications
    视频2-数字信号处理与应用1（怎样处理）
    视频3-数字信号处理与应用2（举例）

  1.2 Typical Signal Processing Operations
  &1.4 Typical Signal Processing Applications

Digital    Signal                Processing


 1.5          1.1                    1.2 1.4

                    1. 用自己的话说说什么是数字信号处理。

                    2. 了解教材第29页图1.28，搜索了解一下哪些器件
                       可以作为图中的Digital processor。这样的Digital
                       processor是怎样处理信号的？

    1.2 Typical Signal Processing Operations

了解英文教材里的图1.28，搜索了解一下哪些器件可以作为图中的Digital processor。


                                    哪些硬件可以
                                    作数字信号处
                                    理器？

1.5 Why Digital Signal Processing?
  视频4-数字信号处理与应用3（优点）

    1.5 Why Digital Signal Processing?


  Digital          Signal       Processing


    1.5              1.1          1.2 1.4
说说数字信号处理的优缺点？

       1.5 Why Digital Signal Processing?


                  （复制）
                                       （灵活性）

                 （复用）

   Full integration （全集成）
   Processing very low frequency signals

1.5 Why Digital Signal Processing?


                                Tsample  Tproces s ing
                                       1                1
                                              
                                     Tsample       Tproces s ing
                                                             1
                                 2 fm  fs 
                                                       Tproces s ing

1.5 Why Digital Signal Processing?

                 Content of the Course                       分析工具
                                                             DTFT
•   1 Signals and Signal Processing           导论
•   2 Discrete-Time Signals in the Time Domain          时域

•   3 Discrete-Time Signals in the Frequency Domain     频域    信号
•   4 Discrete-Time Systems                         时域，频域
                                                              系统
•   5 Finite-Length Discrete Transforms       可在数字系统实现的傅
                                              里叶变换             分析工具
•   6 z-Transform                  信号和系统的变换域分析工具               DFT，Z
•   7 LTI Discrete-Time Systems in the Transform Domain   变换域分析
•   8 Digital Filter Structures     系统实现结构                综合运用

•   9 IIR Digital Filter Design
                                    系统设计
•   10 FIR Digital Filter Design
•   11 DSP Algorithm Implementation         分析工具DFT的快速算法

       设计： Chapter 9   Chapter 10      实现： Chapter 8


输入信号                                                   输出信号
                       数字信号处理系统
Chapter 2                                              Chapter 2
Chapter 3                                              Chapter 3
                               Chapter 4


                        Chapter 3：DTFT
                        Chapter 5：DFT 工
                        Chapter 6：Z     具      结合慕课第一单元第3小
                        Chapter 11: FFT        节（1.3）看这个关系图

Content of the Course
视频5-从一个例子了解课程概貌

          第一次课 绪论要点
1. 什么是信号？数学上它可以抽象为什么形式的表达？
2. 看教材1.1小节，结合视频，说说信号的种类有哪些？
3. 参看教材图1.1，重点理解模拟信号，数字信号，采样信号和量化
   矩形窗信号之间的差异。
4. 理解什么是数字信号处理。
5. 理解教材第一章图1.28，搜索了解一下哪些器件可以作为图中的
   Digital processor。
6. 说说数字信号处理的优缺点？
7. 了解1到2种数字信号处理的应用。

第一次课作业：

读书报告

（1）了解教材第一章图1.28，搜索了解一下哪些器件可以作为图中的Digital
   processor。 这些器件作为数字信号处理器有什么不同特点或适用情形。


（2）稍详细介绍一个数字信号处理的应用。
