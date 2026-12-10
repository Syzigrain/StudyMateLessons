# 习题答案 · 14第十七&十八次课第九章IIR滤波器习题答案

> 本地资料 · 原始文件：`14第十七&十八次课第九章IIR滤波器习题答案.pdf`。PDF 机械抽取，公式符号可能丢失，对照原 PDF。

p
                                                          (        )
        20 log10 (1   p )   p   p  1  10              20

                                                 s
                                            (        )
        20 log10 ( s )   s   s  10 20
9.11                        T
                 1       1 s
          2 1 z            2
       s        1
                     z 
          T 1 z            T
                          1 s
                            2
                                    04
       H a ( s )  Ga ( z )   z
                                 1
                                     2
                                        s
                                    0.4
                                 1     s
                                     2

Supplementary Problem:
Using the bilinear transformation and a lowpass analog Butterworth
prototype filter, design a lowpass digital filter operating at a rate of 40
kHz and having the following specifications: passband edge frequency
being 10 kHz with the attenuation 3 dB, stopband edge frequency
being 15 kHz with the attenuation 35 dB.

  f p  10k Hz, f s  15k Hz, FT  40k Hz
  p  3dB,  s  35dB
        2  f p       2 10        2  f s 2 15 3
 p                         , s                
          FT             40   2         FT       40    4
            p                         s     3
  p  tg ( )  tg ( )  1,  s  tg ( )  tg ( )  2.4142
           2            4             2         8
              p 2N
 101og[1  ( ) ]   p
             c
 
 101og[1  (  s ) 2 N ]  
            c
                              s

              10 s /10  1       s
N exact  ln(    p / 10    ) ln(    )  4.5744
              10         1       p
N  5

              p
c                          1
                                     1.0005  1
           p / 10
       (10            1)   2N


                     s
或 c                               1
                                         1.0784  1
         (10 s /10  1)           2N


                               1
H a (s) 
          (1  s )(1  0.618s  s 2 )(1  1.618s  s 2 )

H ( z )  H a (s)        1 z 1
                      s
                         1 z 1

Supplementary Problem:
Using the bilinear transformation and a first-order lowpass
analog Butterworth filter H  s   c ，design a lowpass
                                             s  c
                                   a


digital filter with 3-dB cutoff frequency 2.5kHz and
operating at a sampling rate of 10kHz.
Solution：
             2f c 2  2.5
        c                 0.5
              FT     10
       3-dB frequency of the analog filter:
                 c
        c  tan( )  tan( 0.25 )  1
                 2
                                         1        1  z 1
      H ( z )  H a ( s ) |1 z 1       1    
                                     1 z            2
                           1 z 1
                                          1
                                             1
                                     1 z
