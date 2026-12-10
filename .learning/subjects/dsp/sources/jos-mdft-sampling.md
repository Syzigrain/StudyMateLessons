# Sampling Theorem — Mathematics of the DFT (J. O. Smith III)

> 来源：https://ccrma.stanford.edu/~jos/mdft/Sampling_Theorem.html
> 抓取日期：2026-12-04；抓取方式：curl + pandoc 转 Markdown，正文未改写。

**[Next](Appendix_Frequencies_Representable_by.html)  \|  [Prev](Continuous_Time_Aliasing_Theorem.html)  \|  [Up](Sampling_Theory.html)  \|  [Top](https://ccrma.stanford.edu/%7Ejos/mdft/mdft.html)  \|  [Index](Index_this_Document.html)  \|  [JOS Index](https://ccrma.stanford.edu/%7Ejos/GlobalJOSIndex.html)  \|  [JOS Pubs](https://ccrma.stanford.edu/%7Ejos/pubs.html)  \|  [JOS Home](https://ccrma.stanford.edu/%7Ejos)  \|  [Search](https://ccrma.stanford.edu/%7Ejos/index.html#searchform)**

------------------------------------------------------------------------

\
[Sampling](http://ccrma.stanford.edu/~jos/mdft/Sampling_Theory.html) Theorem
----------------------------------------------------------------------------

Let \\x(t)\\ denote any continuous-time [signal](http://ccrma.stanford.edu/~jos/filters/Definition_Signal.html) having a *continuous* [Fourier transform](https://ccrma.stanford.edu/~jos/mdft/Fourier_Transform_FT_Inverse.html)

\\X(j\omega)\isdef\int\_{-\infty}^\infty x(t) e^{-j\omega t} dt.\\

Let

\\x_d(n) \isdef x(n\Ts), \quad n=\ldots,-2,-1,0,1,2,\ldots,\\

denote the samples of \\x(t)\\ at uniform intervals of \\\Ts\\ seconds. Then \\x(t)\\ can be exactly reconstructed from its samples \\x_d(n)\\ if \\X(j\omega)=0\\ for all \\\abstext{\omega}\geq\pi/\Ts\\.[^(D.3)](footnode.html#foot23118)

\
\
*Proof:* From the continuous-time [aliasing theorem](https://ccrma.stanford.edu/~jos/mdft/Alias_Operator.html) (§[D.2](Aliasing_Sampled_Signals.html#sec:aliasing)), we have that the discrete-time [spectrum](https://ccrma.stanford.edu/~jos/mdft/Example_Applications_DFT.html) \\X_d(e^{j\theta})\\ can be written in terms of the continuous-time [spectrum](http://ccrma.stanford.edu/~jos/mdft/Example_Applications_DFT.html) \\X(j\omega)\\ as

\\X_d(e^{j\omega_d \Ts}) = \frac{1}{\Ts} \sum\_{m=-\infty}^\infty X\[j(\omega_d +m\Omega_s )\]\\

where \\\omega_d \in(-\pi/\Ts,\pi/\Ts)\\ is the \`\`digital frequency'' variable. If \\X(j\omega)=0\\ for all \\\abstext{\omega}\geq\Omega_s /2\\, then the above infinite sum reduces to one term, the \\m=0\\ term, and we have

\\X_d(e^{j\omega_d \Ts}) = \frac{1}{\Ts} X(j\omega_d ), \quad \omega_d \in\left(-\frac{\pi}{\Ts},\frac{\pi}{\Ts}\right)\\

At this point, we can see that the [spectrum](http://ccrma.stanford.edu/~jos/mdft/Example_Applications_DFT.html) of the sampled signal \\x(n\Ts)\\ coincides with the nonzero spectrum of the continuous-time signal \\x(t)\\. In other words, the [DTFT](https://ccrma.stanford.edu/~jos/mdft/Discrete_Time_Fourier_Transform.html) of \\x(n\Ts)\\ is equal to the FT of \\x(t)\\ between plus and minus half the [sampling rate](https://ccrma.stanford.edu/~jos/mdft/Sampling_Theory.html), and the FT is zero outside that range. This makes it clear that spectral information is preserved, so it should now be possible to go from the samples back to the continuous waveform without error, which we now pursue.

To reconstruct \\x(t)\\ from its samples \\x(n\Ts)\\, we may simply take the inverse Fourier transform of the zero-extended DTFT, because

\begin{eqnarray\*}x(t) &=& \IFT_t(X) \isdef \frac{1}{2\pi}\int\_{-\infty}^{\infty} X(j\omega) e^{j\omega t} d\omega = \frac{1}{2\pi}\int\_{-\Omega_s /2}^{\Omega_s /2} X(j\omega) e^{j\omega t} d\omega\\ &=& \frac{\Ts}{2\pi} \int\_{-\Omega_s /2}^{\Omega_s /2} X_d(e^{j\theta}) e^{j\omega t} d\omega \isdef \IDTFT_t(X_d).\end{eqnarray\*}

By expanding \\X_d(e^{j\theta})\\ as the DTFT of the samples \\x(n)\\, the formula for reconstructing \\x(t)\\ as a superposition of weighted [sinc functions](https://ccrma.stanford.edu/~jos/mdft/Sinc_Function.html) is obtained (depicted in Fig.[D.1](Reconstruction_Samples_Pictorial_Version.html#fig:SincSum)):

\begin{eqnarray\*}x(t) &=& \IDTFT_t(X_d) \\ &\isdef& \frac{1}{2\pi}\int\_{-\pi}^{\pi} X_d(e^{j\theta}) e^{j\theta t/\Ts} d\theta \\ &=& \frac{\Ts}{2\pi} \int\_{-\pi/\Ts}^{\pi/\Ts} X_d(e^{j\omega_d \Ts}) e^{j\omega_d t} d\omega_d \\ &\isdef& \frac{\Ts}{2\pi} \int\_{-\pi/\Ts}^{\pi/\Ts} \left\[ \sum\_{n=-\infty}^{\infty}x(n\Ts) e^{-j\omega_d n\Ts} \right\] e^{j\omega_d t} d\omega_d \\ &=& \sum\_{n=-\infty}^{\infty}x(n\Ts) \underbrace{\frac{\Ts}{2\pi} \int\_{-\pi/\Ts}^{\pi/\Ts} e^{j\omega_d (t-n\Ts)}d\omega_d }\_{\isdef h(t-n\Ts)} \\ &\isdef& \sum\_{n=-\infty}^{\infty}x(n\Ts) h(t-n\Ts) \\ &\isdef& (x\conv h)(t)\end{eqnarray\*}

where we defined

\begin{eqnarray\*}h(t-n\Ts) &\isdef& \frac{\Ts}{2\pi} \int\_{-\pi/\Ts}^{\pi/\Ts} e^{j\omega_d (t-n\Ts)}d\omega_d \\ &=& \frac{\Ts}{2\pi} \frac{2}{2j(t-n\Ts)}\left\[e^{j\pi\frac{t-n\Ts}{\Ts}} - e^{-j\pi\frac{t-n\Ts}{\Ts}}\right\]\\ &=& \frac{\sin\left\[\pi\left(\frac{t}{\Ts}-n\right)\right\]}{\pi\left(\frac{t}{\Ts}-n\right)}\\ &\isdef& \sinc\left(\frac{t-n\Ts}{\Ts}\right) = \sinc\left(\frac{t}{\Ts}-n\right),\end{eqnarray\*}

or

\\h(t) = \sinc\left(\frac{t}{\Ts}\right), \quad\mbox{where } \sinc(t)\isdef \frac{\sin(\pi t)}{\pi t}.\\

The \`\`[sinc](https://ccrma.stanford.edu/~jos/mdft/Sinc_Function.html) function'' is defined with \\\pi\\ in its argument so that it has zero crossings on the nonzero integers, and its peak magnitude is 1. Figure [D.2](Sinc_Function.html#fig:Sinc) illustrates the appearance of the sinc function.

We have shown that when \\x(t)\\ is bandlimited to less than half the sampling rate, the IFT of the zero-extended DTFT of its samples \\x(n\Ts)\\ gives back the original continuous-time signal \\x(t)\\. This completes the proof of the sampling theorem.\

Conversely, if \\x(t)\\ can be reconstructed from its samples \\x_d(n)\isdef x(n\Ts)\\, it must be true that \\x(t)\\ is bandlimited to \\\[-\Fs/2,\Fs/2\]\\, since a sampled signal only supports frequencies up to \\\Fs/2\\ (see §[D.4](Appendix_Frequencies_Representable_by.html#sec:freqrep) below). While a real digital signal \\x(n)\\ may have energy at half the sampling rate (frequency \\\Fs/2\\), the phase is constrained to be either 0 or \\\pi\\ there, which is why this frequency had to be excluded from the sampling theorem.

A one-line summary of the essence of the sampling-theorem proof is

\\\fbox{\$\displaystyle x(t) = \IFT_t\left\\\zeropad\_\infty\left\\\DTFT\\x_d\\\right\\\right\\\$}\\

where \\x_d \isdef \sample_T(x)\\.

The sampling theorem is easier to show when applied to [sampling-rate conversion](https://ccrma.stanford.edu/~jos/resample/) in discrete-time, *i.e.*, when simple [downsampling](https://ccrma.stanford.edu/~jos/mdft/Downsampling_Operator.html) of a discrete time signal is being used to reduce the sampling rate by an integer factor. In analogy with the continuous-time [aliasing](https://ccrma.stanford.edu/~jos/mdft/Alias_Operator.html) theorem of §[D.2](Aliasing_Sampled_Signals.html#sec:aliasing), the [downsampling theorem](https://ccrma.stanford.edu/~jos/mdft/Downsampling_Theorem_Aliasing_Theorem.html) (§[7.4.11](Downsampling_Theorem_Aliasing_Theorem.html#sec:downsampling)) states that downsampling a digital signal by an integer factor \\L\\ produces a digital signal whose spectrum can be calculated by partitioning the original spectrum into \\L\\ equal blocks and then summing (aliasing) those blocks. If only one of the blocks is nonzero, then the original signal at the higher sampling rate is exactly recoverable.

------------------------------------------------------------------------

**[Next](Appendix_Frequencies_Representable_by.html)  \|  [Prev](Continuous_Time_Aliasing_Theorem.html)  \|  [Up](Sampling_Theory.html)  \|  [Top](https://ccrma.stanford.edu/%7Ejos/mdft/mdft.html)  \|  [Index](Index_this_Document.html)  \|  [JOS Index](https://ccrma.stanford.edu/%7Ejos/GlobalJOSIndex.html)  \|  [JOS Pubs](https://ccrma.stanford.edu/%7Ejos/pubs.html)  \|  [JOS Home](https://ccrma.stanford.edu/%7Ejos)  \|  [Search](https://ccrma.stanford.edu/%7Ejos/index.html#searchform)**

------------------------------------------------------------------------

[\[How to cite this work\]](mdft-citation.html)  [\[Order a printed hardcopy\]](mdft-hardcopy.html)  [\[Comment on this page via email\]](mailto:jos@ccrma.stanford.edu?subject=Mathematics%20of%20the%20Discrete%20Fourier%20Transform%20(DFT),%20with%20Audio%20Applications%20---%20Second%20Edition&body=%5BPlease%20paste%20the%20page%20URL%20here%20and%20then%20comment.%5D)\

------------------------------------------------------------------------

##### \`\`[Mathematics of the Discrete Fourier Transform (DFT), with Audio Applications --- Second Edition](https://ccrma.stanford.edu/%7Ejos/mdft/)'', by [Julius O. Smith III](https://ccrma.stanford.edu/%7Ejos/), [W3K Publishing](http://www.w3k.org/books/), 2007, [ISBN](https://mathworld.wolfram.com/ISBN.html) 978-0-9745607-4-8\
Copyright © *2026-08-21* by [Julius O. Smith III](https://ccrma.stanford.edu/%7Ejos/)\
[Center for Computer Research in Music and Acoustics (CCRMA),](https://ccrma.stanford.edu/)   [Stanford University](http://www.stanford.edu/)\
[![CCRMA](https://ccrma.stanford.edu/%7Ejos/icons/CCRMALogoSmall.gif)](https://ccrma.stanford.edu/)
