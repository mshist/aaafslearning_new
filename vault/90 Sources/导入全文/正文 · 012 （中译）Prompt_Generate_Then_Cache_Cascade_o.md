---
type: source
title: "全文：（中译）Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译"
paper: "[[012 （中译）Prompt_Generate_Then_Cache_Cascade_o]]"
source_file: "科研/第一周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译.pdf"
chars: 33396
created: 2026-11-29
---

# 全文：（中译）Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译

> [!warning] 自动抽取
> 由 `tools/ingest_batch.py` 从原件抽取，未校对；公式、表格、图注可能丢失或错位。原件：`科研/第一周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译.pdf`

## [第 1 页]

2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
提示，生成，然后缓存:基础级联模型使强大的少
量学习者
张仁瑞* 2,3，胡翔飞* 3，李伯豪3，黄思远3，邓汉秋3，乔宇3，
高鹏†1,3，李宏生2,4
1中国科学院深圳先进技术研究院2CUHK MMLab 3 InnoHK旗下上海人工智能实验室4CPII
{zhangrenrui, huxiangfei, gaopeng}@pjlab.org.cn hsli@ee.cuhk.
edu.hk
摘要
低数据状态下的视觉识别需要深度神经网络从有限
的训练样本中学习广义表示。近年来，基于clip的方法
得益于对比语言-图像预训练，显示出了良好的少镜头
性能。然后，我们提出疑问，是否可以将更多样化的预
训练知识级联以进一步帮助少镜头表示学习。在本文
中，我们提出了CaFo，这是一种基础级联模型，它结合
了各种预训练范式的不同先验知识，以实现更好的
少量学习。我们的CaFo结合了CLIP的语言对比知识、
DINO的视觉对比知识、DALL-E的视觉生成知识和
GPT-3的语言生成知识。具体来说，CaFo的工作方式
是“提示，生成，然后缓存”。首先，我们利用GPT-3生成
文本输入，以提示具有丰富下游语言语义的CLIP。然
后，我们通过DALL-E生成合成图像，在不需要任何人
力的情况下扩展少量的训练数据。最后，我们引入了
一个可学习的缓存模型来自适应混合CLIP和DINO
的预测结果。通过这种协作，CaFo可以充分释放不同
预训练方法的潜力，并将它们统一起来，进行最先进
的少镜头分类。代码可从https://github.com/ZrrSkywalk
er/CaFo获得。
1. 简介
卷积神经网络[44]和变压器[68]在具有丰富数据
集[15]的广泛视觉任务上取得了巨大成功。相反，
对于一些数据不足和资源有限的场景，few-shot学习
[63,70]也成为研究热点，其中net-
* Equal contribution. †Corresponding author
图1。CaFo的级联范式。我们自适应地整合了来自四种预训练方法的
知识，并实现了强大的少射学习者。
作品被限制从有限的带有注释的图像中学习。在这
一领域已经提出了许多先前的工作，通过元学习[20,
71]、度量学习[74]和数据增强[31,73]来增强模型的
泛化能力。近年来，大规模语言图像对预训练的
CLIP[57]在开放词汇视觉识别中表现出良好的零迁
移能力。后续的CoOp[83]、CLIP-Adapter[24]和Tip-
Adapter[76]进一步对其进行了扩展，实现了少射分
类，并在各种下游数据集上取得了优异的性能。这
表明，即使少拍训练数据不足，大规模预训练也赋
予了网络较强的表示能力，这对下游域的少拍学习
非常有利。既然除了CLIP之外，还存在着各种各样
的自我监督范式，我们是否可以自适应地整合他们
的预习知识，并使他们更好地协作
limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
Authorized licensed use 
15211
979-8-3503-0129-8/23/$31. 00 ©2023 IEEE 
DOI 10.1109/CVPR52729.2023.01460
2023 IEEE/CVF计算机视觉与模式识别大会(CVPR) | 979-8-3503-0129-8/23/$31.00©2023 IEEE | DOI: 10.1109/CVPR52729.2023.01460

## [第 2 页]

Few-shot学习器?
为了解决这个问题，我们提出了CaFo，这是一个层
叠的基础模型，将来自多个预训练范例的知识与“提示，
生成，然后缓存”管道混合在一起。如图1所示，我们整
合了CLIP[57]、DINO[7]、DALL-E[58] 和GPT-3[4]，为
CaFo提供了四种类型的先验知识。其中，对CLIP[57]进
行预训练，在每个图像及其描述文本的嵌入空间中产生
配对特征。在不同范畴语义文本的引导下，CLIP[57]在语
言对比知识的辅助下可以很好地对图像进行分类。DINO
采用对比自监督学习[7]来匹配同一图像的两个变换之间
的表示，擅长利用视觉对比知识来区分不同的图像。与
CLIP[57]类似，DALL-E[58]也通过图像-文本对进行预训
练，但学习基于给定的文本标记来预测编码的图像标记。
在输入文本的条件下，DALL-E[58]可以利用视觉生成知
识以零拍摄的方式创建高质量的合成图像。GPT-3[4]经
过大规模语言语料库的预训练，以少量手写模板作为输
入，自回归生成类人文本，其中包含丰富的语言生成知
识。因此，这四种模型都有各自不同的预训练目标，可
以提供互补的知识来辅助少数镜头的视觉识别。
具体来说，我们分三步串联它们。: 1)提示。我们采
用GPT-3[4]基于几个手写模板为CLIP生成文本提示。这
些具有丰富语言知识的提示被输入到CLIP的文本编码器
中。2)生成。我们采用DALL-E[58]基于特定领域的文本
生成不同类别的额外训练图像，扩大了少量的训练数据，
但不需要额外的人力进行收集和标注。3)缓存(Cache)。
我们利用缓存模型自适应地结合CLIP[57]和DINO[7]的预
测。参考Tip-Adapter[76]，我们为两个预训练模型分别构
建了两种键的缓存模型。以零射击CLIP作为分布基线，
我们自适应地将两个缓存键的预测集成为最终输出。通
过扩展训练数据对轻量级缓存模型进行微调，CaFo可以
学习融合不同的先验知识，并利用它们的互补特性进行
更好的少镜头视觉识别。
我们的主要贡献总结如下:
•我们建议CaFo结合从各种预训练范式中学习到的先
验知识，以获得更好的少次学习。 
•通过CLIP、DINO、GPT-3和DALL-E的协作，CaFo
利用了更多
的语义提示，丰富了有限的少量训练数据，并通过
缓存模型自适应地集成了各种预测。 
•我们在11个数据集上进行了彻底的实验，用于少射
分类，其中CaFo在不使用额外注释数据的情况下达
到了最先进的水平。
2. 相关工作
视觉模型的预训练。随着深度学习模型的突破[18,35,48]，
大多数现代视觉模型都是基于ImageNet[15]上的预训练和
下游任务[34]上的微调的范式。预训练模型对各种下游任
务表现出了很好的适应性，如物体检测[46]、语义分割[9]
和3D识别[8,22,23,29,77,80,81]。为了克服标注的约束来
提高表征能力，使用大规模未标记数据集[42]的自监督预
训练引起了广泛关注。自监督学习是通过托辞任务进行
初始化的，例如图像从损坏中恢复[25,32,55,69]、伪标签
[17,53]和聚类[5]。最近，对比学习(通过对比正对和负对
来学习表征)在不同的视觉表征学习中得到了很好的研究
[7,10,11,28,33,67]。此外，语言监督视觉预训练作为一种
更接近自然视觉理解的新范式出现[2,51,59,62]，其中
CLIP[57]通过对图像-文本对的对比预训练获得了强大的
零射击可移植性。此外，视觉语言预训练还可以促进从
文本生成零镜头图像。开放生成模型，如DALL-E[58]和
CogView[16]，在大规模图像-文本对上进行预训练，能够
根据给定的文本生成内容多样的图像。在本文中，CaFo
级联了三个视觉预训练模型，CLIP, DINO[7]和DALL-E-
mini[14]，有助于提高少镜头学习能力。
语言辅助视觉模型(Language-assisted Vision Models)作为
不同形式的数据，语言知识通常包含与图像互补的知识。
对于视觉语言模型，一些作品[4,26,57]表明提示的格式会
高度影响视觉任务的准确性。因此，提示工程值得投入
大量精力。一些努力[39,60,79,84]利用可学习的文本输入，
并在训练期间对其进行优化。其他作品[50,56]提出利用
从大型语言模型预训练的语言知识为每个视觉类别生成
提示，这在不需要任何额外训练或标记的情况下增强了
视觉语言模型。我们的CaFo引用CuPL[56]，通过GPT-3[4]
生成语义丰富的文本，以提示CLIP更好地进行文本-图像
对齐。
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15212

