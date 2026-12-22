# 拓扑单射矩阵乘积算符的两站点融合与分裂

**本地匿名审阅稿。** 两个输入已经满足 Inamura 定义 IV.1 的全部条件后，再把相邻两站合为一块即可。取得这些输入之前的初始分块没有给出统一界。论文第 3 节是完整陈述，第 10 节核对平移例的系数，第 11 节区分前人结果与形式核验范围。

| 交付物 | 中文 | English |
| --- | --- | --- |
| 研究论文，含 16 条参考文献 | [12 页 PDF](output/pdf/paper-zh.pdf) · [TeX](source/paper-zh.tex) | [12-page PDF](output/pdf/paper-en.pdf) · [TeX](source/paper-en.tex) |
| 独立重要性说明 | [2 页 PDF](output/pdf/significance-zh.pdf) · [TeX](source/significance-zh.tex) | [2-page PDF](output/pdf/significance-en.pdf) · [TeX](source/significance-en.tex) |
| 论证与出处 | [文献、代码和归一化比对](comparison.md) | [Lean source map](release/mapping.md) |
| Lean 复现及分发准备 | [本地准备程序](release/prepare.py) | [Standalone instructions](release/README.md) · [Notice](release/NOTICE.md) |

## 数学边界

* 每个正整数 $n$、任意两个物理词都要满足同一列通道的周期融合律。允许不同标签承载完全相同的张量。各标签分别计数。允许的输入不包含长度依赖的权重。
* 对每组给定数据，同一组映射对任意正数个两站点块完成提取。对所有有序相邻块，重构只要求在原虚拟键上满足 $C_q(\sum_z g_z f_z)C_p=C_qC_p$。构造会给出 $f_zg_z=I$，却不推出原堆叠的零长度迹与通道迹之和相等。
* 商空间取自两站点堆叠。约化论证对任意有限矩阵族给出一个可选的切口。这里先选择保持相邻乘积的切口，再用正定平稳形式确定通道直和，最后将映射拉回原键。单靠周期迹得到的任意约化并无这样的相容性保证。
* 对每个标签，四个端点常数先于自由指标选定。左右各有一个正值，两个求和方向共用它。第 10 节依照定义图式作收缩。原文 v3 式 (VI.16) 与期刊版式 (174) 中后两个系数的顺序和此计算有出入，详见[核算](comparison.md#两组端点系数的核对)。
* 指标齐性、适用的酉融合范畴实现必须弱整以及斐波那契例子，都使用 Inamura 的后续论证。相容性定理没有把这些后果收入 Lean 主声明，也没有为一般对称性下结论。

## 核验链

相对路径均从本目录起算。原题采用 `research-atlas-comparator@72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` 的[声明](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/input/atlas/lean/ResearchAtlas/Atlas0111TopologicalMpoFusionSplittingCompatibility/Challenge.lean)和[矩阵定义](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/ResearchAtlas/Atlas0111TopologicalMpoFusionSplittingCompatibility/Definition.lean)。

| 版本 | 核对依据 |
| --- | --- |
| `8af373eadb583ed66d90e9fcee43347192222895` | [数学原稿](../../research/topological-mpo-fusion-splitting-compatibility/output/proof.md)与形式化单元内的副本逐字节相同。正文按实编证明统一了右端自由指标，采用允许非正交补空间的约化、保留本征值的虚拟换基和基元组上的正词理想。 |
| `0aec72d8eed3a5860091e50226f292057b75487d` | [主声明](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/Solution.lean)、[双站点见证](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/MPO/Fusion.lean#L113)与[公理输出](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/work/check/axiom.log)。主声明的本地导入闭包为 16 个模块，含锁定定义，不含原题占位文件。 |
| `b541077fbabdbca68ccb473f548b7be29220bb84` | [默认报告](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/work/check/comparator.json)与[六项重放](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/work/check/paranoid.json)均为 `accepted`、`sandboxed: false`。另见[补充审计](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/work/check/supplement.log)。`endpoint_two` 对任意两站点相容映射给出系数，`channel_topological_two` 给出通道拓扑性。均为另行编译的下游结果。 |
| `93c00ad6a322e65df2db589b2fcabb6c17d6b6c1` | [最终核验记录](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/work/verification.md)、[独立恢复日志](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/work/check/restore.log)及[原稿对照表](https://github.com/TheorySwampland/topological-mpo--lean/blob/main/research/topological-mpo-fusion-splitting-compatibility-lean/output/Guide.md)。主证 25 项及附录 5 项输出均逐字节复现。此提交未改动实编的 Lean 源。 |

本次审稿比对 Git 对象、声明、文件摘要、编译日志和内核报告，未重复大规模编译。原工程离线校验通过 19 份输入和 30 份构建、源码或许可文件。两次 Comparator 运行使用锁定的共享依赖，目标仅为原题主声明。公理恰为 `propext`、`Classical.choice`、`Quot.sound`。未验证沙箱隔离，也未从零重建所有外部依赖。图式、来源和优先权须另作学术判断。

## TeX 与 PDF

保留整个 [source](source/) 目录。中英文正文分别成篇，共用[公式](source/identity.tex)、[图示](source/diagram.tex)、[参考文献](source/reference.tex)和[版式](source/layout.tex)。两份重要性说明另有[共用公式及阅读线索](source/significance.tex)。

在本目录执行以下命令。第一条只核查现有四份 PDF。第二条按本机 `latexmk` 配置顺序编译并在检查通过后更新 `output/pdf/`。最后一条精确复算平移例。

```sh
uv run --no-project script/review.py
uv run --no-project script/review.py --build
uv run --no-project script/shift.py
```

本机使用 TeX Live 2025 和 Poppler。入口的魔法注释指定 XeLaTeX。默认配置将中间文件和 SyncTeX 放在 `source/.aux/`。如果单独在常规 TeX Live 环境编译，可从 `source/` 执行 `latexmk -xelatex -outdir=.aux <entry.tex>`。本机使用 `yurie-thm`，缺少该包时自动改用 `amsthm`。两种语言的备用定理环境均试编通过。STIX Two、Libertinus、Fandol 字体使用 TeX Live 的文件名。

审阅采用日志、文本、边界框、字体及元数据检查。两稿的 56 个编号位置、引文次序、16 条参考文献及外部链接集合一致。PDF 未列作者。审阅文件仅取生成的 PDF，不含可能记录本地路径的编译产物。

## GitHub 源码准备

在本目录运行。默认只读检查提交对象。`--upstream` 从三个第三方项目的公开固定版本下载片段对应的整文件和许可证作摘要比对。`--stage` 在本目录下的 `tmp/lean-<随机串>/` 生成独立预览树，打印路径，不覆盖已有目录。

```sh
uv run --no-project release/prepare.py
uv run --no-project release/prepare.py --upstream
uv run --no-project release/prepare.py --stage
```

预览树含 44 个文件，包括逐文件的 `SHA256SUMS`、原题比较入口、实编源码、附录、工具链、依赖锁、许可与移植记录、四份审计输出以及可独立使用的英文指南。已在预览树根目录验证 `shasum -a 256 -c SHA256SUMS` 的 43 个条目。脚本不复制 Git 历史、私有工作笔记、外部论文源码、编译缓存、机器路径或远端配置。独立树的源码根是 `output/`，比较用的原题入口放在同级 `input/`。

**分发尚未授权。** 本地准备程序只在本机生成预览。保留已有 Apache-2.0、MIT 和工具链许可、署名及修改标记。原题、坐标定义与本地新增部分的分发权限须另行确认。此目录没有为它们授予新许可，也没有执行推送、外发或发布。
