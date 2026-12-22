# 文献与代码比对

核对日为 2026-12-12 UTC。本文供本地审阅。对照基准是 Inamura [arXiv:2602.12053v3](https://arxiv.org/pdf/2602.12053v3) 的图式与[锁定的矩阵命题](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/input/atlas/lean/ResearchAtlas/Atlas0111TopologicalMpoFusionSplittingCompatibility/Challenge.lean)。下文只报告在所列检索范围内找到的结果，不能证明绝对优先权。

## 判别标准

要完全覆盖原题，已有结果应能在两输入已满足 IV.10–11、各指定通道仅假定单射、每个正长度有系数为一的周期恒等式时，同时给出以下结论。

* 同一个有限的进一步分块，以及一组保留每个标签的映射。若已有结果只给某个有限分块，也会覆盖原题的存在性，此时只剩数值界等加强值得区分。
* 同一组映射在所有正块长上提取，通道和在任意两个相邻的堆叠块之间重构，并满足两条断裂拉链式。
* 使用给定的左右 Perron 代表，在两个物理求和方向上分别有左右端点恒等式。每个标签的常数先于自由指标选定。

检索所及，最接近的工作分别覆盖提取、足够长处的断裂关系、附加条件下的完全可约性或相容时的物理后果。未定位到同时推出这三项的外部定理。

## 数学来源

| 来源 | 可依赖的内容 | 与本命题的关系 |
| --- | --- | --- |
| [Inamura, v3](https://arxiv.org/pdf/2602.12053v3)，[正式发表版](https://doi.org/10.21468/SciPostPhys.21.4.088) | 原文页 18、34–35 的定义及第 VII 节问题 1。第 VI 节处理幺正、无反常融合范畴与有限阿贝尔 Kramers–Wannier 例子。 | 第 V 节的通道拓扑性、维数关系和指标结论以相容性为条件。第 VII 节推论 1 另有有限系统与 QCA 混合约定。本文回答指定矩阵命题。页码与图号以 arXiv v3 为准。 |
| [Pérez-García 等](https://arxiv.org/abs/quant-ph/0608197v2)、[Bultinck 等，§3.2，式 (18)–(21)](https://arxiv.org/pdf/1511.08090v2) | MPS 标准形、逐块压缩与融合重数，后者还区分严格拉链条件。 | 开键上的非对角部分会在取迹时消失。提取本身没有给出相邻插入与四端点。 |
| [Molnár 等，命题 20–21](https://arxiv.org/pdf/1706.07329v2)、[Ohyama–Ryu，命题 5](https://arxiv.org/pdf/2405.05325v1)、[Lu–Xu–You，附录 A，式 (A.6)](https://arxiv.org/pdf/2505.00673v2) | 单正规目标的约化、幂零余项、超过幂零长度后的断裂式及较弱的拉链关系。末篇已查 2026-11-23 修订版。 | 这里的目标是一整列可重复的指定通道。两站点界取自输入的边界式，不依赖一般余项的幂零长度。 |
| [Garre-Rubio–Lootens–Molnár，§3 及附录 A](https://arxiv.org/pdf/2203.12563v3) | 在含任意边界的封闭性等条件下处理 MPO 对称性和融合。 | 原题只提供一对输入的周期乘法。 |
| [Wolf，命题 6.11、定理 6.13](https://mediatum.ub.tum.de/doc/1701036/1701036.pdf.Show)、[Etingof 等，定理 2.5、2.17](https://arxiv.org/pdf/0901.0827v5) | 忠实平稳态与不变投影，半单表示的特征判别。 | 这些是已有机制。关键是先在特定商空间上构造正定形式，再补足正词迹缺少的单位元。 |
| [Jones–Yang，定理 1.2、推论 1.3](https://arxiv.org/abs/2603.09949v2)、[Wen–Inamura–Schäfer-Nameki，§§1–3](https://arxiv.org/abs/2605.15194v1) | 前者研究相对对称子代数的范畴对偶算符与红外范畴，后者构造弱整范畴的 QCA 细化实现，在缺陷假设下约束指标。 | 这些结果各有自己的量词。为某个范畴构造一种实现，不能为任意给定张量组产生要求的映射。 |
| [Seifnashri–Shao，§5.3 及附录 G](https://arxiv.org/pdf/2611.22928v1)、[Bunner–Jones](https://arxiv.org/abs/2605.21327v2) | 前者以局域性保持的纯可对偶量子信道描述非可逆 QCA，讨论随长度变化的系数。后者允许无限维辅助空间。 | 原题的固定正整数重数、精确有限环恒等式、有限维物理空间缺一不可。 |

另查 [INSPIRE 原文记录及其施引文献](https://inspirehep.net/literature/3118996)。以 `refersto:recid:3118996` 在其 [literature API](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A3118996) 得到 13 条记录。逐题名筛查，另查 [Sato–Hidaka–Kobayashi](https://arxiv.org/abs/2606.11527v1) 的序贯电路不变量与 [2612.02573](https://arxiv.org/abs/2612.02573) 的混态及无能隙框架。使用 `2602.12053`、`topological injective MPO`、`broken zipper`、`two-sided zipper`、`fusion and splitting`、`homogeneity of the index`、`weak integrality` 与 QCA、tensor product、MPO 等组合查找前后续工作。施引索引和关键词都会漏检。

另查 Kawahigashi 的 [2511.10080](https://arxiv.org/abs/2511.10080) 与 [2611.02582](https://arxiv.org/abs/2611.02582)。这两篇的拉链条件涉及二维拓扑序、双幺正联络及子因子，与这里给定一维周期乘法后求四端点的蕴含关系不同。

## 两组端点系数的核对

把 [v3 第 35 页](https://arxiv.org/pdf/2602.12053v3#page=35) 的定义式 (V.5) 和 (V.6) 各自闭合外部物理腿。同一端的两式都在对全部物理输入、输出求和，所用映射和边界相同。通道侧给出非零转移本征矩阵的同一倍数。故对固定映射和边界，必有 $a^\ell=b^\ell$、$a^r=b^r$。这一步也可直接从锁定定义的 `fromLeft`、`fromRight` 与 `Function.swap` 读出。

[v3 第 43 页](https://arxiv.org/pdf/2602.12053v3#page=43) 的平移例取 $T^\dagger T$。文献式 (VI.14)–(VI.15) 令两个输入边界各为 $I/\sqrt d$，乘积即 $I/d$。用给定的 $f=\langle\Omega|/\sqrt d$、$g=|\Omega\rangle/\sqrt d$，一站堆叠为 $M^{ij}=|ij\rangle\langle\Omega|$。于是 $fM^{ij}=\delta_{ij}f$ 而 $M^{ij}g=\sqrt d|ij\rangle$。文献规范给出 $(d^{-1},d,d^{-1},d)$，本文迹一规范给出 $(d^{-2},1,d^{-2},1)$，次序均为 $(a^\ell,a^r,b^\ell,b^r)$。原文 (VI.16) 的后两项与此相反。[期刊版第 33 页定义式 (137)–(138)](https://scipost.org/SciPostPhys.21.4.088/pdf#page=33) 与[第 40 页式 (174)](https://scipost.org/SciPostPhys.21.4.088/pdf#page=40) 也有同一差异。本文采用定义图式，不依赖算例中的系数表。

双语论文第 10 节给出通维计算。[独立算例脚本](script/shift.py) 从输入矩阵单位构造堆叠，在 $d=2,3$、块长 $1,2$ 时以整数和分数枚举自由指标、相邻乘积和两种归一化。有限核算只复查例子，不承担一般证明。

## 最接近的形式化

对照 [TNLean 固定版本](https://github.com/LionSR/TNLean/tree/4be0153a42371d519310898e7af23385dd84d729)，另见 [Lu–Tjoa–Cirac](https://arxiv.org/abs/2607.07857v1) 的项目背景。下表区分可以使用的已有数学、实际移植的源码与本文论证。

| 声明或文件 | 原有量词与限制 | 本文使用边界 |
| --- | --- | --- |
| [MPOProduct](https://github.com/LionSR/TNLean/blob/4be0153a42371d519310898e7af23385dd84d729/TNLean/MPS/FundamentalTheorem/OperatorProduct/MPOProduct.lean#L75-L100)、[MultiBlock](https://github.com/LionSR/TNLean/blob/4be0153a42371d519310898e7af23385dd84d729/TNLean/MPS/FundamentalTheorem/Compression/MultiBlock.lean#L642-L658) | 对每个正长成立的周期乘积和，允许权重的长度次幂。每个正维目标块只需某正长度的词张满，即 [IsNormal](https://github.com/LionSR/QICLean/blob/3dd75e7331b4fd7d5473d3ab213692556afd15a6/QICLean/Kraus/Injectivity.lean#L174-L195)。在本文可令权重为一，用不同标签保留重复。存在一组原堆叠压缩映射，可提取各标签的所有词，并容许幂零余项。 | 已有的逐块约化。没有要求任意这类映射都能重构相邻乘积，更没有保证这些映射满足四个端点。本文在双站点堆叠上另构造一组。未直接导入此定理。 |
| [NormalizedCompressionSimilarity](https://github.com/LionSR/TNLean/blob/4be0153a42371d519310898e7af23385dd84d729/TNLean/MPS/FundamentalTheorem/Compression/NormalizedCompressionSimilarity.lean#L170-L193) | 在整个源键上要求左规范及正定不动点。由正词迹得到维数和与同时相似。 | 原堆叠不保证这些条件。得到商空间上的双忠实形式后，数学上可共同归一化再应用这一机制。这里在虚拟换基中保留共同本征值。 |
| [CompleteZipperFusionBlocked](https://github.com/LionSR/TNLean/blob/4be0153a42371d519310898e7af23385dd84d729/TNLean/MPS/FundamentalTheorem/Zipper/CompleteZipperFusionBlocked.lean#L307-L336)、[ZipperUniqueness](https://github.com/LionSR/TNLean/blob/4be0153a42371d519310898e7af23385dd84d729/TNLean/MPS/Operator/Fusion/ZipperUniqueness.lean) | `ofStarBlocked` 需整族各对乘积、块在规范与相位下互不等价及生成代数的星封闭。可单列融合重数。唯一性结果比较已给出的精确拉链分解。 | 本题无此整族、星封闭或现成精确分解的假设。 |
| [Google DeepMind 的迹判别接口](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/RepresentationTheory/AlgebraRepresentation/BrauerNesbitt.lean#L611-L631)、[TauCeti 的实现](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/RingTheory/Semisimple/Trace/Basic.lean#L106-L116) | 比较特征零半单表示在整个代数上的迹。 | DeepMind 接口用于定位。实质移植来自 TauCeti。将正词理想作用到同一基元组以补单位元，再用迹判别。 |

## 近期公开检索

* [OpenAI math 目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md#L6654)的第 265 项涉及二维面积律和 PEPS 近似。另核[形式化清单](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)。
* [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) 的六项项目入口包括无限维不变子空间和格问题，与有限维多矩阵族约化的假设不同。
* [Google DeepMind formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 的[公开目录](https://google-deepmind.github.io/formal-papers/data/manifest.json)快照为 2026-12-11 23:24 UTC，共 24,807 项。按题名、作者与 arXiv 号查 Inamura、2602.12053、matrix product operator/state、MPO、zipper、non-invertible symmetry 等，近邻有压缩 MPO–MPS 乘积、量子层析和动力学。另查 [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88)、[formal-quantum-computation](https://github.com/google-deepmind/formal-quantum-computation/tree/a88de8ff65d78af564b2373088ca369dc95f6547) 及 [Physlib 模块入口](https://github.com/leanprover-community/physlib/blob/9dca6d9983e26ee5c4f7d78fb76cc866ce4b37f0/Physlib.lean)。
* [Hexagon 公共目录](https://hexagonmath.org/api/v1)用 `GET /api/v1/works?q=<phrase>` 查元数据。`matrix product operator`、`topological injective`、`matrix product state`、`two-sided zipper`、`broken zipper`、`weak integrality`、`non-invertible symmetry`、`quantum cellular automata`、`Inamura` 各零命中。`fusion category` 的 12 项与 `matrix product` 的 2 项逐题名排查。此检索不覆盖未公开稿或全部 PDF 内文。

## 实际移植与许可

本次从固定提交按[词表示](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/provenance/Word)、[矩阵论证](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/provenance/Tensor)、[迹判同](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/provenance/TauCeti)独立取回源文件。23 条源文件记录中 `StationarySplitting.lean` 重复列出，去重后 22 个整文件的 SHA-256、所列行号范围及 3 份上游许可证均核对通过。整文件摘要标识来源，不能解读为整份文件全部复制。

* [TNLean 4be0153a](https://github.com/LionSR/TNLean/tree/4be0153a42371d519310898e7af23385dd84d729) 六个文件，涉及堆叠词、中心、平稳投影、词模与坐标变换。
* [QICLean 3dd75e73](https://github.com/LionSR/QICLean/tree/3dd75e7331b4fd7d5473d3ab213692556afd15a6) 十个文件，涉及分块、Kraus 映射、迹配对、幂等分解、投影、平方根、换基及词代数。部分源文件仍署 TNLean，保留原有声明。检索日分支头为 [905b6d54](https://github.com/LionSR/QICLean/tree/905b6d54f2563f144e7ee7ebc703ff0a5fa7d785)。
* [TauCeti d91980bd](https://github.com/TauCetiProject/TauCeti/tree/d91980bdc255e6e50506be147ad9bcb88eb9fcc0) 六个文件，涉及同型投影、分块迹、半单模比较与计重。检索日分支头为 [e0c9948c](https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c)。
* 三个项目相关代码均为 [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0.html)。核验的对象是适配后的项目源码。实际 Lake 直接依赖只有 Mathlib，详见[九个包的锁定与许可](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/provenance/Lake.tsv)。没有把上述目录中未用到的声明、论文源码或示例纳入验收范围。
* 分发准备保留许可文本、适用署名及修改说明。第三方许可没有为题面、手稿和其余本地新增内容选择许可证。参见 [GitHub 的仓库许可说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)和[项目许可记录](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/license/README.md)。任何实际对外分发前仍需单独确认这些内容的授权。