## [第 3 页]

几枪学习。Few-shot学习高度依赖于训练神经网络的可
转移性。从距离测量的角度来看，一些度量学习方法
通过计算实例到新类别的距离来学习度量空间[63,65,
70]。此外，元学习也被提出，通过寻找一组能够快速
适应新领域的初始化参数来提高模型的少镜头适应能
力[12,21,40,45]。最近，随着视觉语言预训练模型CLIP
[57]表现出强大的零镜头自适应性能，人们开始寻找有
效的策略来使其适应下游的少镜头数据集。CoOp[83]
被提出作为一种通过优化一组可学习的提示令牌来进
行提示调优自适应的方法。随后，为了给文本分支注
入视觉信号，cooop[85]和VT-CLIP[79]提出训练一个中
间网络来生成图像令牌作为文本向量的条件输入。参
照自然语言处理中的适配器[38]，引入CLIP-Adapter
[24]，通过应用轻量级剩余式适配器对CLIP进行微调。
然后，Tip-Adapter[76]被提出作为一种无需训练的自适
应方法，使用构造的键值缓存模型。它也可以看作是
一个更好的CLIP-Adapter初始化，在微调时收敛速度更
快。CALIP[30]提出了一种无参数关注的方法，以零弹
的方式增强CLIP，其参数解进一步实现了更高的少弹
精度。su - x[66]构建了一个动态支持集，并通过利用图
像-文本距离扩展了Tip-Adapter。此外，还提出了许多
后续工作[39,47,66,75,78,82,86]，以进一步使CLIP适应
各种视觉任务。与所有现有方法不同，我们将其他强
大的预训练范例与CLIP集成，并与定制的管道进行协
作。
3. Cascade of Foundation Models
在本节中，我们首先简要回顾CaFo中的四种预训
练范式。然后，我们具体介绍了我们如何通过“提示，
生成，然后缓存”来级联它们。 
3.1. 不同的预训练范式
对比视觉-语言预训练。视觉和语言之间的对比学习系
列[10]学习通过对比损失将两种模式映射到相同的嵌入
空间。在web规模数据集的驱动下，例如，CLIP[57]为
4亿，ALIGN[41]为18亿，基本的预训练目标是最小化
图像及其文本描述的嵌入距离，而最大化未配对的图
像及其文本描述的嵌入距离。通过跨模态对齐，我们
可以通过具有不同语义的文本来区分不同类别的图像。
我们将这种习得的先验称为语言对比知识
图2。提示GPT-3[4]。作为CaFo的第一步，我们利用预训练的GPT-3
为CLIP的文本编码器生成具有丰富语言语义的提示。
并采用CLIP作为该预训练方法的代表模型。
对比视觉预训练。作为传统的自监督学习方法，视觉对
比模型[10]侧重于不同图像之间的区分。通常，要拉近
的正对是同一幅图像的两次变换，而对负对[27]的优化
是可选的，可以用动量编码器[33]或聚类分配[6]来代替。
最近的研究表明，我们可以在图像之间不存在负对的情
况下学习自监督特征[7,28]。考虑到较强的线性分类能
力，本文采用预先训练好的DINO[7]为协作提供视觉对
比知识。
生成语言预训练。拥有1750亿个参数，大规模预训练的
GPT-3[4]可以强大地生成具有多种内容和令人难以置信
的质量的类人文本。GPT-3以少量设计好的语言命令作
为输入，能够为视觉语言模型输出具有丰富语言语义的
提示。CLIP使用手工制作的模板作为提示，例如，
“一张[CLASS]的照片”，然而，它缺乏足够的文本语
义来与输入图像对齐。因此，我们利用GPT-3来生成
CLIP提示，以更好地与图像中的视觉信息对齐。
生成式视觉语言预训练。从数以百万计的图像标题对中
学习，DALL-E系列可以以零射击的方式生成语言条件
图像。它们经过预训练，可以从字幕的文本标记中自动
回归地预测编码的图像标记。有了这样的语言生成知识，
预训练的DALL-E可以看作是一份免费的午餐，可以在
不需要任何人力的情况下扩大训练数据。考虑到宣传，
我们选择DALL-E mini[14]作为DALL-E车型的代表。
授权授权使用 
limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15213

## [第 4 页]

