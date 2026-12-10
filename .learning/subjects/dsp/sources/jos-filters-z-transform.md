# The Z Transform — Introduction to Digital Filters (J. O. Smith III)

> 来源：https://ccrma.stanford.edu/~jos/filters/Z_Transform.html
> 抓取日期：2026-12-04；抓取方式：curl + pandoc 转 Markdown，正文未改写。

**[Next](Existence_Z_Transform.html)  \|  [Prev](Transfer_Function_Analysis.html)  \|  [Up](Transfer_Function_Analysis.html)  \|  [Top](https://ccrma.stanford.edu/%7Ejos/filters/filters.html)  \|  [Index](Index_this_Document.html)  \|  [JOS Index](https://ccrma.stanford.edu/%7Ejos/GlobalJOSIndex.html)  \|  [JOS Pubs](https://ccrma.stanford.edu/%7Ejos/pubs.html)  \|  [JOS Home](https://ccrma.stanford.edu/%7Ejos)  \|  [Search](https://ccrma.stanford.edu/%7Ejos/index.html#searchform)**

------------------------------------------------------------------------

\
The [*Z* Transform](https://ccrma.stanford.edu/~jos/filters/Z_Transform.html%20)
--------------------------------------------------------------------------------

The *bilateral *z* transform* of the discrete-time [signal](http://ccrma.stanford.edu/~jos/filters/Definition_Signal.html) \\x(n)\\ is defined to be

\begin{equation}X(z) \isdefs \sum\_{n=-\infty}^\infty x(n) z^{-n} \qquad\hbox{(bilateral {\it z} transform)} \end{equation}

where \\z\\ is a [complex variable](https://ccrma.stanford.edu/~jos/mdft/Complex_Numbers.html). Since signals are typically defined to begin (become nonzero) at time \\n = 0\\, and since [filters](https://ccrma.stanford.edu/~jos/filters/What_Filter.html) are often assumed to be [causal](https://ccrma.stanford.edu/~jos/filters/Causal_Recursive_Filters.html),[^(6.1)](footnode.html#foot11003) the lower summation limit given above may be written as 0 rather than \\-\infty\\ to yield the *unilateral *z* transform*:

\begin{equation}X(z) \isdefs \sum\_{n=0}^\infty x(n) z^{-n} \qquad\hbox{(unilateral {\it z} transform)}\end{equation}

The unilateral *z* transform is most commonly used. For inverting *z* transforms, see §[6.8](Partial_Fraction_Expansion.html#sec:pfe).

Recall (§[4.1](Definition_Signal.html#sec:sigdef)) that the mathematical representation of a discrete-time signal \\x(n)\\ maps each integer \\n\in\ints\\ to a [complex number](https://ccrma.stanford.edu/~jos/mdft/Complex_Numbers.html) (\\x(n)\in\complex\\) or [real number](http://mathworld.wolfram.com/RealNumber.html) (\\x(n)\in\reals\\). The *z* transform of \\x\\, on the other hand, \\X(z)\\, maps every complex number \\z\in\complex\\ to a new complex number \\X(z)\in\complex\\. On a higher level, the *z* transform, viewed as a [*linear operator*](https://mathworld.wolfram.com/LinearOperator.html), maps an entire signal \\x\\ to its *z* transform \\X\\. We think of this as a \`\`function to function'' mapping. We may say \\X\\ is the *z* transform of \\x\\ by writing

\\\fbox{\$\displaystyle X \leftrightarrow x\$}\\

or, using operator notation,

\\X(z) = \Zscr_z\\x(\cdot)\\\\

which can be abbreviated as

\\X = \Zscr\\x\\.\\

One also sees the convenient but possibly misleading notation \\X(z) \leftrightarrow x(n)\\, in which \\n\\ and \\z\\ must be understood as standing for the entire domains \\n\in\ints\\ and \\z\in\complex\\, as opposed to denoting particular fixed values.

The *z* transform of a signal \\x\\ can be regarded as a *polynomial* in \\\zi\\, with coefficients given by the signal samples. For example, the signal

\\x(n) = \funcalign{n+1}{0\leq n \leq 2}{0}{\mbox{otherwise}}\\

has the *z* transform \\X(z) = 1 + 2\zi+ 3z^{-2} = 1 + 2\zi+ 3(\zi)^2\\.

------------------------------------------------------------------------

**[Next](Existence_Z_Transform.html)  \|  [Prev](Transfer_Function_Analysis.html)  \|  [Up](Transfer_Function_Analysis.html)  \|  [Top](https://ccrma.stanford.edu/%7Ejos/filters/filters.html)  \|  [Index](Index_this_Document.html)  \|  [JOS Index](https://ccrma.stanford.edu/%7Ejos/GlobalJOSIndex.html)  \|  [JOS Pubs](https://ccrma.stanford.edu/%7Ejos/pubs.html)  \|  [JOS Home](https://ccrma.stanford.edu/%7Ejos)  \|  [Search](https://ccrma.stanford.edu/%7Ejos/index.html#searchform)**

------------------------------------------------------------------------

[\[How to cite this work\]](filters-citation.html)  [\[Order a printed hardcopy\]](filters-hardcopy.html)  [\[Comment on this page via email\]](mailto:jos@ccrma.stanford.edu?subject=Introduction%20to%20Digital%20Filters%20with%20Audio%20Applications&body=%5BPlease%20paste%20the%20page%20URL%20here%20and%20then%20comment.%5D)\

------------------------------------------------------------------------

##### \`\`[Introduction to Digital Filters with Audio Applications](https://ccrma.stanford.edu/%7Ejos/filters/)'', by [Julius O. Smith III](https://ccrma.stanford.edu/%7Ejos/), (September 2007 Edition)\
Copyright © *2026-08-21* by [Julius O. Smith III](https://ccrma.stanford.edu/%7Ejos/)\
[Center for Computer Research in Music and Acoustics (CCRMA),](https://ccrma.stanford.edu/)   [Stanford University](http://www.stanford.edu/)\
[![CCRMA](https://ccrma.stanford.edu/%7Ejos/icons/CCRMALogoSmall.gif)](https://ccrma.stanford.edu/)
