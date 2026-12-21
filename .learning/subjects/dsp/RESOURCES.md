# 数字信号处理 Resources

> 定位：**延伸阅读 + 易变内容的核对来源**，不是"知识来源清单"（模型已掌握稳定基础知识）。
> 本清单按科目使命（3 周闭卷期末，推导 + 计算，教材以 Mitra 中译版为准）筛：**本校课内资料（真题、双语课件、作业答案）打头**，权威教材留作理论对照，代码验算只取官方文档。
> 课内资料来自南京邮电大学《数字信号处理 A(双语)》，老师按 11 章讲；文件都在 `reference/`，多数资料附 Markdown 转写（公式符号可能有丢失，公式以原 PDF 为准）。
> 多速率、统计信号处理、硬件实现主题**不收**——那些不在考核范围。

## Knowledge

- [Local: 期末练习题 1](reference/nas/期末练习题1.pdf) · 服务 dsp.final-practice
  10 页英文单选。第 9 页有重叠文本，以页面可见的五个样本为准。
- [Local: 期末练习题 2](reference/nas/期末练习题2.pdf) · 服务 dsp.final-practice
  9 页共 23 小问，按每页从上到下讲解。第 1 页核对模数和原点，第 8 页按图读出三条反馈支路与直通项。
- [Local: 期末练习题 3](reference/nas/期末练习题3.pdf) · 服务 dsp.final-practice
  7 页共 11 道编号题。第 2 页比较四种卷积流程，第 4 页按行对照十幅频响图，第 5～7 页从分贝和线性指标推导低通设计参数。

- [Local: 南邮《数字信号处理 A(双语)》期末真题 2021-2022A 卷 + 2024/2025 A 卷](reference/期末试卷-2021-2022A卷.md) · 服务 dsp.review、dsp.zt、dsp.dft、dsp.fft、dsp.fir、dsp.iir、dsp.past-exams
  第 18 课优先对照 [48 页二次校注版](reference/nas/数字信号处理复习试卷合订版_48页二次校注版.pdf)，可按相同 PDF 页码回查[原扫描版](<reference/nas/数字信号处理复习试卷合订版(1).pdf>)。[2024/2025 A 卷](<reference/nas/数字信号处理期末试卷 (1).pdf>) 独立编号，共 3 页。合订版首卷与 2021/2022 A 卷的六张手写材料配对，计算按印刷题面复核。
  一行说明：**整份清单的题型硬口径**——填空/选择到大题的题型与分值只按它定；已实见考点：z 变换与 ROC、DFT/FFT、窗函数设计、双线性变换与 Butterworth、采样。同组 `reference/期末试卷-数字信号处理期末试卷.md`（2024/2025 A 卷，选择 + 大题）、`reference/期末复习试卷合订版.md`（多套卷合订，91 KB，考前刷题型用）。`reference/期末试卷-2023-2024B卷.md` 是 OCR 转写，公式字样有错漏，题型与分值可信；其余两份亦有 OCR 抽取误差，公式以原 PDF 为准。
- [Local: 老师课件·双语版 第 1 次课 第 1 章 绪论](reference/课件双语-1第一次课—第1章绪论ppt.md) · 服务 dsp.intro
  一行说明：课程序言与全课路线图（DSP 在系统中的位置、后面 10 章怎么接）。开课第一遍就看，用它建全局地图，别一上来钻公式。
- [Local: 老师课件·双语版 第 2-3 次课 第 2 章 离散时间信号与系统](reference/课件双语-2第二次课—第2章（1）ppt.md) · 服务 dsp.signals、dsp.lti
  一行说明：序列运算、LTI 与卷积和的定义与图解法（第 2 次课），第 2 章后半在同目录 `reference/课件双语-3第三次课—第2章（2）ppt.md`。双语卷面的英文表述以这里为准。
- [Local: 老师课件·双语版 第 4-5 次课 第 3 章 DTFT 与采样](reference/课件双语-4第四次课—第3章（1）DTFTppt.md) · 服务 dsp.dtft、dsp.sampling
  一行说明：DTFT 的定义/性质（第 4 次课）与抽样、重建、混叠（第 5 次课 `reference/课件双语-5第五次课—第3章（2）采样ppt.md`）连成一条线；配 `reference/作业答案-第3章.md` 一起做。