图3。通过DALL-E生成[58]，然后通过CLIP[57]和DINO[7]缓存。我们采用DALL-E生成合成图像来扩展有限的少量训练样本。然后，我们构建了
两种键的缓存模型，自适应融合CLIP和DINO的知识。
3.2. 提示，生成，然后缓存
为了级联不同的预训练范式，我们引入了CaFo和
“Prompt, Generate, then Cache”的管道，分别释放了
不同自监督知识的力量。
提示GPT-3。在N-way K-shot设置下，我们有少量的训
练图像IN,K，标签LN,K，每N个类别包含K个样本。如
图2(1)所示，对于N个类别，我们采用统一的模板系列
作为GPT-3[4]的语言命令，例如“What a [CLASS]看起
来像什么?”、“如何识别[CLASS]?”和“[CLASS]图
像的标题:”。我们将为N个类别创建的提示符表示为
PN，表示为
然后，我们采用PN作为CLIP文本编码器的输入。此外，
对于一些具有专门类别的下游数据，我们可以定制语
言命令，以产生具有更多领域特定语义的提示。例如，
在OxfordPets[54]宠物图像数据集中，我们采用GPT-3输
入“这是一只宠物牛头犬，它脖子细，脸短，耳朵松
软。”它的皮毛短而直，呈斑纹色。这是一个宠物
[CLASS]，”。在此基础上，GPT-3继续描述[CLASS] 
pet的更多细节。
通过zero-shot DALL-E[14]，我们生成合成图像来丰富
我们有限的训练图像IN,K，如图3(2)所示。对于不同的
类别，我们采用简单的模板，例如“a photo of a [CLA
SS].”。生成后，我们使用CLIP来过滤top-K质量最好
的图像作为每个类别的新扩展的训练样本。然后，我
们得到n类(K + K)样本训练图像，公式为
其中TN表示n类文本输入。我们保持K与K的可比性，以
确保合成质量，并保留低数据区。通过预训练的语言
生成知识，数据扩展完全是零射击，不需要人工收集
或标注数据，缓解了少射击学习固有的数据不足问题。
由CLIP和DINO缓存。构建了自适应知识集成的键值缓
存模型。与仅适应CLIP的Tip-Adapter[76]不同，我们的
缓存模型通过缓存两种键来同时包含来自CLIP和DINO
的预学习知识。具体到图3(3)中，我们首先利用CLIP和
DINO分别独立提取少量训练图像的视觉特征，表示为
式中CLIPvis表示CLIP的视觉编码器，FCLIP, FDINO∈
RN(K+K)×C。除了这两个键外，我们将少量的训练标签
转换为一热编码Lonehot∈RN(K+K⏩)×N)，并将其视为两个
键的相同值。在训练期间，我们遵循Tip-Adapter，它只
允许适配器中缓存的键是可学习的，并保持预训练的
模型冻结。
授权许可使用 
limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15214

## [第 5 页]

图4。使用缓存模型的自适应推理。我们将测试图像视为查询，并从缓存模型中对应的两个键中检索CLIP和DINO的知识。然后，我们计算自适
应集成中不同分类逻辑之间的分布相似度。
3.3. 自适应推理
对于图4中的测试图像，我们首先提取其两个视觉特
征fCLIP，fDINO∈R1×C，并将其视为查询，以从缓存模型
中检索各种知识。然后，我们可以得到三个预测分类日
志itspZS，pCLIP，pDINO∈R1×N，它们分别来自CLIP的零射
击对齐和缓存模型的两个键。我们将它们表述为
其中CLIPtex表示CLIP的文本编码器，PN表示GPT-3创建
的提示符，fCLIPFCLIPT表示CLIP键的查询键关联矩阵，类
似于DINO。φ (x) = exp(- β·(1 - x))作为非线性调制器来控
制亲和矩阵的锐度。
由于语言对比pZS是由4亿个数据预训练的，并且可以
执行强大的零射击转移能力，因此我们将pZS作为预测基
线，并根据其与pZS的分布相似度计算pCLIP、pDINO的权重。
通过这种方法，我们可以抑制pCLIP，pDINO中一些明显错
误的类别可能性，并在集成过程中放大适度正确的类别
可能性。首先，我们分别将三个分类逻辑的尺度按其各
自的均值和标准差归一化为-1 ~ 1。然后，我们计算分布
相似度作为缓存的两个logits的集成权重为
最后，我们采用softmax函数对权重进行归一化，得到最
终的集成logits为
其中i∈{CLIP, DINO}。通过这种基于相似性的集成，pen
可以自适应地融合CLIP和DINO预训练学到的先验知识，
实现更强的少镜头图像分类。 
4. 实验图
4.1. 设置
数据集。我们在11个公开可用的数据集上进行了少量实
验:ImageNet[15]、stanford - cars[43]、UCF101[64]、
Caltech101[19]、Flowers102[52]、SUN397[72]、DTD[13]、
EuroSAT[36]、fgvc - aircraft[49]、OxfordPets[54]和
Food101[3]。我们遵循Tip-Adapter[76]，用1、2、4、8、
16次射击训练CaFo，并在完整的测试集上进行测试。由
于我们采用DALL-E以零射击的方式生成训练图像，因此
我们可以只使用生成的图像来训练CaFo，并报告其零射
击性能，而不需要少射训练集。
实现。我们的CaFo集成了来自预训练CLIP [57]， DINO 
[7]， DALL-E[58]和GPT-3[4]的知识。对于CLIP，我们使
用ResNet-50[35]作为视觉编码器，并使用其对齐的变压器
作为文本编码器。为了与CLIP的视觉表示保持一致，我
们还采用了ResNet-50预训练的DINO。对于DALL-E，我
们采用不同领域特定的文本模板作为不同数据集的输入，
这些模板对应于CLIP文本编码器的原始文本提示。对于
GPT-3，我们采用5个简单模板作为不同类别共享的语言
命令。每个命令输出10个提示符，总共得到50个提示符。
对于每个类别，我们简单地综合了CuPL[4]之后不同提示
符的特征。在训练时，我们只将缓存模型中的两种键设
置为可学习的，并利用Tip-Adapter-F之后的数据增强。我
们只使用批大小为64的CaFo训练20个epoch，并采用初始
学习率为AdamW的优化器
授权许可使用 
limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15215

## [第 6 页]

