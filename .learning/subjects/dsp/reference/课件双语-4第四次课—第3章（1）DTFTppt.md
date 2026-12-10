# 双语课件 · 4第四次课—第3章（1）DTFTppt

> 本地资料 · 原始文件：`4第四次课—第3章（1）DTFTppt.pdf`。由 PDF 机械抽取文本，公式中的部分符号（ω、π、上下标）可能丢失，遇到公式请对照原 PDF。

Review


                           x[n]  x[n]
                           x[n]   x[n]


 一个序列是否为共轭对称序列或共轭反对称序列是需要计算后判断的
 一个序列的共轭对称部分和共轭反对称部分是只需要计算的

                           Review
                                              ：


实正弦 A cos 0 n    或复正弦序列 A e 0
                                j  n  
                                            的周期性

x[n]  6sin(0.15 n)  cos(0.12 n  0.1 )
      6sin{0.15 ( n  N )}  cos{0.12 ( n  N )  0.1 }
 0.15 N1  2  r1     0.12 N 2  2 r2
          2 r1   40r1
    N1                40 （r1  3）
         0.15     3
          2 r2   50r2
    N2                50 （r2  3）
         0.12     3
                                          N  200

                          Review
                                                   2 f
                                                              f                   1
                                                   T  2                  T
                                                             FT                  FT
             周期/秒
  f FT   （        ）
             采样/秒


以上频率形式物理意义都是相同的，都是表示单位时间（秒或采样）变化的快慢。
                                  1                                       f
                            T                               T  2
                                 FT                 2 f               FT
                                               f
x[nT ]  x(t ) t  nT  sin(2 fnT )  sin(2    n)  sin(nT )  sin( n)
                                              FT
  是一个相对频率，是频率 f 对采样频率 FT 的归一化（normalized）频率

                                      Review
http://tukuimg.bdstatic.com/scrop/db858a5da79d3c81e4579a2a24a0d240.gif


                                                              欧拉公式：

                                                               e j  cos( )  j sin( )

                                                               e j 2 ft  cos(2 ft )  j sin(2 ft )

                                                              e j 2 fnT  cos(2 fnT )  j sin(2 fnT )
                                                              e j n  cos( n)  j sin( n)
                                                               f : 周期/秒            : 周期/采样
e j 2 ft :   对圆盘转动的观测时间是连续的，信号不会出现混淆

e j n :      对圆盘转动的观测时间是离散的，当 2  1  2k 信号就会出现混淆

             Chapter 3

Discrete-Time Signals in the Frequency-Domain

3.1 The Continuous-Time Fourier Transform(CTFT)
                                      j t
     CTFT： X a ( j )   xa ( t )e
                                             dt
                Fourier spectrum or spectra（傅里叶频谱）
    inverse CTFT：
                            1               j t
                xa ( t )      X a ( j )e d
                           2
                Fourier integral（傅里叶积分）

3.1 The Continuous-Time Fourier Transform(CTFT)
                      ~
 假设周期函数 x ( t ) 为一个实周期方波，x ( t ) 的傅里叶级数分解为：
                                                                       ~
                                                  2
                                         jk (      )t       
                       x~ ( t )   ak e          T
                                                            ak e jkT t
                               k                         k  

                                                                                 
                                                            j k       ~                j ( kT t  k )
 傅里叶级数分解的系数：ak  ak e                                              ，所以 x ( t )   ka e
                                                                                     k  

 又因为 e j ( k t  )  cos( kT t   k )  j sin( kT t   k )
                 T     k


                     
           ~
           x ( t )   { ak cos( k T t   k )  j ak sin( k T t   k )}
  所以
                     k  


  ~x ( t ) 为一个实方波，所以 x~ ( t )  
                                  ak cos( k T t   k )
                               k  

     傅里叶级数关系就可以用下面的图形直观地表现出来
                                      
                            ~
                            x ( t )   ak cos( k T t   k )
                                   k  

                             幅度谱             ak
~
x (t )

                 a1   a2 a3
                             3T
                      2T
                 T

    傅里叶级数关系就可以用下面的图形直观地表现出来
                            
                  ~
                  x ( t )   ak cos( k T t   k )
                            k  

                  相位谱                      k