- [Local: 老师课件·双语版 第 6-7 次课 第 4 章 系统时域/频域分析](reference/课件双语-6第六次课—第4章(1)系统时域分析ppt.md) · 服务 dsp.lti、dsp.freq-response
  一行说明：差分方程与卷积和的时域分析（第 6 次课）、系统频响与稳态/暂态响应（第 7 次课 `reference/课件双语-7第七次课—第4章(2)系统频域分析ppt.md`）；"频率响应与相位"这节的课堂口径在这里。
- [Local: 老师课件·双语版 第 8-10 次课 第 5 章 DFT、循环卷积、长序列卷积](reference/课件双语-8第八次课—第5章(1)DFTppt.md) · 服务 dsp.dft、dsp.circular
  一行说明：DFT 定义与性质（第 8 次课）→ 循环卷积（第 9 次课 `reference/课件双语-9第九次课—第5章(2)循环卷积ppt.md`）→ 长序列/分段卷积（第 10 次课 `reference/课件双语-10第十次课—第5章(3)长序列卷积.md`）三步一条线，正对卷面的 DFT 计算题；配 `reference/作业答案-第5章.md`。
- [Local: 老师课件·双语版 第 11-13 次课 第 6 章 z 变换与系统 z 域分析](reference/课件双语-11第十一次课—第6章z变换（1）ppt.md) · 服务 dsp.zt、dsp.inverse-zt
  一行说明：z 变换定义与收敛域（第 11 次课）、性质与逆变换（第 12 次课 `reference/课件双语-12第十二次课—第6章z变换（2）ppt.md`）、系统 z 域分析（第 13 次课 `reference/课件双语-13第十三次课—第6章(3)系统z域分析ppt.md`）。z 变换零基础就从这里起步，配 `reference/作业答案-第6章.md`。
- [Local: 老师课件·双语版 第 15-16 次课 第 7 章 线性相位与简单滤波器](reference/课件双语-15第十五次课—第7章（1）线性相位ppt.md) · 服务 dsp.freq-response、dsp.fir、dsp.linear-phase
  一行说明：线性相位 FIR 的四种类型与约束条件（第 15 次课）、简单滤波器与逆滤波器（第 16 次课 `reference/课件双语-16第十六次课—第7章(2)简单滤波器与逆滤波器.md`）。这是第 10 章 FIR 设计的理论前置，先看它。
- [Local: 老师课件·双语版 第 22 次课 第 8 章 框图实现](reference/课件双语-22第二十二次课—第8章框图实现ppt.md) · 服务 dsp.fir、dsp.iir、dsp.block
  一行说明：直接型/级联型/并联型/转置型框图与流图（也是量化效应的来源）。考"画框图""给框图写 H(z)"时照它，配 `reference/习题汇总-8-11章基础版.md` 的 Chapter 8 题。
- [Local: 老师课件·双语版 第 17-18 次课 第 9 章 IIR 滤波器设计](reference/课件双语-17第十七次课—第9章IIR滤波器设计(1).md) · 服务 dsp.iir
  一行说明：模拟原型（Butterworth 等）→ 双线性变换（含预畸变）→ 数字 IIR 的完整流程（第 18 次课 `reference/课件双语-18第十八次课—第9章IIR滤波器设计(2).md`）。卷面设计题按这四步写，别跳步。
- [Local: 老师课件·双语版 第 19 次课 第 10 章 FIR 滤波器设计](reference/课件双语-19第十九次课—第10章FIR滤波器设计.md) · 服务 dsp.fir
  一行说明：窗函数法（含各窗主瓣宽度/旁瓣衰减表）与频率采样法；配 `reference/习题汇总-8-11章提高版.md` 的设计题练够算路。
- [Local: 老师课件·双语版 第 20-21 次课 第 11 章 FFT](reference/课件双语-20第二十次课—第11章FFT（1）.md) · 服务 dsp.fft
  一行说明：基 2 DIT/DIF 蝶形推导与运算量比较（第 21 次课 `reference/课件双语-21第二十一次课—第11章FFT（2）.md`）。手算蝶形按这里的编号与约定，别混用教材的另一种画法。
- [Local: 作业答案 第 1-6 章（7 份）](reference/作业答案-第3章.md) · 服务 dsp.signals、dsp.lti、dsp.dtft、dsp.sampling、dsp.freq-response、dsp.dft、dsp.circular、dsp.zt、dsp.inverse-zt
  一行说明：老师给的**规范解法**（`reference/作业答案-第1章1.1-1.2.md`、`-第1章1.3-1.4.md`、`-第2章.md`、`-第3章.md`、`-第4章.md`、`-第5章.md`、`-第6章.md`）。卷面写步骤的格式照它，别照教材的简写。