图5。性能(%)ImageNet上的比较。我们比较了CaFo与其他方法在不
同的少镜头设置。
表1。ImageNet的效率比较。我们在16个镜头设置下，用单个A100 
GPU测试训练时间。
0.0001用余弦调度器。请注意，我们通过官方验证集来调
优CaFo中的超参数。
4.2. 性能
在ImageNet上。我们在最具代表性的ImageNet[15]上比较
了CaFo与其他基于CLIP的自适应方法:CALIP[30]、线性
探
针
CLIP[57]、CoOp[83]、CLIP- adapter[24]、Tip-
Adapter-F[76]和CALIP- fs[30]。所有这些方法都是基于预
训练的带有ResNet-50视觉编码器的CLIP[57]。如图5和表
2所示，对于不同的镜头设置，CaFo优于所有现有的方法。
值得注意的是，1发CaFo甚至优于8发线性探针CLIP和
CoOp, 8发CaFo优于所有16发的方法。对于零射击学习，
CaFo显著优于CLIP和CALIP，证明了DALL-E生成的重要
性。在表1中，我们给出了CaFo在训练周期和时间方面的
效率。我们的CaFo实现了最佳的性能效率权衡，准确率
为68.79%，仅需10分钟的训练。
表2。ImageNet上的定量性能(%)比较。对于零镜头性能，CaFo使用
DALL-E生成的图像进行训练，不需要任何少镜头数据。
表3。分布移位(%)比较。我们在“源”数据集上训练模型，在“目
标”数据集上进行测试。
在其他数据集上。为了进一步评估不同场景下的鲁棒性，
我们在图6中额外的10个数据集上测试了CaFo。对于不同
的语义域，包括现实世界场景、细节纹理和卫星捕获的
景观，CaFo始终表现出领先的性能，并通过多种知识的
协作显示出出色的鲁棒性。值得注意的是，在一些数据
集上，例如Caltech101和OxfordPets，零次CaFo的表现甚
至与其他4次的方法相当，证明了零次DALL-E对于少次
数据扩展的有效性。
分布偏移。我们进一步通过在“源”数据集上训练和在“目标”
数据集上测试来评估CaFo对分布位移的鲁棒性。在表3中，我们
选择“Source” 为ImageNet，“Target” 为ImageNet- v2[61] 和
ImageNet- sketch[37]。由于我们可以利用GPT-3和DALL-E的目
标域的一些先验知识进行提示和生成，CaFo在两个“目标”数
据集上实现了最佳的out- distribution性能，分别比第二好的Tip-
Adapter-F高出+3.28%，+0.88%和+3.43%。
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15216

## [第 7 页]

图6。性能(%)在10个数据集上的比较。我们的方法在不同数据集上的所有few-shot设置上都显示了最先进的性能，这表明了优越的泛化能力。
表4。级联模型的消融研究(%)。我们在ImageNet上分别用1、4和16张
照片删除了不同的预训练模型。
4.3. 消融研究
级联模型。在表4中，我们探讨了每个预训练模型如何对
ImageNet的不同镜头的协作做出贡献。其中，“CLIP”表示缓
存模型中只包含CLIP键的零发CLIP，“DINO”表示只包含
DINO键的缓存模型。如前三行所示，CLIP的语言对比知识比
DINO的视觉对比知识表现得更强，这可能得益于数百万的预
训练数据。当镜头数量增加时，它们通过缓存模型的自适应集
成可以带来更大的改进。对于接下来的两行，DALL-E和GPT-3
可以通过提示和生成的合成图像独立地提高几乎所有镜头的
CLIP和DINO。最后一行代表我们的最终解决方案，CaFo，它
结合了所有三个预训练模型，所有镜头的最佳性能。
通过DALL-E生成的数字。我们利用DALL-E生成合成图像作
为扩展的少量训练数据。在表6中，我们探索了每个cat-的最佳
合成数K
表5.自适应推理的消融研究(%)。我们在ImageNet上进行了不同的缓
存模型集成方法。
ImageNet上不同镜头的图片。我们观察到，较大的K并不会带
来更好的少拍性能。由于我们采用预训练的CLIP来选择top-K生
成的图像，这些图像通过CLIP编码的图像与类别文本之间的相
似性进行评分，较大的K将包含更多的低质量图像，并对缓存
模型产生不利影响。此外，扩展的数据量与原始的K张照片相
当，从而保留了few-shot学习的特征。
自适应推理(Adaptive Inference)。在表5中，我们将CLIP和
DINO在ImageNet推理过程中的预测的不同集成方法进行了对比。
前两行分别表示两个没有集成的预训练模型的具有一种键的缓
存模型。然后，我们在两个预测之间采用平均池化和最大池化，
并用pZS对结果进行集成。然而，这种没有自适应权值的朴素集
成会导致精度下降。在最后三行中，我们计算自适应集成的分
布相似度，并分别选择这三个logits作为基线。如图所示，使用
pZS作为分布基数-
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15217

## [第 8 页]

图7。DALL-E生成图像的可视化。示例来自ImageNet、OxfordPets和
Caltech101数据集。
表6。DALL-E生成数消融研究(%)。我们在ImageNet上比较不同的镜
头数。
Line表现最好，因为pZS本身表现出很强的传递能力，可以有效
抑制其他logits的错误预测。
4.4. 可视化
DALL-E的生成图像。在图7中，我们在ImageNet[15]、
OxfordPets[54]和Caltech101[19]数据集上可视化了DALL-E生成
的合成图像。如图所示，得益于视觉生成知识，生成的图像非
常逼真，并且很好地突出了目标类别的下游语义。这有效地扩
展了低数据状态下的few-shot训练集，以获得更好的网络训练。
GPT-3提示CLIP。在图8中，我们在CaFo中的GPT-3提示的帮
助下，在ImageNet[15]数据集中展示了一个经过修正的示例。如
图所示，GPT-3(左)的提示产生
图8。GPT-3提示CLIP的可视化。所示的示例来自ImageNet数据集。
与CLIP的手工模板(右)相比，文本具有丰富的语义，并且更好
地描述了图像中的视觉外观。通过这种方式，CaFo预测了“金
鱼”的正确类别，而不是“珊瑚礁”。 
5. 结论
我们提出了CaFo，这是一系列基础模型，可以理解来自不
同预训练的各种知识，并遵循“提示，生成，然后缓存”的流
程。我们首先结合生成语言模型GPT-3，用更多的语义文本提
示CLIP，并采用DALL-E扩展少量的训练数据。然后，我们通
过统一的缓存模型自适应融合DINO和CLIP。通过合作，CaFo
在11个数据集上实现了最先进的少镜头学习性能。虽然CaFo已
经统一了四种类型的预训练，但我们未来的方向将集中于整合
更多现有的预训练知识，例如掩模生成MAE[32]、3d对比
CrossPoint[1]和3d生成I2P-MAE[80]。
致谢。本项目由中国国家重点研发计划项目2022ZD0161100、
创新科技署创新香港感知与交互智能研究中心(CPII)有限公司、
香港研资局一般研究基金项目14204021、国家自然科学基金(批
准号:62206272)、上海市科学技术委员会(批准号:21DZ1100100)
资助。李宏生是创新香港CPII的PI。
授权许可使用 
limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15218