~
x (t )

                                     3T
                        2T
                  T                       3
                                     2
                       1

    时域：周期            频域：离散
傅
里
             傅里叶级数
叶                                            
变                                  ~
                                   x ( t )   ak cos( k T t   k )
换                                            k  

的
一
个
时   时域：非周期           频域：连续
频                                       1 
                                          
                                                             j a ( j ) jt
域                            xa (t )          X   ( j  ) e             e d
                                       2      a
对            傅里叶变换
应                                       1 
                                          
                                                             j ( t  a ( j ))
                                              X   ( j  ) e                     d
                                       2
                                                 a
关                                          

系

                                非周期信号的连续幅度谱

                                                                             X a ( j) cos(t   a ())
x~ ( t )                 ak cos( kT t   k )


            
             ak cos( k T t   k )
                                                  1 
           k                                  2 
                                                        X a ( j) cos(t   a ())d 

                    a k  a k e j k                   X a ( j)  X a ( j) e ja (  )

3.1 The Continuous-Time Fourier Transform(CTFT)
                                                           （傅里叶变换）


     “傅里叶变换是一种信号分解的思想”。
                   1               j t
       xa ( t )      a
                        X  ( j  )e      d
                  2
      X a ( j)= Re( X a ( j))  j Im( X a ( j))
                                 j a (  )                    Im( X a ( j))
                 = X a ( j) e                 a ()= arctan（                ）
                                                               Re( X a ( j))
                  1                                       1 
                                                             
                                     j a ( j ) jt                           j ( t  a ( j ))
       xa (t )        X   ( j  ) e            e    d         X   ( j  ) e                     d
                 2                                      2 
                         a                                         a


                                                                           分解的基信号是 e jt

3.1 The Continuous-Time Fourier Transform(CTFT)
   1. X a ( j )   xa ( t )e  jt dt 的作用是什么？

     傅里叶变换信号分解的基信号是 e jt ，X a ( j) 计算出是分解的基
     信号的权值（复数）。

   2. 傅里叶变换 X a ( j) 记录信号哪些信息？
     X a ( j)= X a ( j) e ja (  )
                1                                       1 
                                                           
                                   j a ( j ) jt                           j ( t  a ( j ))
     xa (t )        X   ( j  ) e            e    d         X   ( j  ) e                     d
               2                                      2 
                       a                                         a


     记录了分解的不同频率正弦信号的幅度 X a ( j) 和相位  a ()

3.1 The Continuous-Time Fourier Transform(CTFT)
问题讨论：
 3. 怎样理解幅度谱 X a ( j) 和相位谱  a () ？

   X a ( j)是  的复函数，要用三维坐标才能画出函数值 X a ( j)和自
                                        j a (  )
   变量  的关系图， a
             X  ( j  ) = X a ( j  ) e            ，X a ( j) 和  a () 是  的

   实函数，可以用二维坐标平面分别画出 X a ( j) 和  a () 与  的关

   系波形 。

3.1 The Continuous-Time Fourier Transform(CTFT)
                   信号处理的宗旨是将信号中含有的信息变得显然。
                   信号变换域表示使得我们可以从其他角度审视信
                   号。
                   从数学上, 信号即某个物理量x的函数f(x), 可将f(x)
                   投影到其所在空间中的一组基函数上, 由投影系
                   数或加权系数来构成函数f(x)在变换域上的表示。
                   在一定条件下这一过程是可逆的, 即由投影可以
                   恢复f(x)。投影基函数选取的不同, 实质上是从不
                   同角度对信号加以分析, 因此可以选取简单的基
                   函数, 利用其所具备的性质来揭示函数f(x)的性质。
                   上述投影过程被称为信号变换或信号表示。
                   从物理上, “其他角度”可理解为引入了新的物理
                   量。Fourier 变换引入了“频率” 这一物理量, 因
                   而从频域角度分析信号, 使得我们可以更好地理
                   解信号。

3.1 The Continuous-Time Fourier Transform(CTFT)

                      (弧度/秒)


                 （幅度谱）
                               （相位谱）

（绝对可积）

