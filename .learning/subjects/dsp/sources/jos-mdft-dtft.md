# Discrete Time Fourier Transform (DTFT) — Mathematics of the DFT, Ch. Continuous/Discrete Transforms (J. O. Smith III)

> 来源：https://ccrma.stanford.edu/~jos/mdft/Discrete_Time_Fourier_Transform.html
> 抓取日期：2026-12-04；抓取方式：curl + pandoc 转 Markdown，正文未改写。

**[Next](Fourier_Transform_FT_Inverse.html)  \|  [Prev](Fourier_Transforms_Continuous_Discrete_Time_Frequency.html)  \|  [Up](Fourier_Transforms_Continuous_Discrete_Time_Frequency.html)  \|  [Top](https://ccrma.stanford.edu/%7Ejos/mdft/mdft.html)  \|  [Index](Index_this_Document.html)  \|  [JOS Index](https://ccrma.stanford.edu/%7Ejos/GlobalJOSIndex.html)  \|  [JOS Pubs](https://ccrma.stanford.edu/%7Ejos/pubs.html)  \|  [JOS Home](https://ccrma.stanford.edu/%7Ejos)  \|  [Search](https://ccrma.stanford.edu/%7Ejos/index.html#searchform)**

------------------------------------------------------------------------

 \
Discrete Time [Fourier Transform](https://ccrma.stanford.edu/~jos/mdft/Fourier_Transform_FT_Inverse.html) (DTFT)
----------------------------------------------------------------------------------------------------------------

The *Discrete Time Fourier Transform* (DTFT) can be viewed as the limiting form of the [DFT](https://ccrma.stanford.edu/~jos/mdft/) when its length \\N\\ is allowed to approach infinity:

\\X(\tilde{\omega}) \isdef \sum\_{n=-\infty}^\infty x(n) e^{-j\tilde{\omega}n}\\

where \\\tilde{\omega}\isdef\omega T\in\[-\pi,\pi)\\ denotes the *continuous* normalized radian frequency variable,[^(B.1)](footnode.html#foot21947) and \\x(n)\\ is the [signal](http://ccrma.stanford.edu/~jos/filters/Definition_Signal.html) amplitude at sample number \\n\\.

The inverse DTFT is

\\x(n) = \frac{1}{2\pi}\int\_{-\pi}^\pi X(\tilde{\omega}) e^{j\tilde{\omega}n} d\tilde{\omega}\\

which can be derived in a manner analogous to the derivation of the inverse DFT (see Chapter [6](DFT_Derived.html#chap:dftderived)).

Instead of operating on sampled signals of length \\N\\ (like the DFT), the DTFT operates on sampled signals \\x(n)\\ defined over all integers \\n\in\ints\\. As a result, the DTFT frequencies form a *continuum*. That is, the DTFT is a function of *continuous* frequency \\\tilde{\omega}\in\[-\pi,\pi)\\, while the DFT is a function of discrete frequency \\\omega_k\\, \\k\in\[0,N-1\]\\. The DFT frequencies \\\omega_k = 2\pi k/N\\, \\k=0,1,2,\ldots,N-1\\, are given by the angles of \\N\\ points uniformly distributed along the unit circle in the [complex plane](https://ccrma.stanford.edu/~jos/mdft/Complex_Plane.html) (see Fig.[6.1](Nth_Roots_Unity.html#fig:dftfreqs)). Thus, as \\N\to\infty\\, a continuous frequency axis must result in the limit along the unit circle in the \\z\\ plane. The axis is still finite in length, however, because the time domain remains sampled.

------------------------------------------------------------------------

**[Next](Fourier_Transform_FT_Inverse.html)  \|  [Prev](Fourier_Transforms_Continuous_Discrete_Time_Frequency.html)  \|  [Up](Fourier_Transforms_Continuous_Discrete_Time_Frequency.html)  \|  [Top](https://ccrma.stanford.edu/%7Ejos/mdft/mdft.html)  \|  [Index](Index_this_Document.html)  \|  [JOS Index](https://ccrma.stanford.edu/%7Ejos/GlobalJOSIndex.html)  \|  [JOS Pubs](https://ccrma.stanford.edu/%7Ejos/pubs.html)  \|  [JOS Home](https://ccrma.stanford.edu/%7Ejos)  \|  [Search](https://ccrma.stanford.edu/%7Ejos/index.html#searchform)**

------------------------------------------------------------------------

[\[How to cite this work\]](mdft-citation.html)  [\[Order a printed hardcopy\]](mdft-hardcopy.html)  [\[Comment on this page via email\]](mailto:jos@ccrma.stanford.edu?subject=Mathematics%20of%20the%20Discrete%20Fourier%20Transform%20(DFT),%20with%20Audio%20Applications%20---%20Second%20Edition&body=%5BPlease%20paste%20the%20page%20URL%20here%20and%20then%20comment.%5D)\

------------------------------------------------------------------------

##### \`\`[Mathematics of the Discrete Fourier Transform (DFT), with Audio Applications --- Second Edition](https://ccrma.stanford.edu/%7Ejos/mdft/)'', by [Julius O. Smith III](https://ccrma.stanford.edu/%7Ejos/), [W3K Publishing](http://www.w3k.org/books/), 2007, [ISBN](https://mathworld.wolfram.com/ISBN.html) 978-0-9745607-4-8\
Copyright © *2026-08-21* by [Julius O. Smith III](https://ccrma.stanford.edu/%7Ejos/)\
[Center for Computer Research in Music and Acoustics (CCRMA),](https://ccrma.stanford.edu/)   [Stanford University](http://www.stanford.edu/)\
[![CCRMA](https://ccrma.stanford.edu/%7Ejos/icons/CCRMALogoSmall.gif)](https://ccrma.stanford.edu/)