## [第 9 页]

参考文献
[1] Mohamed Afham, Isuru Dissanayake, Dinithi Dissanayake, 
Amaya Dharmasiri, Kanchana Thilakarathna, and Ranga 
Ro-drigo. Crosspoint: Self-supervised cross-modal 
contrastive learning for 3d point cloud understanding. In 
Proceedings of the IEEE/CVF Conference on Computer 
Vision and Pattern Recognition, pages 9902–9912, 2022. 
8 
[2] Stanislaw Antol, Aishwarya Agrawal, Jiasen Lu, Margaret 
Mitchell, Dhruv Batra, C. Lawrence Zitnick, and Devi 
Parikh. Vqa: Visual question answering. In Proceedings 
of the IEEE International Conference on Computer Vision 
(ICCV), December 2015. 2 
[3] Lukas Bossard, Matthieu Guillaumin, and Luc Van Gool. 
Food-101–mining discriminative components with 
random forests. In European conference on computer 
vision, pages 446–461. Springer, 2014. 5 
[4] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Sub-
biah, Jared D Kaplan, Prafulla Dhariwal, Arvind 
Neelakan-tan, Pranav Shyam, Girish Sastry, Amanda 
Askell, et al. Lan-guage models are few-shot learners. 
Advances in neural in-formation processing systems, 33:
1877–1901, 2020. 2, 3, 4, 5 
[5] Mathilde Caron, Piotr Bojanowski, Armand Joulin, and 
Matthijs Douze. Deep clustering for unsupervised 
learning of visual features. In Proceedings of the 
European Confer-ence on Computer Vision (ECCV), 
September 2018. 2 
[6] Mathilde Caron, Ishan Misra, Julien Mairal, Priya Goyal, 
Pi-otr Bojanowski, and Armand Joulin. Unsupervised 
learning of visual features by contrasting cluster 
assignments. Ad-vances in Neural Information Processing 
Systems, 33:9912– 9924, 2020. 3 
[7] Mathilde Caron, Hugo Touvron, Ishan Misra, Herv´e J´
egou, Julien Mairal, Piotr Bojanowski, and Armand 
Joulin. Emerg-ing properties in self-supervised vision 
transformers. In Proceedings of the IEEE/CVF 
International Conference on Computer Vision (ICCV), 
pages 9650–9660, October 2021. 2, 3, 4, 5 
[8] Anthony Chen, Kevin Zhang, Renrui Zhang, Zihan Wang, 
Yuheng Lu, Yandong Guo, and Shanghang Zhang. 
Pimae: Point cloud and image interactive masked 
autoencoders for 3d object detection. arXiv preprint arXiv:
2303.08129, 2023. 2 
[9] Liang-Chieh Chen, George Papandreou, Iasonas Kokkinos, 
Kevin Murphy, and Alan L. Yuille. Deeplab: Semantic im-
age segmentation with deep convolutional nets, atrous 
con-volution, and fully connected crfs. IEEE 
Transactions on Pattern Analysis and Machine 
Intelligence, 40(4):834–848, 2018. 2 
[10] Ting Chen, Simon Kornblith, Mohammad Norouzi, and 
Ge-offrey Hinton. A simple framework for contrastive 
learn-ing of visual representations. In Hal Daum´e III and 
Aarti Singh, editors, Proceedings of the 37th 
International Con-ference on Machine Learning, volume 
119 of Proceedings of Machine Learning Research, pages 
1597–1607. PMLR, 13–18 Jul 2020. 2, 3
[11] Xinlei Chen, Haoqi Fan, Ross Girshick, and Kaiming He. 
Improved baselines with momentum contrastive learning. 
2020. 2 
[12] Yinbo Chen, Zhuang Liu, Huijuan Xu, Trevor Darrell, 
and Xiaolong Wang. Meta-baseline: Exploring simple 
meta-learning for few-shot learning. In Proceedings of the 
IEEE/CVF International Conference on Computer Vision 
(ICCV), pages 9062–9071, October 2021. 3 
[13] Mircea Cimpoi, Subhransu Maji, Iasonas Kokkinos, 
Sammy Mohamed, and Andrea Vedaldi. Describing 
textures in the wild. In Proceedings of the IEEE 
conference on computer vision and pattern recognition, 
pages 3606–3613, 2014. 5 
[14] Boris Dayma, Suraj Patil, Pedro Cuenca, Khalid 
Saifullah, Tanishq Abraham, Phuc Le Khac, Luke Melas, 
and Ritobrata Ghosh. Dall·e mini. 7 2021. 2, 3, 4 
[15] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li, 
and Li Fei-Fei. Imagenet: A large-scale hierarchical 
image database. In 2009 IEEE conference on computer 
vision and pattern recognition, pages 248–255. Ieee, 
2009. 1, 2, 5, 6, 8 
[16] Ming Ding, Zhuoyi Yang, Wenyi Hong, Wendi Zheng, 
Chang Zhou, Da Yin, Junyang Lin, Xu Zou, Zhou Shao, 
Hongxia Yang, and Jie Tang. Cogview: Mastering text-to-
image generation via transformers. In M. Ranzato, A. 
Beygelzimer, Y. Dauphin, P.S. Liang, and J. Wortman 
Vaughan, editors, Advances in Neural Information 
Process-ing Systems, volume 34, pages 19822–19835. 
Curran Asso-ciates, Inc., 2021. 2 
[17] Carl Doersch, Abhinav Gupta, and Alexei A. Efros. Un-
supervised visual representation learning by context 
predic-tion. In Proceedings of the IEEE International 
Conference on Computer Vision (ICCV), December 2015. 
2 
[18] Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, 
Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner, 
Mostafa Dehghani, Matthias Minderer, Georg Heigold, 
Syl-vain Gelly, Jakob Uszkoreit, and Neil Houlsby. An 
image is worth 16x16 words: Transformers for image 
recognition at scale. 2020. 2 
[19] Li Fei-Fei, Rob Fergus, and Pietro Perona. Learning gener-
ative visual models from few training examples: An incre-
mental bayesian approach tested on 101 object categories. 
In 2004 conference on computer vision and pattern 
recognition workshop, pages 178–178. IEEE, 2004. 5, 8 
[20] Chelsea Finn, Pieter Abbeel, and Sergey Levine. Model-
agnostic meta-learning for fast adaptation of deep 
networks. In International conference on machine 
learning, pages 1126–1135. PMLR, 2017. 1 
[21] Chelsea Finn, Pieter Abbeel, and Sergey Levine. Model-
agnostic meta-learning for fast adaptation of deep 
networks. In Doina Precup and Yee Whye Teh, editors, 
Proceedings of the 34th International Conference on 
Machine Learning, volume 70 of Proceedings of Machine 
Learning Research, pages 1126–1135. PMLR, 06–11 
Aug 2017. 3 
[22] Kexue Fu, Peng Gao, ShaoLei Liu, Renrui Zhang, Yu 
Qiao, and Manning Wang. Pos-bert: Point cloud one-
stage bert pre-training. arXiv preprint arXiv:2204.00989, 
2022. 2 
[23] Kexue Fu, Peng Gao, Renrui Zhang, Hongsheng Li, Yu 
Qiao, and Manning Wang. Distillation with contrast is all 
you need
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15219