- [Local: 课堂习题答案 18 份（按章对应）](reference/习题答案-1第二章（1）习题答案.md) · 服务 dsp.signals、dsp.lti、dsp.dtft、dsp.sampling、dsp.freq-response、dsp.dft、dsp.circular、dsp.zt、dsp.inverse-zt、dsp.iir、dsp.fir、dsp.fft
  一行说明：同目录共 18 份、按章对应（第二章(1)(2)、第三章 DTFT、采样、系统时域/频域、DFT、循环卷积、Z 变换(1)(2)、系统 z 域、线性相位、简单滤波器、IIR、FIR、系统框图、FFT(1)(2)，如 `reference/习题答案-16第二十次课系统框图习题答案.md`）。和作业答案分工不同：这里更贴课件例题，课堂讲过的题照它对步骤。
- [Local: 复习串讲一套（复习课 + 复习 PPT + 习题课）](reference/复习课-24秋.md) · 服务 dsp.review
  一行说明：考前串讲（24 秋复习课 `reference/复习课-24秋.md`、第 24 次课复习课 `reference/复习课-第二十四次课.md` 与 **完整版** `reference/复习课-第二十四次课完整版.md`、宋浩然复习 PPT `reference/复习PPT-宋浩然_DSP_复习shr(第1章_第6章).md` 与 `reference/复习PPT-宋浩然_DSP_复习shr(第7章_第11章).md`、习题课 `reference/习题课-第14次课（双语版）.md`、`reference/习题课-第14次课（2-6章）.md` 与 `reference/习题课-7-11章（双语版）.md`）。离考试一周时用它排复习顺序；完整版里按章给了作业题与计算题的逐步解法，串讲以它为主。
- [Local: 习题汇总 8-11 章（基础版 / 提高版）](reference/习题汇总-8-11章基础版.md) · 服务 dsp.fir、dsp.iir、dsp.fft、dsp.review
  一行说明：第 8-11 章（框图、IIR、FIR、FFT）成组练习，分基础/提高两档（提高版 `reference/习题汇总-8-11章提高版.md`）。设计题练不够时从这里补，基础版先过。
- [Local: 答疑汇总 1-2 + DSP 常见单词表](reference/答疑汇总-1.md) · 服务 dsp.review、dsp.freq-response
  一行说明：老师答疑原话（如"怎么由 H(z) 判低通/高通/带通/带阻"、`reference/答疑汇总-2.md`）+ 中英术语对照表 `reference/DSP常见单词.md`。双语卷面术语不认识时先查单词表。
- [Local: 老师课件·中文版（Mitra 体系，16 份）](reference/课件中文-Ch3_3.1.1离散傅里叶级数DFS.md) · 服务 dsp.zt、dsp.dft、dsp.fft、dsp.fir、dsp.iir
  一行说明：中文讲法、按 Mitra 章目铺的知识块（绪论/Ch1 信号与 z 变换/Ch3 DFS-DFT-FFT/Ch4 IIR/Ch5 FIR/Ch6 实现结构），双语课件看不懂时对照这里。`reference/课件中文-Ch6_6.2-6.5量化效应.md` 属有限字长专题，考核范围外，跳过。
- [Local: Mitra《数字信号处理——基于计算机的方法》第三版中译本（扫描 PDF，无文本层）](reference/nas/DSP_第三版_中译本v2.pdf) · 服务 dsp.intro、dsp.zt、dsp.dft、dsp.fir、dsp.iir
  一行说明：教材原书扫描件，**只作公式对照用**——正文与推导已由课件 md、作业答案覆盖，做题对不上符号时翻它核原式（无文本层，不能检索、不做 OCR）。
