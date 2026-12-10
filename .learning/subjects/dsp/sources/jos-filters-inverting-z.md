# Inverting the Z Transform — Introduction to Digital Filters (J. O. Smith III)

> 来源：https://ccrma.stanford.edu/~jos/filters/Inverting_Z_Transform.html
> 抓取日期：2026-12-04；抓取方式：curl + pandoc 转 Markdown，正文未改写。

**[Next](FIR_Part_PFE.html)  \|  [Prev](PFE_Real_Second_Order_Sections.html)  \|  [Up](Partial_Fraction_Expansion.html)  \|  [Top](https://ccrma.stanford.edu/%7Ejos/filters/filters.html)  \|  [Index](Index_this_Document.html)  \|  [JOS Index](https://ccrma.stanford.edu/%7Ejos/GlobalJOSIndex.html)  \|  [JOS Pubs](https://ccrma.stanford.edu/%7Ejos/pubs.html)  \|  [JOS Home](https://ccrma.stanford.edu/%7Ejos)  \|  [Search](https://ccrma.stanford.edu/%7Ejos/index.html#searchform)**

------------------------------------------------------------------------

### \
Inverting the [Z Transform](https://ccrma.stanford.edu/~jos/filters/Z_Transform.html%20)

The [partial fraction expansion](https://ccrma.stanford.edu/~jos/filters/Partial_Fraction_Expansion.html) ([PFE](https://ccrma.stanford.edu/~jos/filters/Partial_Fraction_Expansion.html)) provides a simple means for inverting the *z* transform of [rational transfer functions](https://ccrma.stanford.edu/~jos/filters/Transfer_Function_I.html). The PFE provides a sum of first-order terms of the form

\\H_i(z) \eqsp \frac{r_i}{1-p_i\zi}.\\

It is easily verified that such a term is the *z* transform of

\\h_i(n) \eqsp r_i p_i^n, \quad n=0,1,2,\ldots\\.\\

Thus, the inverse *z* transform of \\H(z)\\ is simply

\\h(n) \eqsp \sum\_{i=1}^N h_i(n) \eqsp \sum\_{i=1}^N r_i p_i^n, \quad n=0,1,2,\ldots\\.\\

Thus, the [impulse response](https://ccrma.stanford.edu/~jos/filters/Impulse_Response_Representation.html) of every strictly proper [LTI filter](https://ccrma.stanford.edu/~jos/filters/Linear_Time_Invariant_Digital_Filters.html) (with distinct [poles](https://ccrma.stanford.edu/~jos/filters/Pole_Zero_Analysis_I.html)) can be interpreted as a [*linear combination of sampled complex [exponentials](https://ccrma.stanford.edu/~jos/mdft/Exponentials.html). Recall that a uniformly sampled [exponential](https://ccrma.stanford.edu/~jos/mdft/Exponentials.html) is the same thing as a [*geometric sequence*](https://en.wikipedia.org/wiki/Geometric_progression). Thus, \\h\\ is a linear combination of \\N\\ geometric sequences. The *term ratio* of the \\i\\th geometric sequence is the \\i\\th pole, \\p_i\\, and the *coefficient* of the \\i\\th sequence is the \\i\\th [residue](https://ccrma.stanford.edu/~jos/filters/Partial_Fraction_Expansion.html), \\r_i\\.*](https://mathworld.wolfram.com/LinearCombination.html)

In the *improper* case, discussed in the next section, we additionally obtain an [*FIR part*](https://ccrma.stanford.edu/~jos/filters/FIR_Digital_Filters.html) in the *z* transform to be inverted:

\\F(z) \eqsp f_0 + f_1\zi+ f_2\zmt+ \cdots + f_K z^{-K} \\\longleftrightarrow\\ \[f_0,f_1,\ldots,f_K,0,0,\ldots\].\\

The [FIR](https://ccrma.stanford.edu/~jos/filters/FIR_Digital_Filters.html) part (a [finite-order](https://ccrma.stanford.edu/~jos/filters/Filter_Order.html) polynomial in \\\zi\\) is also easily inverted by inspection.

The case of repeated poles is addressed in §[6.8.5](Repeated_Poles.html#sec:reppoles) below.

------------------------------------------------------------------------

**[Next](FIR_Part_PFE.html)  \|  [Prev](PFE_Real_Second_Order_Sections.html)  \|  [Up](Partial_Fraction_Expansion.html)  \|  [Top](https://ccrma.stanford.edu/%7Ejos/filters/filters.html)  \|  [Index](Index_this_Document.html)  \|  [JOS Index](https://ccrma.stanford.edu/%7Ejos/GlobalJOSIndex.html)  \|  [JOS Pubs](https://ccrma.stanford.edu/%7Ejos/pubs.html)  \|  [JOS Home](https://ccrma.stanford.edu/%7Ejos)  \|  [Search](https://ccrma.stanford.edu/%7Ejos/index.html#searchform)**

------------------------------------------------------------------------

[\[How to cite this work\]](filters-citation.html)  [\[Order a printed hardcopy\]](filters-hardcopy.html)  [\[Comment on this page via email\]](mailto:jos@ccrma.stanford.edu?subject=Introduction%20to%20Digital%20Filters%20with%20Audio%20Applications&body=%5BPlease%20paste%20the%20page%20URL%20here%20and%20then%20comment.%5D)\

------------------------------------------------------------------------

##### \`\`[Introduction to Digital Filters with Audio Applications](https://ccrma.stanford.edu/%7Ejos/filters/)'', by [Julius O. Smith III](https://ccrma.stanford.edu/%7Ejos/), (September 2007 Edition)\
Copyright © *2026-08-21* by [Julius O. Smith III](https://ccrma.stanford.edu/%7Ejos/)\
[Center for Computer Research in Music and Acoustics (CCRMA),](https://ccrma.stanford.edu/)   [Stanford University](http://www.stanford.edu/)\
[![CCRMA](https://ccrma.stanford.edu/%7Ejos/icons/CCRMALogoSmall.gif)](https://ccrma.stanford.edu/)