## [第 10 页]

for self-supervised point cloud representation learning. arXiv 
preprint arXiv:2202.04241, 2022. 2 
[24] Peng Gao, Shijie Geng, Renrui Zhang, Teli Ma, Rongyao 
Fang, Yongfeng Zhang, Hongsheng Li, and Yu Qiao. Clip-
adapter: Better vision-language models with feature 
adapters. 2021. 1, 3, 6 
[25] Peng Gao, Renrui Zhang, Rongyao Fang, Ziyi Lin, 
Hongyang Li, Hongsheng Li, and Qiao Yu. Mimic before 
reconstruct: Enhancing masked autoencoders with feature 
mimicking. arXiv preprint arXiv:2303.05475, 2023. 2 
[26] Tianyu Gao, Adam Fisch, and Danqi Chen. Making pre-
trained language models better few-shot learners. arXiv 
preprint arXiv:2012.15723, 2020. 2 
[27] Jean-Bastien Grill, Florian Strub, Florent Altch´e, Corentin 
Tallec, Pierre Richemond, Elena Buchatskaya, Carl 
Doersch, Bernardo Avila Pires, Zhaohan Guo, Mohammad 
Ghesh-laghi Azar, et al. Bootstrap your own latent-a new 
approach to self-supervised learning. Advances in Neural 
Information Processing Systems, 33:21271–21284, 2020. 3 
[28] Jean-Bastien Grill, Florian Strub, Florent Altch´e, Corentin 
Tallec, Pierre Richemond, Elena Buchatskaya, Carl 
Doersch, Bernardo Avila Pires, Zhaohan Guo, Mohammad 
Ghesh-laghi Azar, Bilal Piot, koray kavukcuoglu, Remi 
Munos, and Michal Valko. Bootstrap your own latent - a 
new approach to self-supervised learning. In H. Larochelle, 
M. Ranzato, R. Hadsell, M.F. Balcan, and H. Lin, editors, 
Advances in Neural Information Processing Systems, 
volume 33, pages 21271–21284. Curran Associates, Inc., 
2020. 2, 3 
[29] Ziyu Guo, Xianzhi Li, and Pheng Ann Heng. Joint-mae: 2d-
3d joint masked autoencoders for 3d point cloud pre-
training. arXiv preprint arXiv:2302.14007, 2023. 2 
[30] Ziyu Guo, Renrui Zhang, Longtian Qiu, Xianzheng Ma, Xu-
peng Miao, Xuming He, and Bin Cui. Calip: Zero-shot 
enhancement of clip with parameter-free attention. arXiv 
preprint arXiv:2209.14169, 2022. 3, 6 
[31] Bharath Hariharan and Ross B. Girshick. Low-shot visual 
recognition by shrinking and hallucinating features. In IEEE 
ICCV, pages 3037–3046, 2017. 1 
[32] Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr 
Doll´ar, and Ross Girshick. Masked autoencoders are 
scalable vision learners. In Proceedings of the IEEE/CVF 
Conference on Computer Vision and Pattern Recognition 
(CVPR), pages 16000–16009, June 2022. 2, 8 
[33] Kaiming He, Haoqi Fan, Yuxin Wu, Saining Xie, and Ross 
Girshick. Momentum contrast for unsupervised visual repre-
sentation learning. In Proceedings of the IEEE/CVF Confer-
ence on Computer Vision and Pattern Recognition (CVPR), 
June 2020. 2, 3 
[34] Kaiming He, Ross Girshick, and Piotr Dollar. Rethinking 
imagenet pre-training. In Proceedings of the IEEE/CVF In-
ternational Conference on Computer Vision (ICCV), 
October 2019. 2 
[35] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. 
Deep residual learning for image recognition. In Proceed-
ings of the IEEE Conference on Computer Vision and 
Pattern Recognition (CVPR), June 2016. 2, 5 
[36] Patrick Helber, Benjamin Bischke, Andreas Dengel, and 
Damian Borth. Eurosat: A novel dataset and deep learning
benchmark for land use and land cover classiﬁcation. IEEE 
Journal of Selected Topics in Applied Earth Observations 
and Remote Sensing, 12(7):2217–2226, 2019. 5 
[37] Dan Hendrycks, Kevin Zhao, Steven Basart, Jacob Stein-
hardt, and Dawn Song. Natural adversarial examples. In 
Proceedings of the IEEE/CVF Conference on Computer Vi-
sion and Pattern Recognition, pages 15262–15271, 2021. 6 
[38] Neil Houlsby, Andrei Giurgiu, Stanislaw Jastrzebski, Bruna 
Morrone, Quentin De Laroussilhe, Andrea Gesmundo, 
Mona Attariyan, and Sylvain Gelly. Parameter-efﬁcient 
transfer learning for nlp. In International Conference on 
Machine Learning, pages 2790–2799. PMLR, 2019. 3 
[39] Tony Huang, Jack Chu, and Fangyun Wei. Unsupervised 
prompt learning for vision-language models. arXiv preprint 
arXiv:2204.03649, 2022. 2, 3 
[40] Muhammad Abdullah Jamal and Guo-Jun Qi. Task agnos-
tic meta-learning for few-shot learning. In Proceedings of 
the IEEE/CVF Conference on Computer Vision and Pattern 
Recognition (CVPR), June 2019. 3 
[41] Chao Jia, Yinfei Yang, Ye Xia, Yi-Ting Chen, Zarana 
Parekh, Hieu Pham, Quoc Le, Yun-Hsuan Sung, Zhen Li, 
and Tom Duerig. Scaling up visual and vision-language 
representa-tion learning with noisy text supervision. In 
International Conference on Machine Learning, pages 4904–
4916. PMLR, 2021. 3 
[42] Longlong Jing and Yingli Tian. Self-supervised visual fea-
ture learning with deep neural networks: A survey. IEEE 
Transactions on Pattern Analysis and Machine Intelligence, 
43(11):4037–4058, 2021. 2 
[43] Jonathan Krause, Michael Stark, Jia Deng, and Li Fei-Fei. 
3d object representations for ﬁne-grained categorization. In 
Proceedings of the IEEE international conference on com-
puter vision workshops, pages 554–561, 2013. 5 
[44] Alex Krizhevsky, Ilya Sutskever, and Geoffrey E Hinton. 
Imagenet classiﬁcation with deep convolutional neural net-
works. In F. Pereira, C.J. Burges, L. Bottou, and K.Q. Wein-
berger, editors, Advances in Neural Information Processing 
Systems, volume 25. Curran Associates, Inc., 2012. 1 
[45] Bohao Li, Boyu Yang, Chang Liu, Feng Liu, Rongrong Ji, 
and Qixiang Ye. Beyond max-margin: Class margin equi-
librium for few-shot object detection. In Proceedings of the 
IEEE/CVF Conference on Computer Vision and Pattern 
Recognition, pages 7363–7372, 2021. 3 
[46] Tsung-Yi Lin, Priya Goyal, Ross Girshick, Kaiming He, and 
Piotr Dollar. Focal loss for dense object detection. In Pro-
ceedings of the IEEE International Conference on Computer 
Vision (ICCV), Oct 2017. 2 
[47] Ziyi Lin, Shijie Geng, Renrui Zhang, Peng Gao, Gerard de 
Melo, Xiaogang Wang, Jifeng Dai, Yu Qiao, and Hong-
sheng Li. Frozen clip models are efﬁcient video learners. In 
European Conference on Computer Vision, pages 388–404. 
Springer, 2022. 3 
[48] Ze Liu, Yutong Lin, Yue Cao, Han Hu, Yixuan Wei, Zheng 
Zhang, Stephen Lin, and Baining Guo. Swin trans-former: 
Hierarchical vision transformer using shifted win-dows. In 
Proceedings of the IEEE/CVF International Con-ference on 
Computer Vision (ICCV), pages 10012–10022, October 
2021. 2
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15220

