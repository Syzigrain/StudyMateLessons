# NumPy 稳定版参考手册 — Discrete Fourier Transform (numpy.fft)

> 来源：https://numpy.org/doc/stable/reference/routines.fft.html
> 抓取日期：2026-12-04；抓取方式：curl + pandoc 转 Markdown，正文未改写。

- [](../index.html)
- [NumPy reference](index.html)
- [NumPy’s module structure](module_structure.html)
- Discrete Fourier Transform

# Discrete Fourier Transform[\#](#discrete-fourier-transform "Link to this heading")

The SciPy module [`scipy.fft`](https://docs.scipy.org/doc/scipy/reference/fft.html#module-scipy.fft "(in SciPy v1.18.0)") is a more comprehensive superset of [`numpy.fft`](#module-numpy.fft "numpy.fft"), which includes only a basic set of routines.

## Standard FFTs[\#](#standard-ffts "Link to this heading")

|  |  |
|----|----|
| [`fft`](generated/numpy.fft.fft.html#numpy.fft.fft "numpy.fft.fft")(a\[, n, axis, norm, out\]) | Compute the one-dimensional discrete Fourier Transform. |
| [`ifft`](generated/numpy.fft.ifft.html#numpy.fft.ifft "numpy.fft.ifft")(a\[, n, axis, norm, out\]) | Compute the one-dimensional inverse discrete Fourier Transform. |
| [`fft2`](generated/numpy.fft.fft2.html#numpy.fft.fft2 "numpy.fft.fft2")(a\[, s, axes, norm, out\]) | Compute the 2-dimensional discrete Fourier Transform. |
| [`ifft2`](generated/numpy.fft.ifft2.html#numpy.fft.ifft2 "numpy.fft.ifft2")(a\[, s, axes, norm, out\]) | Compute the 2-dimensional inverse discrete Fourier Transform. |
| [`fftn`](generated/numpy.fft.fftn.html#numpy.fft.fftn "numpy.fft.fftn")(a\[, s, axes, norm, out\]) | Compute the N-dimensional discrete Fourier Transform. |
| [`ifftn`](generated/numpy.fft.ifftn.html#numpy.fft.ifftn "numpy.fft.ifftn")(a\[, s, axes, norm, out\]) | Compute the N-dimensional inverse discrete Fourier Transform. |

## Real FFTs[\#](#real-ffts "Link to this heading")

|  |  |
|----|----|
| [`rfft`](generated/numpy.fft.rfft.html#numpy.fft.rfft "numpy.fft.rfft")(a\[, n, axis, norm, out\]) | Compute the one-dimensional discrete Fourier Transform for real input. |
| [`irfft`](generated/numpy.fft.irfft.html#numpy.fft.irfft "numpy.fft.irfft")(a\[, n, axis, norm, out\]) | Computes the inverse of [`rfft`](generated/numpy.fft.rfft.html#numpy.fft.rfft "numpy.fft.rfft"). |
| [`rfft2`](generated/numpy.fft.rfft2.html#numpy.fft.rfft2 "numpy.fft.rfft2")(a\[, s, axes, norm, out\]) | Compute the 2-dimensional FFT of a real array. |
| [`irfft2`](generated/numpy.fft.irfft2.html#numpy.fft.irfft2 "numpy.fft.irfft2")(a\[, s, axes, norm, out\]) | Computes the inverse of [`rfft2`](generated/numpy.fft.rfft2.html#numpy.fft.rfft2 "numpy.fft.rfft2"). |
| [`rfftn`](generated/numpy.fft.rfftn.html#numpy.fft.rfftn "numpy.fft.rfftn")(a\[, s, axes, norm, out\]) | Compute the N-dimensional discrete Fourier Transform for real input. |
| [`irfftn`](generated/numpy.fft.irfftn.html#numpy.fft.irfftn "numpy.fft.irfftn")(a\[, s, axes, norm, out\]) | Computes the inverse of [`rfftn`](generated/numpy.fft.rfftn.html#numpy.fft.rfftn "numpy.fft.rfftn"). |

## Hermitian FFTs[\#](#hermitian-ffts "Link to this heading")

|  |  |
|----|----|
| [`hfft`](generated/numpy.fft.hfft.html#numpy.fft.hfft "numpy.fft.hfft")(a\[, n, axis, norm, out\]) | Compute the FFT of a signal that has Hermitian symmetry, i.e., a real spectrum. |
| [`ihfft`](generated/numpy.fft.ihfft.html#numpy.fft.ihfft "numpy.fft.ihfft")(a\[, n, axis, norm, out\]) | Compute the inverse FFT of a signal that has Hermitian symmetry. |

## Helper routines[\#](#helper-routines "Link to this heading")

|  |  |
|----|----|
| [`fftfreq`](generated/numpy.fft.fftfreq.html#numpy.fft.fftfreq "numpy.fft.fftfreq")(n\[, d, device\]) | Return the Discrete Fourier Transform sample frequencies. |
| [`rfftfreq`](generated/numpy.fft.rfftfreq.html#numpy.fft.rfftfreq "numpy.fft.rfftfreq")(n\[, d, device\]) | Return the Discrete Fourier Transform sample frequencies (for usage with rfft, irfft). |
| [`fftshift`](generated/numpy.fft.fftshift.html#numpy.fft.fftshift "numpy.fft.fftshift")(x\[, axes\]) | Shift the zero-frequency component to the center of the spectrum. |
| [`ifftshift`](generated/numpy.fft.ifftshift.html#numpy.fft.ifftshift "numpy.fft.ifftshift")(x\[, axes\]) | The inverse of [`fftshift`](generated/numpy.fft.fftshift.html#numpy.fft.fftshift "numpy.fft.fftshift"). |

## Background information[\#](#background-information "Link to this heading")

Fourier analysis is fundamentally a method for expressing a function as a sum of periodic components, and for recovering the function from those components. When both the function and its Fourier transform are replaced with discretized counterparts, it is called the discrete Fourier transform (DFT). The DFT has become a mainstay of numerical computing in part because of a very fast algorithm for computing it, called the Fast Fourier Transform (FFT), which was known to Gauss (1805) and was brought to light in its current form by Cooley and Tukey [\[CT\]](#rfb1dc64dd6a5-ct). Press et al. [\[NR\]](#rfb1dc64dd6a5-nr) provide an accessible introduction to Fourier analysis and its applications.

Because the discrete Fourier transform separates its input into components that contribute at discrete frequencies, it has a great number of applications in digital signal processing, e.g., for filtering, and in this context the discretized input to the transform is customarily referred to as a *signal*, which exists in the *time domain*. The output is called a *spectrum* or *transform* and exists in the *frequency domain*.

## Implementation details[\#](#implementation-details "Link to this heading")

There are many ways to define the DFT, varying in the sign of the exponent, normalization, etc. In this implementation, the DFT is defined as

\\A_k = \sum\_{m=0}^{n-1} a_m \exp\left\\-2\pi i{mk \over n}\right\\ \qquad k = 0,\ldots,n-1.\\

The DFT is in general defined for complex inputs and outputs, and a single-frequency component at linear frequency \\f\\ is represented by a complex exponential \\a_m = \exp\\2\pi i\\f m\Delta t\\\\, where \\\Delta t\\ is the sampling interval.

The values in the result follow so-called “standard” order: If `A`` ``=`` ``fft(a,`` ``n)`, then `A[0]` contains the zero-frequency term (the sum of the signal), which is always purely real for real inputs. Then `A[1:n/2]` contains the positive-frequency terms, and `A[n/2+1:]` contains the negative-frequency terms, in order of decreasingly negative frequency. For an even number of input points, `A[n/2]` represents both positive and negative Nyquist frequency, and is also purely real for real input. For an odd number of input points, `A[(n-1)/2]` contains the largest positive frequency, while `A[(n+1)/2]` contains the largest negative frequency. The routine `np.fft.fftfreq(n)` returns an array giving the frequencies of corresponding elements in the output. The routine `np.fft.fftshift(A)` shifts transforms and their frequencies to put the zero-frequency components in the middle, and `np.fft.ifftshift(A)` undoes that shift.

When the input *a* is a time-domain signal and `A`` ``=`` ``fft(a)`, `np.abs(A)` is its amplitude spectrum and `np.abs(A)**2` is its power spectrum. The phase spectrum is obtained by `np.angle(A)`.

The inverse DFT is defined as

\\a_m = \frac{1}{n}\sum\_{k=0}^{n-1}A_k\exp\left\\2\pi i{mk\over n}\right\\ \qquad m = 0,\ldots,n-1.\\

It differs from the forward transform by the sign of the exponential argument and the default normalization by \\1/n\\.

## Type Promotion[\#](#type-promotion "Link to this heading")

[`numpy.fft`](#module-numpy.fft "numpy.fft") promotes `float32` and `complex64` arrays to `float64` and `complex128` arrays respectively. For an FFT implementation that does not promote input arrays, see [`scipy.fftpack`](https://docs.scipy.org/doc/scipy/reference/fftpack.html#module-scipy.fftpack "(in SciPy v1.18.0)").

## Normalization[\#](#normalization "Link to this heading")

The argument `norm` indicates which direction of the pair of direct/inverse transforms is scaled and with what normalization factor. The default normalization (`"backward"`) has the direct (forward) transforms unscaled and the inverse (backward) transforms scaled by \\1/n\\. It is possible to obtain unitary transforms by setting the keyword argument `norm` to `"ortho"` so that both direct and inverse transforms are scaled by \\1/\sqrt{n}\\. Finally, setting the keyword argument `norm` to `"forward"` has the direct transforms scaled by \\1/n\\ and the inverse transforms unscaled (i.e. exactly opposite to the default `"backward"`). *None* is an alias of the default option `"backward"` for backward compatibility.

## Real and Hermitian transforms[\#](#real-and-hermitian-transforms "Link to this heading")

When the input is purely real, its transform is Hermitian, i.e., the component at frequency \\f_k\\ is the complex conjugate of the component at frequency \\-f_k\\, which means that for real inputs there is no information in the negative frequency components that is not already available from the positive frequency components. The family of [`rfft`](generated/numpy.fft.rfft.html#numpy.fft.rfft "numpy.fft.rfft") functions is designed to operate on real inputs, and exploits this symmetry by computing only the positive frequency components, up to and including the Nyquist frequency. Thus, `n` input points produce `n/2+1` complex output points. The inverses of this family assumes the same symmetry of its input, and for an output of `n` points uses `n/2+1` input points.

Correspondingly, when the spectrum is purely real, the signal is Hermitian. The [`hfft`](generated/numpy.fft.hfft.html#numpy.fft.hfft "numpy.fft.hfft") family of functions exploits this symmetry by using `n/2+1` complex points in the input (time) domain for `n` real points in the frequency domain.

In higher dimensions, FFTs are used, e.g., for image analysis and filtering. The computational efficiency of the FFT means that it can also be a faster way to compute large convolutions, using the property that a convolution in the time domain is equivalent to a point-by-point multiplication in the frequency domain.

## Higher dimensions[\#](#higher-dimensions "Link to this heading")

In two dimensions, the DFT is defined as

\\A\_{kl} = \sum\_{m=0}^{M-1} \sum\_{n=0}^{N-1} a\_{mn}\exp\left\\-2\pi i \left({mk\over M}+{nl\over N}\right)\right\\ \qquad k = 0, \ldots, M-1;\quad l = 0, \ldots, N-1,\\

which extends in the obvious way to higher dimensions, and the inverses in higher dimensions also extend in the same way.

## References[\#](#references "Link to this heading")

\[[CT](#id1)\]

Cooley, James W., and John W. Tukey, 1965, “An algorithm for the machine calculation of complex Fourier series,” *Math. Comput.* 19: 297-301.

\[[NR](#id2)\]

Press, W., Teukolsky, S., Vetterline, W.T., and Flannery, B.P., 2007, *Numerical Recipes: The Art of Scientific Computing*, ch. 12-13. Cambridge Univ. Press, Cambridge, UK.

## Examples[\#](#examples "Link to this heading")

For examples, see the various functions.

[](generated/numpy.exceptions.TooHardError.html "previous page")

previous

numpy.exceptions.TooHardError

[](generated/numpy.fft.fft.html "next page")

next

numpy.fft.fft

On this page

- [Standard FFTs](#standard-ffts)
- [Real FFTs](#real-ffts)
- [Hermitian FFTs](#hermitian-ffts)
- [Helper routines](#helper-routines)
- [Background information](#background-information)
- [Implementation details](#implementation-details)
- [Type Promotion](#type-promotion)
- [Normalization](#normalization)
- [Real and Hermitian transforms](#real-and-hermitian-transforms)
- [Higher dimensions](#higher-dimensions)
- [References](#references)
- [Examples](#examples)