3.2 Discrete-Time Fourier Transform
          §3.2.1 DTFT Definition
• Definition - The discrete-time Fourier transform （离散时间傅里叶变换）
  (DTFT) X (e j ) of a sequence x[n]is given by
                                 
                     j                    j n
              X (e        )     x[ n ]e
                               n  


                                                   X (e j )是  的连续函数


                                                   X (e j )是  的周期函数

3.2.1 DTFT Definition


   （傅里叶级数）


             （系数）


                        分解的基信号


         积分区间是         X (e j )和e jn的周期性

           3.2.1 DTFT Definition
4. 在DTFT中信号分解的基本信号是什么？
          1                    1 
            
                                                j ( n  arg( X ( e  )))
                                  
                     j j n
  x[n]          X (e )e d               j
                                                                          d
                                                                    j
                                       X (e ) e
         2                  2  - 


            e jn


                                                            连续的，周期的

        3.2.1 DTFT Definition
6. 连续时间傅里叶变换（CTFT）和离散时间傅里叶变换（DTFT）之间
   的异同点（从公式本身和上一小节图形化的方式两个角度比较）。


                                                j t
                     X a ( j )   xa ( t )e
                                                       dt

                                 1               j t
                     xa ( t )      X a ( j )e d
                                2

3.2 Discrete-Time Fourier Transform
          3.2.1 Definition

用定义式计算序列的DTFT

   3.2.1 DTFT Definition
用定义式计算序列的DTFT


                  1  (1  ( e j ) )
                
                       1   e j

多选题   1分


  x[n]  3,1, 5, 11,0, 5,3,3,8                      j
                                      5  n  3， X (e )  ?


      A    21

      B
           -21

      C    12

      D    34

                                                    提交

                   3.2.1 DTFT Definition

x[n]  3,1, 5, 11,0, 5,3,3,8             5  n  3， X (e j )  ?

答案：
          
X (e j )=  x[n]e  jn 
         n 
                        e  j 1 3
X (e j )   x[n]e  j n         x[ n ]( 1) n

           n                    n 5

 x[5]  (1) 5  x[4]  (1) 4        x[3]  (1)3  21

多选题   1分


                                                    
  x[n]  3,1, 5, 11,0, 5,3,3,8   5  n  3，      X (e j ) d  ?
                                                    


      A    -10

      B    6

      C    10
      D    0

                                                           提交

                  3.2.1 DTFT Definition
                                                   
x[n]  3,1, 5, 11,0, 5,3,3,8   5  n  3，     X (e ) d   ?
                                                         j
                                                  

答案：
        1 
          
                 j j n
x[n]        X (e )e d  
       2 
        1                 1 
                            
                 j j 0            j
x[0]        X (e )e d        X (e )d  
       2               2 
 
  X (e )d  2  x[0]  2  (5)  10
        j


3.2.2 Basic Properties

3.2.2 Basic Properties

3.2.2 Basic Properties
   j          j     j ( ( )  2 k )
X (e )  X (e ) e
              j     j ( )
         X (e ) e


                               （主值）

    3.2.2 Basic Properties
Principal Value


    X (e j )  X (e j ) e j ( ( ) 2 k ) = X (e j ) e j ( )

3.2.4 Convergence Condition

3.2.4 Convergence Condition


                      1  [1  ( e  j ) ]
                    =
                           1   e  j

        Table 3.3: Commonly used DTFT pairs

问题1：
                                连续的
这两个1含义
是否一样？

       离散的

     Table 3.3: Commonly used DTFT pairs


                                                        ( )
                                                  1


                                                                 

问题2：                                        ( )  lim   ( )
                                                       0
表中的序列是否都满足DTFT存在条件？
                                             +
如果不满足，为什么还能写出它的DTFT表达式？                      ( )d  1
                                            -

3.2.4 Convergence Condition
 Table 3.3: Commonly used DTFT pairs

        3.2.3 Symmetry Relations
Table 3.1: Symmetry Relations of DTFT of a real sequence


                                                     重点，需记住

       3.2.3 Symmetry Relations
Table 3.2: Symmetry Relations of DTFT of a complex sequence

         3.2.3 Symmetry Relations
