# 习题答案 · 3第三章DTFT习题答案

> 本地资料 · 原始文件：`3第三章DTFT习题答案.pdf`。PDF 机械抽取，公式符号可能丢失，对照原 PDF。

3.16

3.16


                               n 1
    法二              x3 (n)     u (n  1)
                                
        j     e j     1             e j
  X 3 (e )                 j
                                        2  j
               1  e               e
           DTFT      1
  { u (n) 
     n
                        j
                            }
                1  e

     1

    2

3.21
                         (1   e j )2

                         DTFT
                          

                    (1)  ( )  ( j )  e  j      je  j
                                   j 2
                                                   
                          (1  e )                  (1  e  j ) 2

   频域微分性质：
                             j                  j               j
               dX 0 (e )  j e            2
                                             e
nx0 (n)  j
           DTFT
                                 j 2
                                        
                  d      (1  e )       (1  e  j ) 2
                                        j
                     e
 n u (n) 
       n          DTFT
                          j 2
                 (1  e )


    M  N 1                         M 1
     0 
      n 0
           e  jn
                                     b
                                      x
                                nM  N
                                         ( n )  e  jn


     M 1                                           k  n  ( M  N ) N 1
      x(n  M  N )  e
    nM  N
                                             jn
                                                                    x(k )  e
                                                                    k 0
                                                                                    j ( k  M  N )


                              N 1
      e      j ( M  N )
                               x(k )  e
                              k 0
                                               jk
                                                        e     j ( M  N )      j
                                                                               X (e )

3.62  4  0.38    3.87  4  0.13
4.245  4  0.245    4.995  4  0.995

    3.31 证明过程不做要求
    X (e j )   x( n)e  jn
                                         x ( n )是 实 数                  n  m
             j                  j n                           j n
    X (e )   x ( n)e
      *                   *
                                                    x ( n)e             x(  m )e  jm
                    x ( m )是 偶 函 数           j m
                                  x( m )e         X ( e j )    X (e j )是实数
                    x ( m )是 奇 函 数
                                   x( m )e
                                                 jm
                                                        X (e j )    X (e j )是虚数
                   
    X (e j )   x(n)e  jn
                                       n  m
    X (e   - j
                  )   x(n)e   j n
                                          x(m)e  jm
                    x ( m )是偶函数
                                x ( m )e  j m
                                                     X  ( e j
                                                                )      X ( e j
                                                                                )是偶函数
                    x ( m )是奇函数
                   
结论记住：                            x ( m )e   j m
                                                         X  ( e j
                                                                     )     X  ( e j
                                                                                     )是奇函数


  x[n]是实函数（real）偶函数（even） X (e j )是实函数（real）偶函数（even）
  x[n]是实函数（real）奇函数（odd） X (e j )是虚函数（imaginary）奇函数（odd）

3.31


3.46

（a）
       X1 (e j )  e j 4G(e j )        x1[n]  g[n  4]

（b）


        X 2 (e j )  G(e j ( 0.5 ) )   x2[n]  g[n]e j 0.5 n

（c）


                    dG (e j )                     1
                j
         X 3 (e )                          x3[n]  ng[n]
                      d                           j

  3.46

（d） DTFT g[n]   g[n]e jn  nm  g[m]e jm   g[m]e  j (  ) m  G (e  j )
                                                            
                                n                 m      m


         X 4 (e j )  3G(e j )  4G(e j )                 x4[n]  3g[n]  4g[n]

（e）                 1
         Gim (e j ) 
                   2j
                       G (e j )  G* (e j )
                                       *
                   
                                                    n  m 
         G (e )    g[n]e    g [n]e
          *  j                 j n           * j n
                                                           g *[m]e  jm  DTFT( g *[n])
                  n                n                 m
                         DTFT
         g [  n]
          *
                                  G* (e j )
        X 5 (e j )  jGim (e j )
                                                             x5[n] 
                                                                       1
                                                                          g[n]  g *[n]  godd [n]
                    
                         1
                         2
                           G(e j )  G* (e j )                     2