- [Book: 数字信号处理——基于计算机的方法（第四版）by Sanjit K. Mitra，余翔宇 译](https://www.hxedu.com.cn/hxedu/hg/book/bookInfo.html?code=G0339211) · 服务 dsp.intro、dsp.signals、dsp.lti、dsp.zt、dsp.inverse-zt、dsp.dtft、dsp.sampling、dsp.dft、dsp.fft、dsp.circular、dsp.freq-response、dsp.fir、dsp.iir、dsp.review
  一行说明：**理论对照的主教材**（电子工业出版社官方书页，ISBN 9787121339219，第四版中译）。符号、术语、章节顺序以它为准；课内课件讲得跳的地方回这里补推导。学生手上的电子书正文未提供路径，本条目只给官方书页做核对。
- [Book: Discrete-Time Signal Processing, 3rd ed. by Alan V. Oppenheim & Ronald W. Schafer — MIT OCW 免费全本](https://ocw.mit.edu/courses/res-6-dtsp-discrete-time-signal-processing/) · 服务 dsp.zt、dsp.inverse-zt、dsp.dtft、dsp.sampling、dsp.dft、dsp.fft、dsp.circular、dsp.freq-response、dsp.fir、dsp.iir
  一行说明：Mitra 之外的第二权威对照，OCW 上第三版整本免费（另有第一、二版）。z 变换与收敛域的严格定义、FIR 窗函数法与 IIR 双线性变换的标准讲法在这里最完整。
- [Book: 数字信号处理教程（第五版）by 程佩青 — 清华大学出版社](https://www.tup.tsinghua.edu.cn/bookscenter/book_07199802.html) · 服务 dsp.zt、dsp.inverse-zt、dsp.dft、dsp.fft、dsp.fir、dsp.iir、dsp.review
  一行说明：中文教材里与国内期末题型最贴的一本（部分分式步骤、基 2 FFT 蝶形画法、窗函数设计四步写得可直接照做）。和老师双语课件的步骤不一致时，以老师课件为准、用它补细节。
- [Book: 数字信号处理——理论、算法与实现（第四版）by 胡广书 — 清华大学出版社](http://www.tup.tsinghua.edu.cn/booksCenter/book_09790701.html) · 服务 dsp.dft、dsp.fft、dsp.circular、dsp.freq-response、dsp.fir、dsp.iir
  一行说明：算法层面的细节比 Mitra 细（FFT 运算量比较、循环卷积与线性卷积的混叠条件、指标到阶数的换算），做题卡在"到底用哪个公式"时查。只按需翻，不整本读。
- [Book: Mathematics of the Discrete Fourier Transform (DFT) by Julius O. Smith III — CCRMA 在线全本](https://ccrma.stanford.edu/~jos/mdft/) · 服务 dsp.dtft、dsp.dft、dsp.fft、dsp.circular、dsp.sampling
  一行说明：把 DFT 当正交基投影来推——正交性 → DFT 定义 → 移位/卷积/对称/Parseval 各条性质 → 基 2 FFT，链条完整，正对"性质要能自己重推"。
- [Book: Introduction to Digital Filters with Audio Applications by Julius O. Smith III — CCRMA 在线全本](https://ccrma.stanford.edu/~jos/filters/) · 服务 dsp.zt、dsp.inverse-zt、dsp.freq-response、dsp.fir、dsp.iir
  一行说明：部分分式展开逐步演算最全（假分式先长除、重极点、共轭极点合成二阶节），逆 z 变换就是照 PFE 写；收敛域见其 §Existence of the Z Transform。
- [Book: The Scientist and Engineer's Guide to Digital Signal Processing by Steven W. Smith](https://www.dspguide.com/) · 服务 dsp.intro、dsp.signals、dsp.lti、dsp.review
  一行说明：几乎不写数学、全靠图讲直觉的一本免费全本（卷积、采样、DFT 的"为什么"讲得最好）。前置忘光时先读它建立直觉，再回 Mitra 补推导。
- [Course: 6.341 Discrete-Time Signal Processing（Oppenheim 主讲）讲义 — MIT OCW](https://ocw.mit.edu/courses/6-341-discrete-time-signal-processing-fall-2005/pages/lecture-notes/) · 服务 dsp.zt、dsp.dft、dsp.fft、dsp.sampling、dsp.freq-response
  一行说明：整套讲义 PDF（每讲一个主题：离散时间系统、DTFT、DFT、逆 z 变换、频率响应）。老师课件缺某块的推导时当替补讲义用。
- [Source: Discrete Time Fourier Transform (DTFT) by J. O. Smith III](https://ccrma.stanford.edu/~jos/mdft/Discrete_Time_Fourier_Transform.html) · 已落盘 `sources/jos-mdft-dtft.md` · 服务 dsp.dtft
  一行说明：DTFT 作为 DFT 在 N→∞ 的极限形式给出，含正反变换与频率变量归一化约定；用于给课件对齐 DTFT 的定义式与记号。
- [Source: Sampling Theorem by J. O. Smith III](https://ccrma.stanford.edu/~jos/mdft/Sampling_Theorem.html) · 已落盘 `sources/jos-mdft-sampling.md` · 服务 dsp.sampling
  一行说明：采样定理的陈述与完整证明（由连续时间混叠定理推出），含重建插值式；老师课件第 5 次课的证明若不够完整，用这份补。
- [Source: The Z Transform by J. O. Smith III](https://ccrma.stanford.edu/~jos/filters/Z_Transform.html) · 已落盘 `sources/jos-filters-z-transform.md` · 服务 dsp.zt
  一行说明：双边/单边 z 变换定义、与 DTFT 的关系、移位与卷积定理；用于给课件定 z 变换的记号与性质推导骨架（收敛域在书中相邻一节）。
- [Source: Inverting the Z Transform by J. O. Smith III](https://ccrma.stanford.edu/~jos/filters/Inverting_Z_Transform.html) · 已落盘 `sources/jos-filters-inverting-z.md` · 服务 dsp.inverse-zt
  一行说明：由部分分式直接读出逆 z 变换（r_i p_i^n）、假分式情形下先剥出 FIR 部分；对齐"部分分式 / 长除法求逆变换"的例题步骤。

## 易变内容的官方核对来源

- [Doc: Signal processing (scipy.signal) 参考手册 by SciPy 1.18.0](https://docs.scipy.org/doc/scipy/reference/signal.html) · 已落盘 `sources/scipy-signal-index.md` · 服务 dsp.fir、dsp.iir、dsp.freq-response
  一行说明：**用于核对代码验算处的版本差异**——`firwin`/`get_window`（窗函数法 FIR）、`butter`/`cheb1ord`/`iirdesign`（IIR 指标到阶数）、`bilinear`/`bilinear_zpk`（双线性变换的 `fs` 语义）、`freqz`/`group_delay`（幅频与群延迟）、`residuez`（部分分式）；书上写的是旧版 MATLAB 函数名，现行 Python 对应关系以这份官方文档为准。
- [Doc: Window functions (scipy.signal.windows) by SciPy 1.18.0](https://docs.scipy.org/doc/scipy/reference/signal.windows.html) · 服务 dsp.fir
  一行说明：**用于核对窗函数参数差异**——矩形/汉宁/海明/布莱克曼/凯泽各窗的现行参数与主瓣宽度、旁瓣衰减定义；卷面上"用××窗设计"的指标换算按这里核，避免与旧版教材的窗定义（对称 vs 周期）打架。
- [Doc: Discrete Fourier Transform (numpy.fft) by NumPy stable](https://numpy.org/doc/stable/reference/routines.fft.html) · 已落盘 `sources/numpy-fft-index.md` · 服务 dsp.fft、dsp.dft
  一行说明：**用于核对归一化约定的版本差异**——`fft`/`ifft` 的 1/N 落在哪一侧、`norm="ortho"`/`"forward"` 的含义、`rfft` 与实信号对称性的对应；"手算结果和代码对不上"多半是这里的约定没对齐。

## Wisdom (Communities)

- [DSPRelated](https://www.dsprelated.com/)
  一行说明：工程师社区与博客站，滤波器设计与指标换算类问题有人答；纸面推导卡住时用来查"别人怎么理解这条性质"。不当作知识来源，只当讨论区。

## Gaps

### 找不到权威来源的领域

- **Mitra 中译版正文**：无公开合法全文，出版社只给书目页；NAS 里的 `reference/nas/DSP_第三版_中译本v2.pdf` 是**扫描件（无文本层，29.6 MB）**，未转文本、也不做 OCR——清单里给了 PDF 指针，但搜索不到、只能整本翻着对公式，文本区补不了公式。
- **`reference/DSP慕课习题整理.md` 不可读**：转换后只剩 37 处图片引用（指向本机 `C:\Users\...` 路径），图未落盘、正文为空；`reference/nas/` 里也没有对应的慕课习题 PDF，需重取。
- **中文术语对照表**：老师双语课件、Mitra 中译版、程佩青、胡广书几家译名不完全一致，无官方对照表；`reference/DSP常见单词.md` 只覆盖常用词，性质与定理名仍需以 `GLOSSARY.md` 为准。

### 抓不动的站点

- **dsp.stackexchange.com**：403（Cloudflare 人机验证，直连与内置抓取都停在 "Just a moment..." 页）；人工浏览正常，但脚本取不到正文与配图。
- **www.phei.cn（电子工业出版社主站）**：连接失败／超时（curl 多次返回 000，取不到任何内容）；同一本书的官方书页改走其教育站点 hxedu.com.cn，可正常打开。
