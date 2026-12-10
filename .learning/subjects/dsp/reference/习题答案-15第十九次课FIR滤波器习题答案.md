# 习题答案 · 15第十九次课FIR滤波器习题答案

> 本地资料 · 原始文件：`15第十九次课FIR滤波器习题答案.pdf`。PDF 机械抽取，公式符号可能丢失，对照原 PDF。

<法一>

<法二>


  HLP (e j )  HHP (e j )  1       hLP [n]  hHP [n]   [ n]


                                               c
                                               1       n0
                                     sin c n  
 hHP [n]   [n]  hLP [n]   [n]          
                                       n      sin c n n  0
                                                n


   10.17


                                             M  19.5或20                                             40或41

        sin[0.5 (n  19.5)]                                         sin[0.5 (n  20)]
                             w  （  n  19.5） 0  n  39                                wHann
                                                                                              （n  20） 0  n  40
h[n]        (n  19.5)       Hann
                                                          或 h[ n ]        ( n  20)
       0                                                            0
                                otherwise                                                    otherwise

                                                      sin0.5 t
                                            h(t ) 
                                                         t


         sin 0.5 (n  19.5)                             sin 0.5 (n  20)
h[n]                          0  n  39     h[n]                          0  n  40
             (n  19.5)                                     (n  20)