## [第 11 页]

[49] Subhransu Maji, Esa Rahtu, Juho Kannala, Matthew 
Blaschko, and Andrea Vedaldi. Fine-grained visual classi-ﬁ
cation of aircraft. arXiv preprint arXiv:1306.5151, 2013. 5 
[50] Sachit Menon and Carl Vondrick. Visual classiﬁcation via 
description from large language models. arXiv preprint 
arXiv:2210.07183, 2022. 2 
[51] Antoine Miech, Dimitri Zhukov, Jean-Baptiste Alayrac, 
Makarand Tapaswi, Ivan Laptev, and Josef Sivic. 
Howto100m: Learning a text-video embedding by 
watching hundred million narrated video clips. In 
Proceedings of the IEEE/CVF International Conference on 
Computer Vision (ICCV), October 2019. 2 
[52] Maria-Elena Nilsback and Andrew Zisserman. Automated ﬂ
ower classiﬁcation over a large number of classes. In 2008 
Sixth Indian Conference on Computer Vision, Graphics & 
Image Processing, pages 722–729. IEEE, 2008. 5 
[53] Mehdi Noroozi and Paolo Favaro. Unsupervised learning 
of visual representations by solving jigsaw puzzles. In Bas-
tian Leibe, Jiri Matas, Nicu Sebe, and Max Welling, 
editors, Computer Vision –ECCV 2016, pages 69–84, 
Cham, 2016. Springer International Publishing. 2 
[54] Omkar M Parkhi, Andrea Vedaldi, Andrew Zisserman, and 
CV Jawahar. Cats and dogs. In 2012 IEEE conference on 
computer vision and pattern recognition, pages 3498–
3505. IEEE, 2012. 4, 5, 8 
[55] Deepak Pathak, Philipp Krahenbuhl, Jeff Donahue, Trevor 
Darrell, and Alexei A. Efros. Context encoders: Feature 
learning by inpainting. In Proceedings of the IEEE Confer-
ence on Computer Vision and Pattern Recognition 
(CVPR), June 2016. 2 
[56] Sarah Pratt, Rosanne Liu, and Ali Farhadi. What does a 
platypus look like? generating customized prompts for 
zero-shot image classiﬁcation. arXiv preprint arXiv:2209.
03320, 2022. 2 
[57] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya 
Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, 
Amanda Askell, Pamela Mishkin, Jack Clark, et al. Learn-
ing transferable visual models from natural language super-
vision. In International Conference on Machine Learning, 
pages 8748–8763. PMLR, 2021. 1, 2, 3, 4, 5, 6 
[58] Aditya Ramesh, Mikhail Pavlov, Gabriel Goh, Scott Gray, 
Chelsea Voss, Alec Radford, Mark Chen, and Ilya 
Sutskever. Zero-shot text-to-image generation. In Marina 
Meila and Tong Zhang, editors, Proceedings of the 38th 
International Conference on Machine Learning, volume 
139 of Pro-ceedings of Machine Learning Research, pages 
8821–8831. PMLR, 18–24 Jul 2021. 2, 4, 5 
[59] Cornelius Rampf, Barbara Villone, and Uriel Frisch. How 
smooth are particle trajectories in a cdm universe? 2015. 2 
[60] Yongming Rao, Wenliang Zhao, Guangyi Chen, Yansong 
Tang, Zheng Zhu, Guan Huang, Jie Zhou, and Jiwen Lu. 
Denseclip: Language-guided dense prediction with context-
aware prompting. In Proceedings of the IEEE/CVF Con-
ference on Computer Vision and Pattern Recognition, 
pages 18082–18091, 2022. 2 
[61] Benjamin Recht, Rebecca Roelofs, Ludwig Schmidt, and 
Vaishaal Shankar. Do imagenet classiﬁers generalize to im-
agenet? In International Conference on Machine Learning, 
pages 5389–5400. PMLR, 2019. 6 
[62] Piyush Sharma, Nan Ding, Sebastian Goodman, and Radu 
Soricut. Conceptual captions: A cleaned, hypernymed, im-
age alt-text dataset for automatic image captioning. In Pro-
ceedings of the 56th Annual Meeting of the Association for 
Computational Linguistics (Volume 1: Long Papers), 
pages 2556–2565, Melbourne, Australia, July 2018. 
Association for Computational Linguistics. 2 
[63] Jake Snell, Kevin Swersky, and Richard Zemel. 
Prototypical networks for few-shot learning. Advances in 
neural informa-tion processing systems, 30, 2017. 1, 3 
[64] Khurram Soomro, Amir Roshan Zamir, and Mubarak 
Shah. Ucf101: A dataset of 101 human actions classes 
from videos in the wild. arXiv preprint arXiv:1212.0402, 
2012. 5 
[65] Flood Sung, Yongxin Yang, Li Zhang, Tao Xiang, Philip 
H. S. Torr, and Timothy M. Hospedales. Learning to 
compare: Relation network for few-shot learning. In Pro-
ceedings of the IEEE Conference on Computer Vision and 
Pattern Recognition (CVPR), June 2018. 3 
[66] Vishaal Udandarao, Ankush Gupta, and Samuel Albanie. 
Sus-x: Training-free name-only transfer of vision-language 
models. arXiv preprint arXiv:2211.16198, 2022. 3 
[67] Aaron van den Oord, Yazhe Li, and Oriol Vinyals. Repre-
sentation learning with contrastive predictive coding. 
2018. 2 
[68] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob 
Uszko-reit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, 
and Il-lia Polosukhin. Attention is all you need. In I. 
Guyon, U. Von Luxburg, S. Bengio, H. Wallach, R. 
Fergus, S. Vish-wanathan, and R. Garnett, editors, 
Advances in Neural Infor-mation Processing Systems, 
volume 30. Curran Associates, Inc., 2017. 1 
[69] Pascal Vincent, Hugo Larochelle, Yoshua Bengio, and 
Pierre-Antoine Manzagol. Extracting and composing 
robust features with denoising autoencoders. In 
Proceedings of the 25th International Conference on 
Machine Learning, ICML ’08, page 1096–1103, New 
York, NY, USA, 2008. Associa-tion for Computing 
Machinery. 2 
[70] Oriol Vinyals, Charles Blundell, Timothy Lillicrap, koray 
kavukcuoglu, and Daan Wierstra. Matching networks for 
one shot learning. In D. Lee, M. Sugiyama, U. Luxburg, I. 
Guyon, and R. Garnett, editors, Advances in Neural Infor-
mation Processing Systems, volume 29. Curran Associates, 
Inc., 2016. 1, 3 
[71] Yu-Xiong Wang and Martial Hebert. Learning to learn: 
Model regression networks for easy small sample learning. 
In ECCV, pages 616–634, 2016. 1 
[72] Jianxiong Xiao, James Hays, Krista A Ehinger, Aude 
Oliva, and Antonio Torralba. Sun database: Large-scale 
scene recognition from abbey to zoo. In 2010 IEEE 
computer so-ciety conference on computer vision and 
pattern recognition, pages 3485–3492. IEEE, 2010. 5 
[73] Shuo Yang, Lu Liu, and Min Xu. Free lunch for few-shot 
learning: Distribution calibration. arXiv preprint arXiv:
2101.06395, 2021. 1 
[74] Chi Zhang, Yujun Cai, Guosheng Lin, and Chunhua Shen. 
Deepemd: 
Few-shot 
image 
classiﬁcation 
with 
differentiable
授权许可使用 
limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15221