作业3.30


幅度谱是周期的：

多选题   1分


  The DTFT X (e j ) of a complex signal x[n] satisfies

               j           j
      A    X (e )  X (e          )
              j            j
      B
           X (e )  X (e
                     *
                                   )
               j          j (   2 )
      C
           X (e )  X (e                  )
               j            j
      D
           X (e )  X (e           )
                                                    提交

3.2.3 Symmetry Relations

             问题：
             图中是一个实信号的幅度谱和相位谱图。

             1.从图中可以看到幅度谱和相位谱的我们
             已讲过的哪些特征？
                 周期性
                 幅度谱偶对称性，相位谱奇对称性
                 相位谱取主值

             2.频谱图可不可以画的更简单？
                 因为幅度谱和相位谱的周期
                 性和对称性，频谱可以只画
                 半个周期。

                  3.2.3 Symmetry Relations
X (e )   x[n]e
     j                j n


                                x[ n ]是实数                    n  m
X (e )   x [n]e
 *    j          *      j n
                                            x[n]e   j n
                                                                x[m]e    j m


            x[ n ]是偶函数
                       x[m]e  X (e ) X (e )是实数
                                  j m         j         j

            x[ n ]是奇函数
            
                         x[ m ]e  j m
                                             X ( e j
                                                        ) X ( e j
                                                                   )是虚数
                                                                      j
结论： x[n]是实数，如果x[n]是偶函数，则X (e )是实数，
           如果x[n]是奇函数，则X (e j )是虚数。

多选题   1分


             sin c n
      x[n]               has a imaginary-valued DTFT
               n

      A    Yes

      B    No


              sin(-c n)    - sin(c n) sin(c n)
      x[n]                                    x[n]
                  n           n        n
      x[n]是实函数，偶函数，所以它的DTFT为实函数。
                                                           提交

                               周期性
 思维导图：                                    收敛条件
                      复数
     实部虚部                      DTFT
                         极坐标                  的连续函数
x[n]实数，谱   x[n]实数，谱
实部偶对称      虚部奇对称
                      幅度谱      相位谱


                x[n]实数      不唯一      x[n]实数
                幅度谱偶                 相位谱奇
                对称                   对称
                            主值区间

3.3 Discrete-Time Fourier Transform Theorems
     Table 3.4: Discrete-Time Fourier Transform Theorems

 3.3 Discrete-Time Fourier Transform Theorems
           Table 3.4: Discrete-Time Fourier Transform Theorems


if   g[n]  h[n]
                     
                                      1                        1 
          g[ n] g [ n]   g[ n]        
                                                   j   j
                                              G (e )G (e )d     
                                                                           j 2
                                                                       G (e ) d 
               *              2                       *

     n                  n      2                      2   

                          
                                    1 
                        g[ n] =      
                                                 j 2
                                           G (e ) d 
                                 2

                        n       2                     信号时域能量等
                                                          于信号频域能量

3.3 Discrete-Time Fourier Transform Theorems

3.3 Discrete-Time Fourier Transform Theorems

3.3 Discrete-Time Fourier Transform Theorems
                            DTFT
                     g[n]  G (e j )   x[n]  ?


   X 1 (e j )  e  j 4 G (e j )        x1[n]  g[n  4]


   X 2 (e j )  G (e j ( 0.5 ) )        x2 [n]  g[n]e  j 0.5 n


                        j
            j   dG ( e    )                        1
      X 3 (e )                              x3[n]  ng[n]
                   d                               j

3.3 Discrete-Time Fourier Transform Theorems
                                   DTFT
                                                    j
                              g [ n ]  G (e )           x[n]  ?

  X 4 (e j )  3G (e j )  4G (e  j )                  x4 [n]  3 g[n]  4 g[ n]

                                                           n  m 
                   DTFT  g[n]   g[n]e  jn                 g [ m ]e j m

                                            n                 m 
                       
                     g[m]e  j (  ) m  G (e  j )
                      m 

第四次课作业：

3.16 (b,c) 3.21(a, d) 3.23(a) 3.29 3.30 3.31
3.46 3.48(a,b,c,d)
