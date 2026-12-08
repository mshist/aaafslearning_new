---
type: source
title: "全文：基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型"
paper: "[[003 基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型]]"
source_file: "科研/小样本文献每天一读/基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型.epub"
chars: 25306
created: 2026-11-29
---

# 全文：基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型

> [!warning] 自动抽取
> 由 `tools/ingest_batch.py` 从原件抽取，未校对；公式、表格、图注可能丢失或错位。原件：`科研/小样本文献每天一读/基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型.epub`

## 正文

基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型 
 
 
 
 
 DOI： 10.16731/j.cnki.1671-3133.2025.12.001 
 
 
 基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型 
 
 
 贺永姣 1,2 
 
 王林 2 
 
 章晓爽 1,2 
 
 黎格献 1,2 
 
 杜阳 1,2 
 
 
 
 ( 1.贵州民族大学数据科学与信息工程学院,贵阳550025 
 2.贵州民族大学贵州省模式识别与智能系统重点实验室,贵阳550025 )
 
 
 摘要： 在现代工业产品的生产中，目标缺陷检测技术面临诸多挑战，如提取的共享特征不平衡、特征通道权重分配不精确和缺陷检测精度较低等问题。针对上述问题，提出一种BP-DFO Faster R-CNN缺陷检测模型。该模型在目标金字塔结构后引入平衡金字塔机制，并在此基础上增加动态特征优化架构。不仅解决了共享特征不平衡的问题，还实现了全局上下文信息和局部细节特征的高效融合，从而克服传统通道注意力机制因忽视局部信息而导致的特征权重分配不准确的问题。最后，对区域生成网络(Region Proposal Network, RPN)进行了改进，在其头部集成轻量级通道优化器，显著增强区域生成网络对不同特征和尺度通道的选择能力，从而优化缺陷检测任务的性能。在NEU-DET、PCB、GC10-DET缺陷数据集上进行对比实验，在5-way 5-shot的训练策略中分别取得了31.0%、22.1%和21.8%的平均精度，在5-way 10-shot的训练策略中分别取得了50.2%、35.5%和31.5%的平均精度，均优于其他对比模型。 
 
 关键词： 
 工业产品 
 表面缺陷检测 
 平衡金字塔机制 
 Faster R-CNN 
 动态特征优化 
 小样本 
 
 
 中图分类号： TP391.41 
 
 文献标识码： A 
 
 文章编号： 1671-3133(2025)12-0001-11 
 
 0 引言 
 在工业生产中，由于加工、设计和设备故障等因素，产品表面常常出现龟裂、夹杂物及斑块等缺陷，这些缺陷可能会增加生产成本、造成资源浪费和经济损失，甚至危及工人和消费者的安全；因此，对工业产品进行缺陷检测 
 [1] 
 尤为重要。传统的缺陷检测主要依赖质检员的主观判断，这种方法难以保证产品的检测精度。随着机器学习和计算机视觉 
 [2] 
 技术的迅速发展，对工业产品的自动化检测已成为深度学习领域的重要研究内容。然而，深度学习的模型性能通常依赖大量的训练样本数据。在工业生产中，受制于良品率，缺陷样本数量有限，导致检测模型可能出现过拟合，从而影响检测性能；因此，如何在样本有限的情况下，解决过拟合问题，使神经网络在缺陷检测中保持高精度和高效率，已成为当前研究的重点。研究者们通过元学习、数据增强、度量学习和模型优化等新方法，提升模型在小样本下的泛化能力和检测性能 
 [3] 
 。 
 小样本目标检测 
 [4] 
 (Few-Shot Object Detection)旨在用少量的标注样本检测新类样本中的目标，能有效缓解传统深度学习模型中样本过拟合的问题。Faster R-CNN 
 [5] 
 是一种经典的小样本目标检测方法，通过引入区域生成网络(Region Proposal Network, RPN)模块，实现目标检测的实时处理。单次多边框检测(Single Shot multibox Detector, SSD) 
 [6] 
 是单阶段的目标检测算法，直接从图像中预测边界框和类别分数。LSTD 
 [7] 
 通过结合SSD和Faster R-CNN的优点，用元特征学习和重权机制，结合单阶段检测架构，实现了从少量标注样本中快速学习新类别检测的能力。PNPDet 
 [8] 
 通过独立子网络实现基础类别和新类别识别的解耦，并将距离度量学习集成到子网络中。P-G RPN 
 [9] 
 网络通过融合原型信息来指导预选框生成。FSODup 
 [10] 
 是通用原型小样本目标检测框架，有效地缓解了对象类别不平衡的问题。UMFT 
 [11] 
 利用Transformer结构，结合ViT(Vision Transformer)与BERT(Bidirectional Encoder Representations from Transformers)特性，在不依赖RPN的情况下实现高效的多模态学习。SUN等人 
 [12] 
 利用了视觉提示学习 (Visual Prompt Learning, VPL)和Transformer检测器(DEtection with TRansformers, DETR)的思想，通过结合视觉提示和伪类嵌入来改进目标框的生成。上述方法均生成了更好的缺陷检测器，提高了模型的泛化能力和检测能力。 
 已有的研究表明，小样本目标检测技术取得了显著的进步。特征金字塔 
 [13] 
 (Feature Pyramid Network, FPN)结合了来自不同层次的特征，提高了模型在各种尺度目标上的检测性能。PANet网络 
 [14] 
 在FPN的基础上改进，通过自底向上的路径增强，加强了整个特征层次结构，使得底层的准确定位信号能够加速传播到最顶层的特征。NAS-FPN 
 [15] 
 通过神经网络结构搜索发现一种用于目标检测的可扩展特征金字塔结构。但是上述模型在特征提取的过程中，均在不同特征层间存在信息不平衡；传统的通道注意力机制主要关注全局信息而忽略局部信息。RPN模块用于生成可能包含物体的候选区域。CRPN 
 [16] 
 在RPN的基础上改进，通过特征相似性推导新类别的网络参数，提高检测性能，但同时，也会导致区域RPN模块在不同尺度目标检测上的表现较差。 
 针对上述问题，本文提出BP-DFO Faster R-CNN缺陷检测模型，在FPN模块后引入了平衡特征金字塔 
 [17] 
 (Balanced Feature Pyramid, BFP),在BFP的最后一层嵌入动态特征优化架构(Dynamic Feature Optimization Architecture, DFOA),确保每个特征层均衡地包含低级和高级特征信息，该架构不仅充分考虑全局信息，还有效整合了局部信息，从而解决了通道注意力机制因未充分利用局部信息而导致特征权重分配不准确的问题。此外，在RPN模块中嵌入轻量级通道优化器 (Lightweight Channel Optimizer, LCO),以识别当前任务中具有较高重要性的通道。该设计增强了RPN模块对不同特征和尺度通道的选择性，从而显著提升了整体性能。主要贡献如下。 
 1)提出BFP和DFOA两个模块，以解决提取的共享特征不平衡和特征权重分配不合理的问题，从而增强共享特征的表示能力。 
 2)为显著提升RPN模块在处理不同特征和尺度通道时的选择性，并增强模型对缺陷样本的识别能力，设计了一种先进的改进型RPN模块。 
 3)在3个公开数据集上进行大量的实验，验证了本文提出的BP-DFO Faster R-CNN缺陷检测模型在极少样本场景下的优异检测效果，显著提升了模型的检测精度，但BFP和DFOA两个模块的叠加增加了模型复杂度，在RPN头部集成轻量级通道优化器可能影响推理速度。 
 1 理论基础 
 1.1 小样本学习 
 小样本学习 
 [3] 
 旨在通过有限的标注样本来识别新概念。元学习方法基于过去任务的经验提升学习能力，实现学会学习；度量学习方法侧重于学习判别性特征表示，用于下游任务；数据增强的方法通过增加训练样本的数量来防止模型过拟合 
 [18] 
 。目前，小样本学习模型大多集中在分类任务上。相比之下，小样本目标检测任务更具挑战性，因为它不仅需要分类，还需要定位目标。 
 1.2 小样本目标检测 
 近年来，小样本目标检测领域逐渐成为研究热点，元学习是一种有效的小样本目标检测方法。FSCE模型 
 [19] 
 提出学习对比性感知的目标建议编码，以促进检测目标的分类。TFA模型 
 [20] 
 通过仅在第二阶段微调分类器，简化了两阶段微调方法。MPSR模型 
 [21] 
 提出了多尺度正样本细化来处理尺度方差问题。CAA模型 
 [22] 
 减少了类别间的偏向和类之间的混淆。ACDG模型 
 [17] 
 使用特征图通道自适应加权机制，提升了特征提取网络的表征能力。ECEA模型 
 [23] 
 帮助小样本检测器完全预测对象。DCNet模块 
 [24] 
 充分利用支持信息来辅助新类别对象的检测过程。上述模型展示了小样本目标检测取得的重大突破；因此，BP-DFO Faster R-CNN模型采用与FSCE类似的框架，以进一步提高检测性能。 
 2 缺陷检测模型 
 2.1 模型框架 
 本文提出一种BP-DFO Faster R-CNN小样本缺陷检测模型，其框架结构如图1所示。首先，将缺陷图像输入骨干网络(ResNet-101、FPN),综合平衡语义特征来加强原始特征，使金字塔中的每个分辨率层从其他分辨率层中获得相等的信息，从而平衡信息流并使特征更具区分性，以提取包含丰富信息的特征图 F 
 * 。然后，将特征图 F 
 * 传递给RPN,增强RPN对不同通道特征的选择性，以生成包含坐标与分类信息的多个提议区域 P 。利用感兴趣区域(Region of Interest, RoI)对 P 与 F 
 * 进行最大池化操作，得到尺寸统一的特征 F 。最后，通过分类回归网络中的边界框回归、余弦分类器以及有监督对比学习，实现对缺陷的类别与边界框的预测。 
 
 图1 BP-DFO Faster R-CNN缺陷检测模型 
 2.2 平衡特征金字塔 
 FPN的主要目标是利用卷积网络构建自高到低的语义特征金字塔，通过引入自上而下的路径和横向连接，将丰富的语义特征与高分辨率特征相结合，从而使网络更好地适应分类和定位。利用目标金字塔处理图像的共享特征时，由于提取的共享特征存在不平衡问题，导致生成的特征图未能充分包含丰富的图像信息，从而影响模型的整体性能。平衡特征金字塔 
 [25] 
 (Balanced Feature Pyramid, BFP)的每一层的特征信息来自不同级别的特征层，不同级别的特征层的贡献度都一样，平衡特征金字塔的构造方式如图2所示。BFP使用深度集成的平衡语义特征来增强多级特征，使每个分辨率层获得均衡的信息，有效地解决了特征不平衡的问题。 
 
 图2 平衡特征金字塔 
 图像在经过骨干网络(ResNet-101)后进入目标金字塔，在目标金字塔后引入BFP模块，获得平衡后的共享特征 F 。其中， L 为多级特征的数量， F 
 l 
 为分辨率级别 l 处的特征， l 
 min 和 l 
 max 分别为所涉及的最低和最高水平的特征级数。图2中， F 
 2 具有最高的分辨率，为了集成多层特征并同时保持它们的语义层次，首先将多层特征{ F 
 2 , F 
 3 , F 
 4 , F 
 5 }的大小调整为中间大小，即与 F 
 5 大小相同，再分别使用插值和最大池化。一旦特征被重采样，通过简单平均来获得平衡的特征 F ,计算方式为： 
 
 
 F = 
 1 
 L 
 
 
 
 ∑ 
 
 l = l 
 
 
 min 
 
 
 
 
 l 
 
 
 max 
 
 
 
 
 F 
 
 
 l 
 
             
       
 ( 1 ) 
 
 
 接着，采用相反的过程对提取的特征进行重新缩放。这一过程不仅将高层特征的语义信息向下传递，还将其与低层次的空间细节进行融合。这样的双向信息流动确保了即使是最底层的特征图也能够获得丰富的语义指导。 
 2.3 动态特征优化架构 
 动态特征优化架构通过互相关运算获取不同粒度的全局和局部信息之间的相关性，系统地促进它们之间的相互作用，实现更为有效的特征权重分配。在BFP中，通道注意力机制仅依赖全连接层来捕捉全局信息，缺乏对局部信息的交互，导致图像特征权重分配不够准确，通过在BFP最后一层嵌入动态特征优化架构，来替换平衡特征金字塔的最后一层Refine部分，从而增强模型特征的表示，其架构如图3所示。 
 
 图3 动态特征优化架构(DFOA) 
 首先，为了从平衡特征图中获得通道信息，通过全局平均池化将包含全局信息的特征图变换为通道描述符。其描述如下：给定一个特征图 F 
 ∈ R 
 C 
 
 × 
 H 
 
 × 
 W 
 ,其中 C 、 H 和 W 分别为通道数、高度和宽度，这些值通过全局平均池化生成通道描述符 U 
 ∈ R 
 C 
 ,第 n 个通道元素 U 
 n 
 为： 
 
 
 U 
 
 n 
 
 = f 
 
 
 G A Ρ 
 
 
 ( F 
 
 n 
 
 ) = 
 1 
 
 Η × W 
 
 
 
 
 ∑ 
 
 i = 1 
 
 Η 
 
 
 
 
 ∑ 
 
 j = 1 
 
 W 
 
 F 
 
 
 
 
 n 
 
 ( i , j )             
       
 ( 2 ) 
 
 
 式中： F 
 n 
 ( i , j )为第 n 个通道特征图在位置( i , j )的值； f 
 GAP 为全局平均池化函数，通过该函数可以将特征图 F 的形状从 C × H × W 转换为 C ×1×1。 
 为了确保模型参数的数量较小，同时获取局部通道信息，使用带状矩阵 B 
 进行局部通道交互，并设置 B 
 =[ b 
 
 1 , b 
 
 2 ,…, b 
 
 i 
 ,…, b 
 
 k 
 ],即： 
 
 
 U 
 
 
 l c 
 
 
 = 
 
 ∑ 
 
 i = 1 
 
 k 
 
 U 
 ⋅ b 
 
 i 
 
             
       
 ( 3 ) 
 
 
 式中： U 
 为通道描述符； U 
 
 lc 为局部信息； k 为相邻通道的数量； b 
 
 i 
 为第 i 个局部通道邻域的权重。 
 为获得全局通道信息并增强表示全局信息的能力，利用对角矩阵 D 
 来捕捉所有通道之间的依赖关系作为全局信息，设置 D 
 =[ d 
 
 1 , d 
 
 2 ,…, d 
 
 i 
 ,…, d 
 
 c 
 ],即： 
 
 
 U 
 
 
 g c 
 
 
 = 
 
 ∑ 
 
 i = 1 
 
 c 
 
 U 
 ⋅ d 
 
 i 
 
             
       
 ( 4 ) 
 
 
 式中： U 
 
 gc 为全局信息； c 为通道的数量； d 
 
 i 
 为第 i 个通道对应的对角线元素。 
 为促进全局和局部信息之间的有效交互，将对角矩阵获得的全局信息与带状矩阵获得的局部信息相结合，通过交叉相关操作在不同粒度上捕捉两者之间的相关性，形式化为： 
 
 M 
 = U 
 
 gc · U 
 
 
 
 
 
 
 
 l c 
 
 Τ 
 
 
 
 (5) 
 式中： M 
 为相关矩阵。 
 然后，为了准确分配特征权重并减少计算复杂性，采用一种自适应融合策略。从相关矩阵及其转置中提取行和列信息作为全局和局部信息的权重向量，通过可学习因子实现动态融合，即： 
 
 
 { 
 
 
 
 U 
 
 
 g c 
 
 w 
 
 = 
 
 ∑ 
 j 
 c 
 
 Μ 
 
 
 
 i , j 
 
 
 
 
 
 
 U 
 
 
 l c 
 
 w 
 
 = 
 
 ∑ 
 j 
 c 
 
 ( 
 U 
 
 
 l c 
 
 
 ⋅ U 
 
 
 g c 
 
 Τ 
 
 ) 
 
 
 i , j 
 
 
 
 
 
 
 W = σ [ σ ( θ ) × σ ( U 
 
 
 g c 
 
 Τ 
 
 ) ] + [ 1 - σ ( θ ) ] × 
 
 
 
 
     σ ( U 
 
 
 l c 
 
 w 
 
 ) 
 
 
 
             
       
 ( 6 ) 
 
 
 式中： U 
 
 
 
 
 
 
 
 g c 
 
 w 
 
 
 
 和 U 
 
 
 
 
 
 
 
 l c 
 
 w 
 
 
 
 分别为融合后的全局通道权重和局部通道权重； θ 为权重系数，是将相关矩阵输入到多层感知机 (Multilayer Perceptron, MLP)中，并通过激活函数得到的； σ 为Sigmoid激活函数，用于调整全局特征和局部特征的相对重要性； W 
 为最终的权重值； j =1,2,…, c 。 
 为避免局部和全局信息之间冗余的交叉相关操作，同时进一步促进两者之间的有效交互，有选择地强调信息丰富的特征，抑制不太有用的特征，从而实现对缺陷相关特征的更精确的权重分配。最后，获得的权重与输入特征图相乘： 
 
 F 
 
 * = W 
 
 × 
 F 
 (7) 
 式中： F 
 为输入特征图； F 
 
 * 为最终输出特征图。 
 2.4 改进RPN模块 
 RPN模块利用基础网络生成的卷积特征图作为输入，通过学习机制生成高质量的候选区域(region proposals),生成的候选区域随后被用作目标检测的建议框。轻量级通道优化器(Lightweight Channel Optimizer, LCO)通过简化传统的通道注意力机制，以更少的参数和更低的计算成本实现了相似或更优的性能。然而，基础模型Faster R-CNN中的RPN模块在不同尺度目标检测上表现不佳，尤其是在检测小目标时存在困难，这影响了前景和背景目标的分类，导致检测精度下降。 
 为此，本文设计了一种改进的RPN头部结构，在RPN模块头部中引入LCO模块，该设计使模型能够识别出在当前任务中具有更高重要性的通道，同时增强RPN对不同特征和尺度通道的选择性，从而提升整体性能。轻量级通道优化器如图4所示，图4中 α 为通道注意力与常规卷积的融合比例。 
 
 图4 轻量级通道优化器 
 首先，输入特征图 x ,对 x 引入自适应平均池化层，将每个通道的空间信息压缩为单一值，从而生成一个通道描述符向量，捕获每个通道的整体特征表示。再利用一系列卷积操作调整这些描述符，先将通道数减少到原来的1/16,再恢复至原始数量，捕捉通道间的关系并识别重要特征。再通过ReLU激活函数引入非线性，并使用Sigmoid函数将权重限制在[0,1]区间内，形成最终的通道注意力权重。 
 接下来，使用3×3卷积层进一步提取特征，并将通道注意力的结果 x 
 1 和常规卷积结果按照2∶8的比例融合(该比例通过实验结果确定)。融合后的结果经过ReLU函数激活后，分别送入分类分支和回归分支。分类分支和回归分支分别采用 1×1卷积核实现，前者输出每个锚点是前景还是背景的概率，后者则输出4个坐标偏移值( t 
 x 
 , t 
 y 
 , t 
 w 
 , t 
 h 
 )。其中 t 
 x 
 为锚点中心在竖直方向上的偏移量； t 
 y 
 为锚点中心在水平方向上的偏移量； t 
 w 
 为锚点宽度的缩放因子； t 
 h 
 为锚点高度的缩放因子，用于修正锚点位置，使之更接近真实目标框。 
 综上，本文模型通过在传统RPN头部中引入轻量级通道优化器，显著增强了模型对关键特征的关注度，从而提升了缺陷检测任务的整体性能。 
 2.5 损失函数 
 本文模型的损失函数由分类损失、定位损失及对比损失3部分组成。其中，分类损失采用二分类的交叉熵损失函数，定位损失采用Huber损失函数，对比损失采用对比损失函数，计算公式如下： 
 
 
 
 L 
 
 
 r e g 
 
 
 = { 
 
 
 
 
 0 . 5 x 
 
 2 
 
 
 
 | 
 x 
 | < 1 
 
 
 
 
 | 
 x 
 | - 0 . 5 
 
 
 | 
 x 
 | ≥ 1 
 
 
 
 
             
       
 ( 9 ) 
 
 
 
 
 L 
 
 
 cov 
 
 
 = 
 1 
 Q 
 
 
 
 ∑ 
 
 a = 1 
 
 Q 
 
 f 
 ( u 
 
 a 
 
 ) ⋅ L 
 
 
 Ζ 
 
 a 
 
 
 
             
       
 ( 1 0 ) 
 
 
 
 
 
 
 L 
 
 
 Ζ 
 
 a 
 
 
 
 = - 
 1 
 
 Ν 
 
 
 y 
 
 a 
 
 
 
 - 1 
 
 
 
 
 ∑ 
 
 a = 1 
 
 Q 
 
 Ι 
 { y 
 
 a 
 
 = y 
 
 b 
 
 } ⋅ 
 
 
 
 
     
 log 
 [ 
 
 
 
 exp ( 
 
 z 
 
 a 
 
 
 ˜ 
 
 ⋅ 
 
 z 
 
 b 
 
 
 ˜ 
 
 / τ ) 
 
 
 
 
 ∑ 
 
 m = 1 , m ≠ a 
 
 Q 
 
 e 
 x p ( 
 
 z 
 
 a 
 
 
 ˜ 
 
 ⋅ 
 
 z 
 
 m 
 
 
 ˜ 
 
 / τ ) 
 
 
 
 ]             
       
 ( 1 1 ) 
 
 
 
 
 式中： p 
 a 
 为预测为目标的概率； p 
 * 
 a 
 为真实目标的概率； x 为预测值与真实值之间的差异(即残差); 
 
 
 
 
 z 
 
 a 
 
 
 ˜ 
 
 
 
 、 
 
 
 
 
 z 
 
 b 
 
 
 ˜ 
 
 
 
 和 
 
 
 
 
 z 
 
 m 
 
 
 ˜ 
 
 
 
 分别为样本 a 、 b 和 m 的归一化嵌入向量； u 
 a 
 为匹配的真实边界框的IoU分数； y 
 a 
 为真实标签； y 
 b 
 为预测标签； N 
 ya 
 为具有与 y 
 a 
 相同标签的提案数量； τ 为InfoNCE(Information Noise Contrastive Estimation)中的超参数 
 [26] 
 ,默认 τ =0.2; f ( u 
 a 
 )为基于IoU(Intersection over Union)分数的加权函数； I 
 为单位矩阵； Q 为样本的数量； L 
 cls 为分类损失； L 
 reg 为定位损失； L 
 cov 为对比损失。 
 在微调阶段，当模型应用于新数据时，通过多任务学习的方式将对比损失集成到主要的BP-DFO Faster R-CNN 损失中，而不破坏训练的稳定性计算方式，则总损失 L 为： 
 
 L = L 
 cls + L 
 reg + L 
 cov (12) 
 图5所示为模型在不同训练样本规模下的损失值(Loss)变化曲线。从图5中可以看出，模型的损失值在训练过程中持续下降，并最终趋于稳定，表明模型逐步收敛，检测性能不断提升。 
 通过比较不同样本数量下的损失值变化曲线，可以看出，随着训练样本数量的增加，模型的稳定性显著提高。 
 
 图5 损失值(Loss)变化曲线 
 3 实验 
 3.1 数据集和实验环境 
 3.1.1 数据集及数据处理 
 本文在实验过程使用了3个公开的缺陷数据集，分别是NEU-DET 
 [27] 
 、PCB 
 [28] 
 、GC10-DET 
 [29] 
 。其中，NEU-DET数据集收集了热轧钢带的6种典型表面缺陷，分别为龟裂、夹杂物、斑块、凹坑表面、卷积鳞片和划痕。PCB数据集包含6种常见缺陷，分别是漏孔、鼠咬、开路、短路、假铜和毛刺。GC10-DET数据集是在真实工业中收集的表面缺陷数据集，包含10种类型的表面缺陷，分别为焊缝、冲孔、轧坑、水斑、新月形缝隙、油斑、夹杂物、丝斑、腰部折痕及折痕。 
 按照小样本学习任务的标准定义，小样本数据集被构建为 N -way K -shot的任务。其中， N 为缺陷类别的总数， K 为每个类别中所含的样本数量。 N -way是在每次任务中涉及的类别数量； K -shot是每个类别中提供的样本数量。这种设置模拟了现实世界中常见的低资源场景，即只有少量标注数据可用于训练模型。为了评估模型在小样本条件下的缺陷检测性能，对每个数据集进行了特定的划分。将数据集分为两个部分：基础类别 D 
 base 和小样本类别 D 
 novel 。对于类别 D 
 novel ,限制其训练样本数量为 K , K ∈{1,3,5,10},以此来模拟小样本的学习情境。详细的划分方案如表1～表3所示，其中 K 数量的样本属于 D 
 novel ,而剩余的样本则归入 D 
 base 。在测试阶段，所有数据集统一使用默认的测试集配置进行评估。 
 
 表 1 NEU-DET数据集划分 
 
 
 
 
 
 
 序号 
 缺陷类别 
 标签 
 训练样本数 
 测试样本数 
 
 
 1 
 龟裂 
 crazing 
 554 
 135 
 
 
 2 
 夹杂物 
 inclusion 
 767 
 140 
 
 
 3 
 斑块 
 patches 
 741 
 244 
 
 
 4 
 凹坑表面 
 pitted_surface 
 K 
 87 
 
 
 5 
 卷积鳞片 
 rolled-in_scale 
 K 
 131 
 
 
 6 
 划痕 
 scratches 
 K 
 115 
 
 
 
 
 
 表 2 PCB数据集划分 
 
 
 
 
 
 
 序号 
 缺陷类别 
 标签 
 训练样本数 
 测试样本数 
 
 
 1 
 漏孔 
 missing_hole 
 406 
 91 
 
 
 2 
 鼠咬 
 mouse_bite 
 411 
 81 
 
 
 3 
 开路 
 open_circuit 
 404 
 78 
 
 
 4 
 短路 
 short 
 K 
 125 
 
 
 5 
 假铜 
 spurious_copper 
 K 
 116 
 
 
 6 
 毛刺 
 spur 
 K 
 106 
 
 
 
 
 
 表 3 GC 10- DET数据集划分 
 
 
 
 
 
 
 序号 
 缺陷类别 
 标签 
 训练样本数 
 测试样本数 
 
 
 1 
 焊缝 
 Welding_line 
 K 
 370 
 
 
 2 
 冲孔 
 Punching 
 246 
 293 
 
 
 3 
 轧坑 
 Rolled_pit 
 K 
 29 
 
 
 4 
 水斑 
 Water_spot 
 K 
 164 
 
 
 5 
 新月形缝隙 
 Crescent_gap 
 183 
 179 
 
 
 6 
 油斑 
 Oil_spot 
 476 
 123 
 
 
 7 
 夹杂物 
 Inclusion 
 261 
 111 
 
 
 8 
 丝斑 
 Silk_spot 
 K 
 391 
 
 
 9 
 腰部折痕 
 Waist_folding 
 K 
 71 
 
 
 10 
 折痕 
 Crease 
 46 
 30 
 
 
 
 
 3.1.2 实验环境 
 实验环境的具体配置如表4所示。 
 
 表 4 实验环境具体配置 
 
 
 
 
 
 
 名称 
 型号/版本 
 
 
 操作系统 
 Ubuntu 22.04.4 LTS 
 
 
 CPU 
 Intel(R)Xeon(R)Platinum 8163 
 
 
 GPU 
 NVIDIA GeForce RTX 3090 
 
 
 内存 
 44 GB 
 
 
 Pytorch 
 1.8.0 
 
 
 Python 
 3.8 
 
 
 CUDA 
 11.1 
 
 
 
 
 3.2 模型的训练 
 3.2.1 训练流程 
 本文的模型通过两阶段微调的方式进行训练。第一阶段，在 D 
 Base 类别的数据集上充分训练获得基模型；第二阶段，从 D 
 Base 类和 D 
 Novel 类中均匀采样少量数据对基模型进行微调，以解决 D 
 Novel 类别样本稀缺的学习问题。 
 本文的训练参数设置为：优化器采用带有动量的随机梯度下降算法(Stochastic Gradient Descent, SGD);动量系数设定为0.9;基类训练的学习率(Learning-rate)为0.000 1;新类微调的学习率为0.001;权重衰减(Weight decay)系数为0.000 1;最小批量(Batch size)大小设为8。 
 3.2.2 训练设定 
 把测试集分为4类：TP(True Positive)表示预测值与真实值一样，预测值为正样本，记为 Q 
 TP ;TN(True Negative)表示预测值与真实值一样，预测值为负样本，记为 Q 
 TN ;FP(False Positive)表示预测值与真实值不一样，预测值为正样本，记为 Q 
 FP ;FN(False Negative)表示预测值与真实值不一样，预测值为负样本，记为 Q 
 FN 。交并比(Intersection over Union, IoU)是用来衡量预测框和真实框之间重叠程度的指标，定义为： 
 
 
 R 
 
 
 Ι o U 
 
 
 = 
 
 A 
 ∩ 
 B 
 
 
 
 A 
 ∪ 
 B 
 
 
 
             
       
 ( 1 3 ) 
 
 
 式中： A 为网络给出的边框； B 为实际边框； R 
 IoU 为交并比， R 
 IoU ∈[0,1],值越大表示预测框与真实框越接近。 
 为了评价模型的性能，模型的评价指标为精度 P 、召回率 R 和平均精度(AP50)。计算公式为： 
 
 
 { 
 
 
 
 Ρ = Q 
 
 
 Τ Ρ 
 
 
 / ( Q 
 
 
 Τ Ρ 
 
 
 + Q 
 
 
 F Ρ 
 
 
 ) 
 
 
 
 
 R = Q 
 
 
 Τ Ρ 
 
 
 / ( Q 
 
 
 Τ Ρ 
 
 
 + Q 
 
 
 F Ν 
 
 
 ) 
 
 
 
             
       
 ( 1 4 ) 
 
 
 
 
 Ρ 
 
 
 A Ρ 5 0 
 
 
 = 
 
 
 
 ∑ 
 
 k = 1 
 
 e 
 
 Ρ 
 × R 
 
 E 
 
             
       
 ( 1 5 ) 
 
 
 式中： P 为精度，是正确检测到的样本占所有预测为正样本的比例； R 为召回率，是正确识别出的物体占总物数体的比例； P 
 AP50 为交并比 R 
 IoU =0.5条件下单个类别的平均精度(AP50); e 为不同阈值下的精度和召回率对的数量； E 为缺陷类别数。 
 3.3 消融实验 
 为系统地评价各个改进点对以FSCE 
 [18] 
 为基线模型的具体贡献，在NEU-DET数据集上，实施缺陷检测任务的消融实验。 
 每次实验只引入一个改进点，其余部分维持原样，最终的结果由表5所示。 
 
 表 5 消融实验结果 
 
 
 % 
 
 
 
 模型 
 5-way 1-shot 
 5-way 3-shot 
 5-way 5-shot 
 5-way 10-shot 
 
 
 召回率 
 AP50 
 召回率 
 AP50 
 召回率 
 AP50 
 召回率 
 AP50 
 
 
 FSCE 
 22.5 
 9.7 
 49.6 
 28.4 
 52.3 
 29.4 
 67.0 
 45.8 
 
 
 FSCE+BFP 
 19.2 
 8.9 
 53.4 
 29.4 
 56.7 
 33.9 
 66.2 
 43.6 
 
 
 FSCE+BFP+DFOA 
 26.2 
 12.2 
 49.7 
 29.3 
 48.8 
 32.5 
 65.9 
 47.2 
 
 
 FSCE+BFP+DFOA+LCO 
 27.3 
 13.3 
 57.9 
 34.6 
 53.2 
 31.6 
 73.0 
 50.2 
 
 
 
 
 根据实验结果显示，在基线模型中加入BFP后，在5-way 3-shot和5-way 5-shot训练过程中，相较于基线模型FSCE,其AP50分别提高了1.0 %和4.5 %,召回率分别提高了3.8 %和4.4 %。这表明BFP有效地缓解了FPN中特征不平衡的问题。在基线模型中加入BFP和DFOA后，模型在5-way 1-shot、5-way 3-shot和5-way 5-shot训练过程中，AP50分别提高了2.5 %、0.9 %和3.1 %。AP50的提升说明DFOA实现了更精确的缺陷相关特征的权重分配。在模型中加入所有的改进点后，模型在5-way 1-shot、5-way 3-shot及5-way 10-shot训练过程中，AP50和召回率均达到了最优水平。与基线模型相比，所有类别的训练均有所提升，AP50分别提高了3.6 %、6.2 %、2.2 %和4.4 %,召回率分别提高了4.8 %、8.3 %、0.9 %和6.0 %。综上所述，本文提出的模型在AP50和召回率两个评价指标上表现出色，有效地提高了缺陷检测任务的准确性。 
 3.4 对比实验 
 为验证本文模型的有效性，在NEU-DET、PCB、GC10-DET 3个数据集上与其他模型进行对比，选取的对比实验都是基于ResNet-101为骨干网络的Faster R-CNN模型进行检测工作，并采用相同的实验环境，保证了对比实验的公平性，结果如表6～表8所示。 
 由表6可知，在NEU-DET数据集上的实验结果表明，本文模型在各个类别的检测性能均优于其他模型。其中，在5-way 1-shot和5-way 3-shot等极端的条件下，本文模型表现出显著的优势。由于训练样本有限，模型难以学习到多样化的特征，在处理未见过的缺陷实例时表现欠佳。随着训练样本增加，模型接触到更广泛的数据分布，可更好地理解缺陷的多种形态，从而在适应新情况和提高预测精度方面表现更出色。 
 
 表 6 NEU-DET缺陷数据集的对比实验 
 
 
 % 
 
 
 
 模型 
 5-way 1-shot 
 5-way 3-shot 
 5-way 5-shot 
 5-way 10-shot 
 
 
 召回率 
 AP50 
 召回率 
 AP50 
 召回率 
 AP50 
 召回率 
 AP50 
 
 
 TFA 
 19.0 
 5.1 
 22.1 
 6.3 
 28.1 
 6.3 
 36.6 
 11.8 
 
 
 MPSR 
 10.9 
 6.8 
 29.7 
 20.4 
 37.7 
 27.6 
 44.9 
 39.8 
 
 
 Meta R-CNN 
 14.3 
 6.3 
 34.0 
 10.3 
 38.6 
 10.1 
 39.2 
 15.6 
 
 
 Fsdetview 
 7.8 
 7.3 
 16.8 
 12.8 
 17.1 
 10.6 
 20.2 
 13.7 
 
 
 本文模型 
 27.3 
 13.3 
 57.9 
 34.6 
 53.2 
 31.0 
 73.0 
 50.2 
 
 
 
 
 
 表 7 PCB缺陷数据集的对比实验 
 
 
 % 
 
 
 
 模型 
 5-way 1-shot 
 5-way 3-shot 
 5-way 5-shot 
 5-way 10-shot 
 
 
 召回率 
 AP50 
 召回率 
 AP50 
 召回率 
 AP50 
 召回率 
 AP50 
 
 
 TFA 
 9.8 
 7.4 
 25.9 
 14.6 
 30.2 
 16.4 
 39.4 
 21.5 
 
 
 MPSR 
 1.3 
 3.0 
 11.8 
 11.1 
 19.2 
 17.1 
 33.1 
 30.9 
 
 
 Meta R-CNN 
 3.0 
 0.2 
 19.6 
 8.7 
 21.2 
 8.3 
 21.7 
 13.2 
 
 
 Fsdetview 
 3.0 
 1.0 
 13.4 
 8.4 
 17.0 
 5.3 
 18.4 
 6.7 
 
 
 本文模型 
 1.2 
 0.6 
 26.8 
 21.8 
 25.9 
 22.1 
 46.1 
 35.5 
 
 
 
 
 
 表 8 GC 10- DET数据集的对比实验 
 
 
 % 
 
 
 
 模型 
 5-way 1-shot 
 5-way 3-shot 
 5-way 5-shot 
 5-way 10-shot 
 
 
 召回率 
 AP50 
 召回率 
 AP50 
 召回率 
 AP50 
 召回率 
 AP50 
 
 
 TFA 
 9.8 
 3.6 
 21.0 
 4.8 
 22.2 
 5.0 
 22.9 
 6.4 
 
 
 MPSR 
 16.7 
 8.8 
 28.0 
 16.5 
 28.1 
 15.8 
 42.8 
 30.0 
 
 
 Meta R-CNN 
 5.9 
 0.6 
 13.6 
 2.3 
 20.9 
 7.3 
 24.5 
 9.3 
 
 
 Fsdetview 
 1.3 
 2.2 
 8.0 
 7.1 
 11.2 
 8.2 
 23.8 
 14.7 
 
 
 本文模型 
 18.5 
 8.8 
 36.2 
 19.6 
 39.4 
 21.8 
 49.4 
 31.5 
 
 
 
 
 由表7可知，通过PCB缺陷数据集上的实验结果表明，本文模型在5-way 1-shot 训练样本下的AP50表现不如TFA、MPSR、Meta R-CNN和Fsdetview 
 [30] 
 。然而，随着样本量的增加，模型的泛化能力显著增强，在5-way 10-shot训练条件下，本文模型AP50和召回率均明显优于其他模型。具体而言，本文模型的AP50比TFA高出14.0 %、比MPSR高出4.6 %、比Meta R-CNN高出22.3 %、比Fsdetview高出28.8 %;同时，本文模型的召回率比TFA高出6.7 %、比MPSR高出13.0 %、比Meta R-CNN 
 [31] 
 高出24.4 %、比Fsdetview高出27.7 %。这表明，本文模型在小样本缺陷检测问题上具有更好的适应性。本文所提出的动态特征优化架构和轻量级通道优化器，使得模型能够智能地调整对缺陷信息的权重分配，并增强其在新场景中的适应性，即使在数据稀缺的情况下也能保持较高的准确性。 
 由表8可知，在GC10-DET数据集上，本文模型AP50和召回率均优于其他模型；因此，本文所提的方法是一种有效的解决方案，能够一定程度上克服样本量不足的问题，增强模型在数据集上的学习效率和泛化能力。通过这种方法，即使是在数据有限的情况下，模型也能够更好地捕捉缺陷特征、合理分配特征的权重、增强模型对不同特征和尺度通道的选择性，从而提高其整体表现和适应新场景的能力。 
 3.5 模型的检测效率 
 为验证所提模型的实时检测性能，检测了该模型在NEU-DET数据集上的推理速度，结果如表9所示。 
 
 表 9 模型的检测效率 
 
 
 
 
 
 
 模型 
 推理速度/(s·f -1 ) 
 
 
 TFA 
 0.061 
 
 
 MPSR 
 0.067 
 
 
 Meta R-CNN 
 0.069 
 
 
 Fsdetview 
 0.073 
 
 
 本文模型 
 0.063 
 
 
 
 
 由表9可知，在推理速度上，本文提出的模型在所有对比方法中取得了较快的速度，总体推理速度差异较小，可以满足工业场景中实时性检测的性能要求。 
 3.6 模型检测效果可视化分析 
 为验证本文模型在真实缺陷图像上的检测效果，在3个数据集上进行可视化实验，结果如图6所示。 
 
 图6 模型检测效果可视化分析 
 图6所示为本文模型在3个缺陷数据集上，对不同的缺陷类型的检测效果。图6中标示了每个检测到的缺陷的边界框及其对应的置信度分数，直观地反映出模型的检测精度。由可视化结果可知，检测到的缺陷图的置信度分数均在0.8以上，说明模型对这些缺陷的识别较为准确。结果表明，本文模型能够有效识别并定位各类缺陷，其检测结果具有高度的精确性。 
 3.7 模型的注意力机制特征热图可视化分析 
 为了更加全面地展示所提出方法在特征图上的特征捕获能力，对模型中的关键特征图进行了细致的可视化分析，结果如图7所示。 
 
 图7 模型的注意力机制特征热图可视化分析 
 通过对比原始图像、骨干网络处理后的特征图以及加入BFP和DFOA后的特征图，可以清晰地看到模型如何逐步增强对缺陷区域的识别能力，直观地说明了如何实现全局上下文与局部特征的高效融合，最终实现准确的预测结果。 
 4 结语 
 针对缺陷检测中的具体问题，提出BP-DFO Faster R-CNN缺陷检测模型，用于小样本学习的表面缺陷检测。针对提取共享特征不平衡问题，在目标金字塔后引入平衡金字塔；针对特征通道权重分配不精确问题，在平衡金字塔后加入动态特征优化架构。该模型不仅全面考虑了全局上下文信息，还有效融合了局部细节，从而克服了传统通道注意力机制中因忽视局部信息导致的特征权重分配不精确问题；针对RPN模块在不同尺度目标检测上表现不佳的问题，通过改进RPN模块，在RPN头部引入轻量级通道优化器，增强了RPN对不同特征和尺度通道的选择能力，从而优化了检测任务性能。最后，利用缺陷数据集NEU-DET、PCB、GC10-DET对模型进行验证，实验结果表明，本文提出的模型具有较好的检测效果和泛化能力，能够满足工业产品表面缺陷的小样本标缺陷检测要求。 
 
 
 参考文献 
 
 
 
 [1] 杨泽青，张明轩，陈英姝，等.基于机器视觉的表面缺陷检测方法研究进展[J].现代制造工程，2023(4):143-156. 
 
 
 
 
 [2] 史燕燕，史殿习，乔子腾，等.小样本目标检测研究综述[J].计算机学报，2023,46(8):1753-1780. 
 
 
 
 
 [3] 赵凯琳，靳小龙，王元卓.小样本学习研究综述[J].软件学报，2020,32(2):349-369. 
 
 
 
 
 [4] KÖHLER M,EISENBACH M,GROSS H M.Few-shot object detection:a comprehensive survey[J].IEEE Transactions on Neural Networks and Learning Systems,2023,35(9):11958-11978. 
 
 
 
 
 [5] REN S Q,HE K M,GIRSHICK R,et al.Faster R-CNN:towards real-time object detection with region proposal networks[J].IEEE Transactions on Pattern Analysis and Machine Intelligence,2016,39(6):1137-1149. 
 
 
 
 
 [6] LIU W,ANGUELOV D,ERHAN D,et al.SSD:Single Shot multibox Detector[C]//Computer Vision-ECCV 2016:14 th European Conference.Amsterdam:Springer International Publishing,2016:21-37. 
 
 
 
 
 [7] CHEN H,WANG Y,WANG G,et al.LSTD:a low-shot transfer detector for object detection[C]//Proceedings of the AAAI conference on artificial intelligence.[S.l.]:AAAI Press,2018,32:2836-2843. 
 
 
 
 
 [8] ZHANG G,CUI K,WU R,et al.PNPDet:efficient few-shot detection without forgetting via plug-and-play sub-networks[C]//CVF Winter Conference on Applications of Computer Vision.[S.l.]:IEEE,2021:3823-3832. 
 
 
 
 
 [9] YAN X,CHEN Z,XU A,et al.Meta R-CNN:towards general solver for instance-level low-shot learning[C]//2019 IEEE/CVF International Conference on Computer Vision.Seoul:IEEE,2019:9576-9585. 
 
 
 
 
 [10] WU A,HAN Y,ZHU L,et al.Universal-prototype enhancing for few-shot object detection[C]//2021 IEEE/CVF International Conference on Computer Vision.[S.l.]:IEEE,2021:9567-9576. 
 
 
 
 
 [11] AZEEM A,LI Z,SIDDIQUE A,et al.Unified multimodal fusion transformer for few shot object detection for remote sensing images[J].Information Fusion,2024,111:102508. 
 
 
 
 
 [12] SUN E,ZHOU D,TIAN Y,et al.Transformer-based few-shot object detection in traffic scenarios[J].Applied Intelligence,2024,54(1):947-958. 
 
 
 
 
 [13] LIN T Y,DOLLÁR P,GIRSHICK R,et al.Feature pyramid networks for object detection[C]//2017 IEEE/CVF conference on Computer Vision and Pattern Recognition.Honolulu:IEEE,2017:936-944. 
 
 
 
 
 [14] LIU S,QI L,QIN H,et al.Path aggregation network for instance segmentation[C]//CVF conference on Computer Vision and Pattern Recognition.Salt City:IEEE,2018:8759-8768. 
 
 
 
 
 [15] GHIAISG,LIN T Y,LE Q V.NAS-FPN:learning scalable feature pyramid architecture for object detection[C]//2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition.[S.l.]:IEEE,2019:7036-7045. 
 
 
 
 
 [16] WANG H,LI Y,WANG S.CRPN:distinguish novel categories via class-relevant region proposal network for few-shot object detection[C]//ICASSP 2022-2022 IEEE International Conference on Acoustics,Speech and Signal Processing (ICASSP).Singapore:IEEE,2022:2230-2234. 
 
 
 
 
 [17] 宋雨，李敏，何玉杰，等.一种新的强分辨性零样本目标检测方法[J].计算机应用研究，2022,39(11):3475-3480,3515. 
 
 
 
 
 [18] 潘雪玲，李国和，郑艺峰.面向深度网络的小样本学习综述[J].计算机应用研究，2023,40(10):2881-2888,2895. 
 
 
 
 
 [19] SUN B,LI B,CAI S,et al.FSCE:few-shot object detection via contrastive proposal encoding[C]//2021 IEEE/CVF Conference on Computer Vision and Pattern Recogni-tion.Nashville:IEEE,2021:7352-7362. 
 
 
 
 
 [20] WANG X,HUANG T E,DARRELL T,et al.Frustratingly simple few-shot object detection[J].arXiv preprint arXiv:2003.06957,2020. 
 
 
 
 
 [21] WU J X,LIU S T,HUANG I,et al.Multi-scale positive sample refinement for few-shot object detection[J].arXiv preprint arXiv,2007.09384,2020. 
 
 
 
 
 [22] HAN J,REN Y,DING J,et al.Few-shot object detection via variational feature aggregation[C]//Proceedings of the AAAI Conference on Artificial Intelligence.Washington:AAAI,2023,37(1):755-763. 
 
 
 
 
 [23] XIN Z M,WU T X,CHEN S M,et al.ECEA:Extensible Co-existing Attention for few-shot object detection[J].IEEE Transactions on Image Processing,2024,33:5564-5576. 
 
 
 
 
 [24] HU H,BAI S,LI A,et al.Dense relation distillation with context-aware aggregation for few-shot object detection[C]//2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition.Nashville:IEEE,2021:10180-10189. 
 
 
 
 
 [25] PANG J,CHEN K,SHI J,et al.Libra R-CNN:towards balanced learning for object detection[C]//2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition.Long beach:IEEE,2019:821-830. 
 
 
 
 
 [26] OORD A,LI Y,VINYALS O.Representation learning with contrastive predictive coding[J].arXiv preprint arXiv,1807.03748,2018. 
 
 
 
 
 [27] BAO Y Q,SONG K C,LIU J,et al.Triplet-graph reasoning network for few-shot metal generic surface defect segmentation[J].IEEE Transactions on Instrumentation and Measuremente,2021,70:1-11. 
 
 
 
 
 [28] HUANG W,WEI P A.A PCB dataset for defects detection and classification[J].Arxiv preprint arxiv,1901.08204,2018. 
 
 
 
 
 [29] LV X,DUAN F,JIANG J,et al.Deep metallic surface defect detection:the new benchmark and detection network[J].Sensors,2020,20(6):1562. 
 
 
 
 
 [30] FAN Q,ZHUO W,TANG C K,et al.Few-shot object detection with attention-RPN and multi-relation detector[C]//2020 IEEE/CVF conference on computer vision and pattern recogni-tion.Seattle:IEEE,2020:4012-4021. 
 
 
 
 
 [31] YAN X,CHEN Z,XU A,et al.Meta R-CNN:towards general solver for instance-level low-shot learning[C]//2019 IEEE/CVF International Conference on Computer Vision.Seoul:IEEE,2019:9576-9585. 
 
 
 
 
 
 Industrial product surface defect detection model based on BP-DFO Faster R-CNN for few-shot 
 
 
 
 HE Yongjiao 1,2 
 
 WANG Lin 2 
 
 ZHANG Xiaoshuang 1,2 
 
 LI Gexian 1,2 
 
 DU Yang 1,2 
 
 
 
 
 ( 1.School of Data Science and Information Engineering, Guizhou Minzu University,Guiyang 550025,China 
 2.Key Laboratory of Pattern Recognition and Intelligent System, Guizhou Minzu University,Guiyang 550025,China )
 
 
 Abstract: In modern industrial production, object defect detection faced numerous challenges, such as imbalanced shared feature extraction, inaccurate channel weight assignment, and low detection accuracy. To address these issues, a novel defect detection model BP-DFO Faster R-CNN was proposed. The model introduced a balanced feature pyramid mechanism after the feature pyramid network and incorporated a dynamic feature optimization architecture architecture. This design not only alleviated the imbalance in shared features but also enabled effective fusion of global contextual information and local detailed features, thereby overcoming the inaccurate feature weighting caused by traditional channel attention mechanisms that neglected local details. Furthermore, the Region Proposal Network(RPN) was improved by integrating a lightweight channel optimizer into its head, which significantly enhanced the RPN′s ability to select features across different channels and scales, thus optimizing performance in defect detection tasks. Extensive experiments were conducted on the NEU-DET,PCB,and GC10-DET defect datasets.Under the 5-way 5-shot training strategy, the model achieved mean average precisions of 31.0 %,22.1 %,and 21.8 %,respectively. Under the 5-way 10-shot setting, it achieved 50.2 %,35.5 %,and 31.5 %,outperforming all compared models. 
 
 Keywords: 
 industrial products 
 surface defect detection 
 balanced pyramid scheme 
 Faster R-CNN 
 dynamic feature optimization 
 few-shot 
 
 
 基金: 
 国家自然科学基金项目（62276103） 
 贵州省科技计划项目（黔科合基础-ZK[2022]一般195,黔科合平台人才-ZCKJ[2021]007） 
 贵州省青年科技人才成长项目（黔教合KY字[2021] 104） 
 贵州省模式识别与智能系统重点实验室开放课题项目（GZMUKL[2022] KF01,GZMUKL[2022]KF05） 
 贵州民族大学基金科研项目（GZMUZK[2023]YB14,黔教技[2024]063号） 
 
 作者简介: 贺永姣，硕士研究生，主要研究方向为工业图像缺陷检测。
*王林，博士，教授，硕导，主要研究方向为图像处理与机器视觉。wanglin@gzmu.edu.cn
章晓爽，硕士研究生，主要研究方向为面部表情识别。
黎格献，硕士研究生，主要研究方向为小样本图像分类。
杜阳，硕士研究生，主要研究方向为工业缺陷检测。