## [第 12 页]

earth mover’s distance and structured classiﬁers. In Proceed-
ings of the IEEE/CVF conference on computer vision and 
pattern recognition, pages 12203–12213, 2020. 1 
[75] Renrui Zhang, Hanqiu Deng, Bohao Li, Wei Zhang, Hao 
Dong, Hongsheng Li, Peng Gao, and Yu Qiao. 
Collaboration of pre-trained models makes better few-shot 
learner. arXiv preprint arXiv:2209.12255, 2022. 3 
[76] Renrui Zhang, Rongyao Fang, Peng Gao, Wei Zhang, 
Kunchang Li, Jifeng Dai, Yu Qiao, and Hongsheng Li. Tip-
adapter: Training-free clip-adapter for better vision-
language modeling. arXiv preprint arXiv:2111. 03930, 
2021. 1, 2, 3, 4, 5, 6 
[77] Renrui Zhang, Ziyu Guo, Peng Gao, Rongyao Fang, Bin 
Zhao, Dong Wang, Yu Qiao, and Hongsheng Li. Point-
m2ae: multi-scale masked autoencoders for hierarchical 
point cloud pre-training. arXiv preprint arXiv:2205.14401, 
2022. 2 
[78] Renrui Zhang, Ziyu Guo, Wei Zhang, Kunchang Li, Xu-
peng Miao, Bin Cui, Yu Qiao, Peng Gao, and Hongsheng 
Li. Pointclip: Point cloud understanding by clip. In Pro-
ceedings of the IEEE/CVF Conference on Computer 
Vision and Pattern Recognition, pages 8552–8562, 2022. 
3 
[79] Renrui Zhang, Longtian Qiu, Wei Zhang, and Ziyao Zeng. 
Vt-clip: Enhancing vision-language models with visual-
guided texts. arXiv preprint arXiv:2112.02399, 2021. 2, 3 
[80] Renrui Zhang, Liuhui Wang, Yu Qiao, Peng Gao, and 
Hong-sheng Li. Learning 3d representations from 2d pre-
trained models via image-to-point masked autoencoders. 
arXiv preprint arXiv:2212.06785, 2022. 2, 8 
[81] Renrui Zhang, Liuhui Wang, Yali Wang, Peng Gao, Hong-
sheng Li, and Jianbo Shi. Parameter is not all you need: 
Starting from non-parametric networks for 3d point cloud 
analysis. arXiv preprint arXiv:2303.08134, 2023. 2 
[82] Renrui Zhang, Ziyao Zeng, Ziyu Guo, and Yafeng Li. Can 
language understand depth? In Proceedings of the 30th 
ACM International Conference on Multimedia, pages 
6868–6874, 2022. 3 
[83] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and 
Ziwei Liu. Learning to prompt for vision-language 
models. 2021. 1, 3, 6 
[84] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and 
Ziwei Liu. Learning to prompt for vision-language 
models. arXiv preprint arXiv:2109.01134, 2021. 2 
[85] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and 
Ziwei Liu. Conditional prompt learning for vision-
language mod-els. In Proceedings of the IEEE/CVF 
Conference on Com-puter Vision and Pattern Recognition 
(CVPR), pages 16816– 16825, June 2022. 3 
[86] Xiangyang Zhu, Renrui Zhang, Bowei He, Ziyao Zeng, 
Shanghang Zhang, and Peng Gao. Pointclip v2: Adapting 
clip for powerful 3d open-world learning. arXiv preprint 
arXiv:2211.11682, 2022. 3
授权许可使用 
limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.
15222