---
type: source
title: "全文：（中译）译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning"
paper: "[[049 （中译）译文_Dual Adaptive Representation Alig]]"
source_file: "科研/第一周/译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning.pdf"
chars: 29211
created: 2026-11-29
---

# 全文：（中译）译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning

> [!warning] 自动抽取
> 由 `tools/ingest_batch.py` 从原件抽取，未校对；公式、表格、图注可能丢失或错位。原件：`科研/第一周/译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning.pdf`

## [第 1 页]

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.
11720
IEEE TRANSACTIONS ON PATTERN ANALYSIS AND MACHINE INTELLIGENCE, VOL. 45, NO. 10, OCTOBER
2023
跨域少样本学习的双自适应表示对齐
Yifan Zhao
, Member, IEEE, Tong Zhang
, Jia Li
, Senior Member, IEEE, 和Yonghong Tian
, Fellow,
IEEE
摘要——少样本学习旨在通过学习基础知识来识别支持样本
有限的新查询。近期在此背景下的研究进展假设基础知识和新
查询样本分布在相同的领域，但这对于实际应用通常并不可行。
针对这一问题，我们提出解决目标领域中仅有极少样本的跨域
少样本学习问题。在此现实背景下，我们通过提出一种有效的
双自适应表示对齐方法，重点关注元学习器的快速适应能力。
在我们的方法中，首先提出了一种原型特征对齐，将支持实例
重新校准为原型，并使用可微闭式解对这些原型进行重新投影。
因此，通过跨实例和跨原型关系，可以将学习知识的特征空间
自适应地转换为查询空间。除了特征对齐外，我们还进一步提
出了一个归一化分布对齐模块，该模块利用查询样本的先验统
计信息来解决支持样本和查询样本之间的协变量偏移。通过这
两个模块，构建了一个渐进式元学习框架，以在极少样本的情
况下进行快速适应，同时保持其泛化能力。实验证据表明，我
们的方法在4个CDFSL基准测试和4个细粒度跨域基准测试上取
得了新的最优结果。
索引术语—自适应表示对齐、跨域、少样本学习。
一、引言
使用大量标注数据的监督学习在目标识别方面无疑取
得了成功[1]，
稿件接收日期：2022年3月1日；修订日期：2023年1月20日；接受日
期：2023年4月26日。出版日期：2023年5月3日；当前版本日期：2023
年9月5日。本工作部分由中国国家自然科学基金资助，资助项目编号为
62132002、61825101和62202010，部分由中国博士后科学基金资助，资
助项目编号为2022M710212。推荐人为Y. Guo。（Y. Zhao和T. Zhang对
本工作贡献相同。）（通讯作者：Jia Li；Yonghong Tian.）
Yifan Zhao 来自北京大学计算机学院，中国北京100871（电子邮箱：
zhaoyf@pku.edu.cn）。
Tong Zhang 来自北京航空航天大学计算机科学与工程学院虚拟现实技
术与系统国家重点实验室，中国北京
100191 （电子邮箱：
tongzhang@buaa.edu.cn）。
Jia Li 来自北京航空航天大学计算机科学与工程学院虚拟现实技术与
系统国家重点实验室，中国北京100191，同时也在位于中国广东深圳的
鹏城实验室工作，邮编518055（电子邮箱：jiali@buaa.edu.cn）。
Yonghong Tian 来自北京大学计算机学院，中国北京100871，以及鹏
城实验室，中国广东深圳518055，同时也在北京大学深圳研究生院电子
与计算机工程学院，中国广东深圳
518055 （电子邮件：
yhtian@pku.edu.cn）。
数字对象标识符10.1109/TPAMI.2023.3272697
[2]、语义分割[3]和其他计算机视觉主题[4]。然而，在实
际应用中，并不总是能够获得足够的高质量标注数据，这
导致了对少样本学习[5]、[6]、[7]识别物体的巨大需求。
在给定充足的标注基础数据的情况下，少样本识别旨在利
用有限样本区分具有新概念的物体，这对现有的监督学习
系统提出了巨大挑战。
为了解决这一挑战，近期的研究[8]、[9]、[10]尝试以元
学习的方式将基础知识扩展到新概念。这些研究侧重于学
习一个鲁棒的元学习器来提取任务无关的知识，然后促进
目标任务的学习。例如，Finn等人[9]提出了一种模型无关
元学习（MAML）策略来学习广义模型的初始参数。与这
些方法不同，一些思路[11]、[12]、[13]、[14]、[15]、[16]
倾向于以度量学习的方式解决这一问题，即关注将这些样
本嵌入到一个可测量的空间中[17]、[18]。代表性的研究
提出了构建匹配网络[11]或将少样本样本聚类为原型[12]、
[13]，以减轻距离测量过程中的异常实例影响。尽管取得
了令人瞩目的进展，但少样本学习设置基于以下两个假设：
1）用于识别的新数据集和用于预训练的基础数据集来自
同一领域；2）同一领域中存在足够的基础类训练样本，
而这在现实的工业应用中通常不可行。
与常规设置不同，跨域少样本学习（CDFSL）[19]假设
预训练基础数据集和用于推理的目标新数据集分布在不同
的域中，且目标域中仅有少量样本作为支持集。先前的研
究[19]、[20]表明，现有的少样本学习方法未能考虑到这
一跨域挑战，即未将巨大的域间差距纳入考量。为了应对
这一新的挑战性问题，近期的研究致力于构建一个通用的
特征嵌入，以确保对目标域的适应性，包括采用自监督机
制[21]和任务空间增强[22]。此外，Wang等人[23]提出了
一种有监督的噪声编码器-解码器框架，用于重构输入图
像的信号，旨在形成信息损失更少的通用特征表示。然而，
这些研究工作仅关注学习模型的泛化能力，而对少量样本
下的快速适应性考虑较少，而这在跨域少样本学习中是更
为关键的问题。
0162-8828 © 2023 IEEE. 仅供个人使用，但如需再版/分发，请务必获得IEEE许可。
更多信息请访问https://www.ieee.org/publications/rights/index.html。
S

## [第 2 页]

图1. 所提方法的动机。我们提出的方法同时考虑了b) 归一化分布对齐
的分布差距和c) 原型特征对齐的特征空间转移，在一个统一的学习框架
中形成了d) 双重表示对齐。
考虑到这一点，我们的核心思想是快速将几个目标查询
适应到现有的学习空间中。如图1(a)所示，初始分布存在两
个主要问题：1）领域偏移：源领域和目标领域是从两个不
同的分布中抽取的；2）协变量偏移：由于目标样本极为稀
少，用于测试的目标查询通常不在目标支持集的归纳空间
内。为此，我们提出了一种双自适应表示对齐（Dara）方
法，该方法由两个基本对齐模块组成，即归一化分布对齐
和原型特征对齐。图1(b)中的第一个归一化分布对齐旨在
将源领域的统计量与目标领域对齐，从而可以通过现有的
基础知识推断出查询目标。然而，尽管这两个分布被转换
到了同一个簇中，但查询目标与支持目标之间仍然存在巨
大的协变量偏移，这限制了对新查询类别的度量。
为了解决这一问题，在图1(c)中，我们提出了一个原型
特征对齐模块，将支持原型和目标查询重新投影到另一个
特征空间。除了少样本学习中的ProtoNet[12]外，我们首先
提出了一种实例级重新校准方法，以减轻每个原型中的异
常值。利用这些重新校准后的原型，每个支持原型再根据其
与目标查询的关系重新投影到另一个空间。这个新的学习
空间确保了通过岭回归[24],[25]得到可微的闭式解，以减少
查询特征和支持特征之间的协变量偏移。同样，这种特征
对齐操作也忽略了查询样本与其他可学习知识（即预训练
的源支持和目标支持）之间的差异。因此，为了在图1(d)中
同时考虑特征对齐和分布对齐，我们提出的Dara 方法不
仅保持了元学习器的泛化能力，还能根据查询目标的特点
及其与可学习知识之间的关系，快速将基础知识与查询目
标对齐。此外，我们的方法在与自然图像具有不同相似性
的不同领域中表现出强大的适应能力。
本文的贡献总结如下：
1) 我们提出了一种新颖的双自适应表示对齐（Dara）方
法，用于跨域少样本学习，该方法利用了基于目标查询和
基础训练知识的特征和关系的快速自适应对齐。
2) 我们提出了一种归一化分布对齐模块，用于将源域的
统计量与目标域对齐，以及一种原型特征对齐模块，用于
将支持样本和查询样本重新投影到同一学习空间中。
3) 我们提出了一个用于跨域少样本任务的渐进式元学习
框架，并通过大量实验证明了我们的模型在不同层次基准
测试上的稳健适应能力。
本文的其余部分组织如下：第二节回顾了相关工作，第
三节描述了所提出的双自适应表示对齐方法。第四节报告
了定性和定量实验。第五节最后对本文进行了总结。
II. 相关研究
A. 少样本学习
最近的研究从两个方面解决了这一重要问
题：元学习[8],[9],[26],[27],[28],[29],[30]和度量学习方
式[11],[12],[13],[31],[32],[33]。基于元学习的模型旨在学习
一个元学习器来获取任务无关的知识，然后促进目标任务
的学习。一些开创性工作[8],[27],[28]采用循环方案来编码
新类别的少量标记图像。例如，Rezende 等人[27]基于反馈
和注意力机制的原则，开发了一种用于顺序生成和推理的
生成算法，该算法展示了一次性生成的有效性和可行性。
Tang 等人[34]将条件随机域引入图神经模型，这有助于在
元学习过程中实现依赖关系。其他工作[9],[29]提出了模型
对抗性元学习算法，该算法明确使用有限数量的梯度步骤
来训练学习模型，展示了在新任务上快速适应的能力。
另一系列研究[11],[12],[13],[31],[32],[33]倾向于采用度量
学习技术来解决少样本学习任务，这些技术构建了一个
用于距离测量的最优嵌入空间[17],[18],[24],[25],[35],[36]。例
如，MatchNet[11]使用一个长短期记忆网络（LSTM）对少
样本样本进行编码，该网络将带标签的支持集与未标记的
示例进行映射。ProtoNet[12]对支持样本进行聚类，并形成
一个平均特征向量作为原型，以减轻离群值的影响。进一
步的改进[33]提出在端到端的网络优化中建模查询样本和支
持样本之间的关系，而TADAM[13]则基于聚类原型构建了
一个任务依赖的度量，用于自适应测量。Zhang 等人[18]采
用地球移动距离作为度量，用于计算密集图像级表示之间
的结构距离。Ravi 等人[8]提出了一种基于LSTM 的元学习
器，用于学习精确的优化算法，为主学习网络提供通用的
初始化。在本文中，我们遵循基于度量学习的方法来生成
自适应原型，这可以减轻过拟合问题，并快速适应对新类
别的泛化。

## [第 3 页]

B. 领域适应
在源领域数据上训练的深度神经网络在应用于目标领域
时面临挑战。解决这一问题的方法可分为两类。第一类方
法[38],[39],[40]倾向于基于不同领域之间的差异来解决这一
问题，同时将统计特性或网络架构迁移到目标领域。Tzeng
等人[39]提出了一种最大均值差异[41]（MMD）损失约束，
以最大化领域混淆，同时最小化分类错误。Li 等人[40]提出
重新计算批归一化[42]层，以将特征分布迁移到目标领域。
第二类方法[43],[44],[45]学习利用源领域的训练样本来模拟
目标领域。Hoﬀman 等人[44]提出通过对抗训练来解决这一
问题，以保持不同领域的循环一致性。此外，Liu 等人[45]提
出仅使用少量对抗学习样本进行图像到图像的翻译。
C. 少样本学习中的领域问题
少数研究工作[19],[21],[46],[47],[48],[49],[50],[51]关注了
少样本学习中的领域迁移问题。Tseng 等人[47]构建了特
征层面的转换，以学习能够适应任何未见领域的泛化分
布。跨领域少样本学习[19]作为一个挑战被提出，并建立
了一个包含各种数据集的BSCD-FSL 基准，其中基础类
和新颖类来自不同领域，涵盖了植物病害、卫星和医学图
像。针对这一新的挑战性问题，多项工作[19],[20],[21],[22]表
明，现有的少样本方法无法在此跨领域任务上泛化。Phoo
等人[21]提出了一种使用目标领域未标记数据的自训练过
程，该过程通过蒸馏技术构建了一个教师模型。Islam 等
人[51]提出了一种基于动态蒸馏的方法，该方法使用未标
记数据来学习跨领域特征表示。而Xu 等人[50]同样关注了
蒸馏方法，采用记忆和恢复策略进行判别信息学习。然而，
这些现有技术[19],[21]没有使用分布均匀的超平面来正则化
任务学习，并且忽视了预训练的源领域[52]和推理的目标领
域[37],[53],[54],[55],[56]的领域迁移，导致现有网络知识的
利用不完整。
D. 讨论与关系
如前所述，本文重点关注跨域少样本学习问题，该问题
假设：1）源知识和推理查询样本来自两个不同的分布，2）
目标域中仅存在有限的样本。现有的少样本学习工作，如
ProtoNet[12]、MatchNet[11]，在理论上基于基样本和查询
样本来自相同分布的假设，忽视了在实际应用中发现域偏
移的问题。除了这些少样本学习方法外，这种跨域问题还
与其他域适应设置[38],[57]（包括少样本域适应[58]，即在
目标域中利用有限标签但足够样本进行学习）处于不同的
视角。为了解决这一较少被探索的任务，我们提出了一种
新颖的双自适应表示对齐方法，该方法通过利用两个快速
转换线索来关注适应能力：查询样本和支持样本之间的特
征关系，以及查询样本与现有知识之间的分布差距。
III. 方法
在本节中，我们介绍了一种用于跨域少样本学习的双自
适应表示对齐方法，该方法由三个学习阶段中的两个基本
模块组成。如图2所示，我们首先在第三节B部分提出了一
个原型特征对齐模块，用于重新校准每个原型内的样本特
征，并根据原型与查询特征的关系对原型进行重新投影。除
了这一改进外，我们还在第三节C部分引入了一个归一化分
布对齐模块，用于将基础知识迁移到目标查询。借助这两
个有效模块，我们在第三节D部分提出了一个渐进式元学习
框架，以优化这一学习过程，实现快速适应。
A. 问题提出
跨域少样本学习问题源自基本的少样本学习设置，其
目标是在现有基础知识的基础上识别新概念。设X 和Y
分别表示图像空间和标签空间，
表示输入及
其对应的标签。这两个任务的主要区别在于，跨域设置假
设目标新样本和基础样本分布在两个不同的域中，即具有
分布函数P 的
P(T)。
基于源域S 的学习，目标域
进一步划分为
两个子任务：支持集T
s和查询集T
q，其中样本对分
别记为
和
。标签空间
Y tq与Y ts不相交。遵循原始工作[19]，学习过程遵循元学
习的趋势，使用N-way K-shot 标记子集作为支持集，该
子集可用于目标域调优，然后构建一个泛化表示来衡量M
个查询样本的距离。
B. 原型特征对齐
给定输入样本
x
和元学习特征提取
器
，测量查询样本和支持样本距离的
最常见方法是形成原型嵌入[12]。原型网络首先将第n 个类
别的支持样本聚合成一个统一的簇
，然
后测量查询样本与类别原型之间的距离。

## [第 4 页]

图2. 所提出的双自适应表示对齐方法包括两个基本模块：1）原型特征对齐利用不同实例和原型之间的关系，将学习到的特征和目标查询重新投影
到同一空间；2）归一化分布对齐侧重于转换查询知识的统计先验，以缓解支持样本和查询样本之间的分布差距。源域：miniImageNet[11]。目标域：
CropDiseases[37]（用于说明）。
实例级特征重校准。元学习方法遵循一种情景训练程序，
其中样本支持并查询来自大规模数据集的实例，该数据集
可视为均匀分布空间，并表现出强大的泛化能力。然而，在
这种跨域设置中，目标域T
中的可学习样本极为有限，
例如，在5 类5 样本学习中仅有25 个样本。这将导致一个
明显的问题：在目标域上进行微调时，学习系统总是使用
所有这些有限的支持样本来构建固定原型，而异常样本会
在梯度下降过程中造成严重的归纳偏差。
为此，在图3中，我们首先建立了一种元微调策略，并将
目标支持样本
随机分为两部分，
，用于
每个场景中的伪支持和伪查询。每组样本均遵循标准的任
务拆分方式，即
的N 路
样本。在此基础上，我们引
入了一种自适应的实例级特征重校准操作，根据每个样本
与其他样本的整体相似性对其进行重新加权：
图3. 原型特征对齐（PFA）模块示意图。我们的PFA 模块首先利用实
例间的关系来重新校准不同的支持样本，并通过查询原型和支持原型之间
的关系进行闭式回归。
其中，每个特征
都被向量化，维度为
。在式(1)中，
是通过一个实例与伪支持集中其他实例的相
似度得分计算得出的自适应权重。尽管该操作简单，但它
可以轻松构建成对关系，并重新校准实例以获得正确的原
型。
原型特征重投影。在获得已建立的原型后，标准方法是
测量查询样本与支持原型之间的距离。由于目标域中的样本
非常有限，支持样本和查询样本之间通常存在协变量偏移。
因此，我们的目标是将原型重投影到另一个测量空间，在该
空间中查询样本也分布其中。遵循这一思路，我们引入可微
回归方式来构建重投影矩阵
，以
学习这种嵌入。开创性工作[24]、[25]已通过使用原型重投

## [第 5 页]

影的闭式解证明了其有效性，该解执行的是传统的岭回归：
其中
表示由同一元学习器提取的伪查
询样本的特征
。遵循文献[25]的做法，我们保留特征图
的空间维度R，以学习具体的重投影。对于式（2）的闭式
解，原型P 被重投影为：
这意味着每个原型的投影受到两个因素的约束：查询特征
Q 的分布空间和由λ控制的正则化项。
在每个情节中，给定随机伪查询样本
和伪支持
样本
，带有可学习温度γ的整体度量
，遵循
文献[15]、[25]，可以表示为：
因此，查询特征Q 与重投影原型W∗P 之间的距离可以表
示为一个概率分布。借助这一封闭形式解，我们的学习目
标首先训练元学习器Φ中的参数θ：
其中
表示元学习损失（图3中的第1 阶段），这是N 个类
别的标准交叉熵损失。
在此伪剧集训练过程中，元学习器通过优化参数θ来适
应目标域。然而，在此元微调中，重投影矩阵
仍然保
持固定，由于矩阵求逆运算，这仅是嵌入的准最优解。因
此，我们使用可学习矩阵
代替
计算出的W∗P，并且仅使用固定的特征提取器
对重投
影原型Z 进行微调，其中
是仅优化矩阵Z 的交叉熵损
失（图3中的第2阶段）。与先前的方法[24],[25] 不同，我们
采用分阶段训练机制的原因是，当联合优化Z 和元学习
器
时，重投影原型
仅被视为具有多层感知器
（MLP）的特殊分类头，用于N 个类别。因此，我们首先获
得一个准最优的重投影
来学习元学习器的泛化表示，然
后对重投影R
进行微调以适应目标域。
C. 归一化分布对齐
除了特征对齐外，快速领域适应的另一个问题是查询样
本分布在目标支持样本和源样本的不同子空间中。由于目
标领域中的可用实例极其有限，因此使用学习方法进行分
布对齐也会导致严重的过拟合问题。因此，我们提出了一
种目标自适应归一化方法，直接从查询样本中学习统计先
验。
图4.
不同归一化策略的示意图。a) 使用运行统计量的传统批量归一
化[42]。b) 使用融合批量[42]和实例归一化[60]的BIN[59]。c) 我们的方
法：在学习与特征相关的门控策略的同时，转换查询特征的统计量以支持
特征空间。
预备知识。传统的批量归一化（BN）[42]或实例归一化
（IN）[60]遵循小批量学习的趋势，将特征分布约束到标准
空间。为便于表示，设
为某层的输入特征，
图4(a)中的批量归一化[42]操作具有以下形式：
同样，实例归一化（IN）[60]被提出用于学习每个实例的统
计信息，其均值
和σIN 是在分辨率维度上计算的：

## [第 6 页]

通过这种方式，在IN 操作中也消除了实例间的风格差
异，从而得到了更好的可测量特征
用于分类。因此，
图4(b)中的BIN[59]被提出用于平衡风格不变特征（IN）和
风格相关特征（BN）：
其中
用于平衡该融合操作，为简化表示，省略了后
续的仿射权重。
目标自适应归一化。尽管BIN[59]增强了用于分类嵌入
的风格不变特征，但查询样本通常分布在不同的子空间中，
这些子空间与支持样本的子空间差异巨大。这种协变量偏
移很难通过现有的领域泛化技术来消除。为此，我们的目
标是根据查询特征的统计信息，将目标支持
的分布转换
为与查询支持
的分布一致：
其中σ
表示计算输入特征的均值和方差统计量。此
外，由于IN 和BN 在不同数据集甚至不同实例中扮演
着不同的角色，因此在图4(c)中，我们提出学习自适应函
数
来平衡融合权重：
该公式约束学习一种自适应融合策略τ(·)，该
策略应使用目标支持样本
进行学习。实现τ(·
) 的典型方式是使用单个参数
w 或线性变换，
即
b)，其中可学习的权重
w 仅与
相关。在针对不同查询的推理过程中，可学习
的τ(·) 是固定的。在这种极端的少样本设置下，最终特
征
展现出两个显著优势：1）利用统计先验指导将支
持样本转换为查询分布；2）学习一种实例感知的融合，以
增强不同归一化策略的自适应表示。
D. 渐进式元学习框架
如图2所示，在我们的框架中，我们将跨域少样本学习过
程总结为三个渐进式步骤。
1) 源域预训练：给定大型预训练源数据集，即miniIma-
geNet[11]，并设
S 为任意采样的成对数据，本阶段
的目标是学习一个泛化特征提取器
。我们首先为所有
N 个基类随机初始化基原型P，然后按照先前研究[25]中
的测量方法进行标准学习过程，以获得泛化网络参数θp。
2) 目标域元微调：预训练阶段结束后，元学习器
使
用预训练参数θp进行初始化。借助此特征提取器，我们将
目标支持样本分为伪查询和伪支持，以在目标域上进行元
学习。具体而言，我们首先基于支持实例之间的关系进行
实例级特征重校准。之后，我们的优化过程分为两个阶段：
i) 在第一阶段，我们使用计算出的重投影权重W∗来优化
元学习器参数θ，该权重反映了查询样本和支持样本之间的
关系；ii) 在第二阶段，元学习器保持学习到的θ不变，然
后我们对重投影权重Z进行优化。
3) 目标域查询：在查询阶段，利用优化的Z 和θ，我们
重复上述特征提取操作和原型特征构建操作，然后计算每
个查询实例的统计量
。接着，我们注入查
询统计量以嵌入支持样本，从而实现分布归一化。最终，通
过转换后的支持样本和原始查询，可以获得测量分数S。
借助这一元学习框架，现有的已知知识，包括统计先验
知识和网络参数，可以逐步迁移到具有少量样本的目标查
询中。
IV. 实验
A. 实验设置
数据集与基准测试。Guo 等人[19]首次建立了一个跨域
少样本学习（CDFSL）基准测试。遵循这一涵盖跨域转换
不同挑战的CDFSL 基准测试，我们采用了4 个反映少样
本学习真实世界应用的标准数据集：1) CropDiseases[37]：
农业病害的自然图像；2) EuroSAT[53]：在不同视角下拍摄
但颜色仍然自然的卫星图像；3) ISIC[54],[55]：无透视失真
的皮肤病图像；4) ChestX[56]：与自然图像最不相似的不
同内脏疾病的灰度图像。请注意，上述数据集在目标域中
还包含大量未标记数据，我们并未将其作为无监督训练数
据。
针对跨域少样本学习的细粒度设置，我们遵循先前的
工作[22]、[23]、[47]，还在广泛使用的细粒度数据集（即
CUB[63]、Stanford-Cars[62]、Places[65]和Plantae[64]）上
对模型的泛化能力进行了验证。与CDFSL[19]中采用的数
据集不同，这些细粒度数据集由自然细粒度类别组成，并
与预训练数据集miniImageNet[11]具有相似性。
评估协议。对于所有数据集，我们以miniImageNet[11]作
为源训练数据的自然基础知识，然后使用上述数据集进行
微调。遵循先前的工作[21],[23]，我们考虑1 次、5 次和20

## [第 7 页]

次设置，采用5 种方式进行测试，其中较大的射击次数将通
过监督训练技术更好地学习。我们遵循基准评估协议[19]，
该协议模拟600 个独立的少射击事件，并报告平均准确率
及95% 的置信区间。
实现细节。为了与现有工作[19],[21],[22],[23],[47]进行公
平比较，我们在PyTorch 框架下使用相同的ResNet10 主
干网络[1]和SGD 优化器进行所有实验。我们在miniIma-
geNet[11]上进行预训练，学习率为0.05，批量大小为64，
训练350 个周期。然后在每个目标域上进行元微调100
个周期（第三节B部分每个阶段50 个周期），学习率为
0.01。输入图像分辨率为160×160，导致最终特征图的分
辨率较小，即
。在每个元微调环节中，伪查询
T pq 和支持样本T ps 的数量分别设置为1 和|T s|−1。
对于单样本学习设置，我们将该标记样本同时作为伪查
询和伪支持集，这可以视为一个自我重建过程。代码可在
https://github.com/iCVTEAM/Dara 获取。
B. 与最先进方法的比较
跨域少样本学习的基础设置。在无额外数据增强的
基准设置下，针对此跨域少样本学习（CDFSL）任务
的现有方法可分为两类，即迁移学习方法[19],[46]和元
学习方法[9],[12],[22],[23]。如表I所示，包括ProtoNet[12]、
MAML[9]在内的通用少样本学习最先进方法，在面对简
单微调策略[19]时，其学习泛化嵌入的效果较差，例如，
在simpleCropDiseases[37]数据集上，ProtoNet 的准确率为
79%，而微调的准确率为89%。这表明，当面临严重的领域
转移问题时，这些最先进的少样本学习方法在新任务上的
特征提取表现不佳。
近期的研究[21]、[22]、[23]提出学习鲁棒特征泛化以实
现领域迁移。例如，STARTUP[21]在CropDiseases 数据集
上的表现显著优于现有学习方法[19]，达到了93.02%，尽管
它在目标领域使用了大量未标记样本。然而，我们认为，跨
领域少样本问题的目标是在目标领域中利用极其有限的样
本而非标签进行识别。在目标领域中，即使只有少量标签，
也可以通过标签传播技术解决数据不足的问题，但这可能
并非实际应用中的真正重点。在表I中，遵循原始设置的其
他工作，包括NSAE[22]、TPN-ATA[23]，在5 样本设置下
的表现均不如我们提出的Dara 方法，即分别为93.32% 和
95.53%。NSAE[22]未考虑1 样本设置，而1 样本设置在某
些极端场景中经常出现。在1 样本设置下，我们提出的方
法比最新的TPN-ATA[23]绝对值高出4.8%，这验证了我
们方法的适应能力。
增强数据集学习。除了常规设置外，少样本学习最直接
的方式是将小数据集扩展为更大的数据集，这在某些场景
中也显示出其有效性。为了与现有方法[22],[46],[48],[49]进
行公平比较，我们在表I的下半部分展示了现有方法和我
们的方法的结果。遵循[22],[46],[61]中的相同数据增强策略，
我们的结果在最后一行显示，与原始设置相比有稳步提
升，且均优于最先进的方法。此外，我们的方法没有使用
像NSAE[22]和RDC[48]那样的辅助标签传播技术，这些技
术利用预测的查询标签来优化网络参数。
跨域少样本学习的细粒度分类。与常规设置[19]相比，细
粒度跨域少样本学习（CDFSF）任务带来了不同的挑战。
它要求模型不仅具备泛化能力，还要具备快速适应细节的
能力。为了验证我们提出的方法的鲁棒性，这里我们也采
用了与基准[19]中训练协议相同的ResNet-10 主干网络。如

## [第 8 页]

表II所示，可以发现我们的模型在域偏移较小的细粒度设
置下表现出明显领先的性能。例如，在CUB 数据集[63]的
5 类5 样本设置下，我们提出的Dara 方法比融合方法
BSR[46]高出8.2%。尽管其他方法在某些特定数据集上也
表现良好，但我们的方法在这些细粒度数据集上表现出稳
健的性能。
表I
5−W AY K−SHOT CLASSIFICATION A 在MINIIMAGENET →BSCD−F SLDATASET.MEAN A 准确率和95%C 置信度I 区间均已R 报告.。上半部
分：在原始设置下训练[19]。下半部分：在使用额外增强数据集的情况下训练。* 表示结果由原始BSCD-FSL 基准[19]报告。A：使用增强后的更大数据集进行学习。L：
在测试查询中使用标签传播。为更好地展示，相同设置下的更高性能已加粗
表II
5−W AY K−SHOT CLASSIFICATION A 准确性在MINIIIMAGENET →F INE−GRAINED BENCHMARK D 数据集.M 上A 准确率和95%C 置信度I
区间R 报告.T 。T 训练S 设置F 遵循O 原始设置[19]在这些T 数据集.†M 上，R 结果由[22]报告。为更好展示，相同设置下更高性能的结果以粗体显示
表III
N−W AY
5−SHOT
CLASSIFICATION
ACCURACY
ON
MINIIMAGENET
→BSCD-FSL
DATASET.
报告了平均准确率和
95% 置信区间。训练设置遵循这些数据集上的原始设置[19]
基于更高维度的跨域测试。为了验证在目标域中面对
更多类别时的泛化能力，我们使用公开代码与三种最新方
法[19],[23],[46]进行了性能对比。表III展示了在BSCD-FSL
数据集上的N 维5 样本设置。对于包含类别少于10 个的
数据集，我们使用所有类别进行跨域测试，记为“-All”。在
此设置下，我们提出的方法Dara 在更高维度上表现出比
现有方法[19],[23],[46]更高的泛化能力。
表四

## [第 9 页]

C. 消融研究
双对齐模块的效果。为了评估我们提出的模块的有效性，
我们在表IV中进行了消融研究，研究了我们提出的两个对
齐模块，即原型特征对齐M P F A和归一化分布M NDA。基
线[19]嵌入表示基础的交叉熵学习，而Ridge 表示使用约束
条件的学习(2)。可以发现，我们的两个模块效果显著，能
够快速将现有知识适应到目标查询中
图5. 在消融我们提出的两个模块的情况下，查询样本到支持样本的距离
得分。蓝色：未使用我们模块时的原始距离。橙色：使用了我们提出的对
齐方法后的距离。
对所提出的归一化D分布A对齐方法进行微调后，对不同统计指标和门控策
略的性能进行了分析。报告了5 种5−S 热A 态W 的准确率及其置信区间。S、Q
分别表示支持集和查询集的统计指标。对原型特征对齐的不同元微调策略的性能进
行了分析。报告了5 种θ优化：优化元学习器主干θ。Z 优化：仅优化原型重投影
权重Z
表V
在最后一行。此外，我们还在图5中展示了查询实例到支持集的距离分数，其中左侧
和右侧子图分别展示了有无我们对齐方法时的特征和分布差距。可以发现，使用我
们的对齐模块（橙色）后的分布距离比原始分布距离要近得多。
不同类型的分布对齐。尽管直觉上认为应采用不同的归一化策略来对齐统计量，
但我们还是对我们提出的分布对齐模块进行了不同的变体实验。如表V所示，我们
固定了门控超参数，所有参数均为1 或0，以模拟传统的批量归一化（BN）和实例
归一化（IN）操作。在从第二行转移查询统计量后，性能相较于目标统计量有了显
著提升。尽管这两种范数特征的平均融合带来了更高的性能，但可学习的门控策略
对最终结果表现出稳定的提升，例如在ISIC 基准数据集上提升了2.4%。
由于我们提出的方法依赖于查询统计数据进行分布对齐，我们在表V底部对我
们提出方法的三种变体进行了实验：1）S+Q-1：使用支持统计数据与当前的一个
查询样本；2）S+Q-1×5：使用支持统计数据与每个类别的1 次查询；3）Q-All：
使用所有查询统计数据。从表V中，我们发现使用1 次查询或仅使用当前样本表现
出相当的性能，这验证了我们提出的分布对齐模块的有效性。
表VI
原型特征对齐中不同特征嵌入策略的性能分析。报告了带有置信区间的5-Way
5-Shot 准确率。P：原型重投影。I：实例重校准
表VII
原型对齐的效果。在表VI中，我们以四种不同的方式构建特征嵌入进行了实验。
第一行显示了未进行任何对齐的初始嵌入。从这一初始化开始，结合我们的原型嵌
入P 可以有效地提高快速领域适应能力。此外，在进行实例级重新校准I 后，也可
以取得稳步提升，例如，在ISIC 数据集上，基于较高的基线性能，提升了0.9%。
元微调策略的效果。为了评估我们两阶段微调策略的有效性，我们在表VII中进
行了详细的消融实验。有趣的是，在第一行使用初始化的预训练度量时，仅优化重投
影权重Z 就能使CropDiseases 和EuroSAT 数据集上的准确率提高20% 以上，
与使用参数θ对整个骨干网络进行微调相比，这一训练过程相对轻量。在最后一行进
行联合优化时，我们的模型表现优于仅进行单阶段优化。此外，当将骨干特征θ和重
投影权重Z 作为整体进行联合训练时，由于重投影权重Z 在有限的训练样本上非
常容易过拟合，因此会导致优化效果不佳。因此，我们的元微调策略遵循第三节D
中提出的分阶段训练方式来优化θ和Z。
D. 性能分析
元微调的伪采样策略。元微调的一个明显问题是，来自{T pq, T ps} 的伪查询
样本和伪支持样本被目标查询样本所分隔。因此，在元学习阶段，查询样本和支持样
本的划分比例至关重要。表VIII展示了查询样本与支持样本的不同比例。请注意，5-
shot 设置仅包含5 个学习样本，因此5% 的划分比例不适用。可以发现，随着支持集
样本数量的减少，性能有所提高，尤其是在“困难”数据集上，例如包含医学灰度图像
的ChestX 数据集。此外，无论是从理论上还是经验上发现，查询集和支持集必须不
相交，否则，当
时，W∗= arg minW
的
岭回归将毫无意义
表VIII
5−W AY K−SHOT CLASSIFICATION ACCURACY ON MINIIMAGENET →BSCD−F SLDATASET.MEAN ACCURACIES AND 95%CONFIDENCE
INTERVAL ARE REPORTED THE TRAINING SETTINGS FOLLOW THE ORIGINAL SETTING [19]ON THESE DATASETS. QUERY VS.
SUPPORT: THE PARTITION OF PSEUDO QUERY AND PSEUDO SUPPORT DURING META-FINETUNING. HIGHER PERFORMANCE IN
THE SAME SETTING IS BOLDED FOR A BETTER VIEW

## [第 10 页]

表IX
特征空间中不同分辨率的性能分析。报告了5 路5 次射击的准确率及其置信区间
跨域特征重构的分辨率。在我们的原型特征重构模块中，
我们保持空间分辨率以进行表示学习，而非采用传统的池
化操作。这在表IX中引发了一个有趣的探索。我们观察到，
简单数据集（即CropDiseases）需要密集特征，而复杂数
据集（即ChestX）在稀疏特征下表现更佳。这表明，我们
提出的方法在处理不同难度的数据集时具有适应性。
跨域特征重构的归一化率。原型特征重构中的另一个重
要因素是归一化率，即
此处β表示与重构过程
相关的归一化尺度。如表X所示，归一化过程在训练阶段是
必不可少的，但并不敏感。我们在本工作的所有实验中均
实证性地设定了
。
快速跨域适应的可视化。除了定量验证外，我们还在
图6中对支持样本进行了可视化，以便更好地理解我们的
对齐方法。我们首先展示了两个与自然图像相似的简单数
据集上的支持样本，即[19]中的CropDiseases 和EuroSAT。
可以发现，使用t-SNE 可视化，基线模型和Dara 方法
在这二维空间上均表现出可区分的嵌入，但基线模型在
CropDiseases 数据集上遇到了困难。在第二行，我们展示
了两个困难数据集，即ISIC 和ChestX，它们与自然源数
据的视觉外观差异最大。基线模型采用了与我们的模型相
同的训练协议，但去除了两个对齐模块。这些可视化聚类
示例表明，我们的方法（Dara）在极端领域转移场景中区
分困难实例方面具有强大潜力。
表X
类别簇上的联合分布可视化。为了验证查询样本和支持
样本的联合分布，我们在图7中展示了一个5-way X-shot
设置，并随机选择了三个类别以获得更好的视图。三角形
和圆圈分别表示查询样本和支持样本。除了上述对支持样
本的可视化外，这种联合分布还为在特征空间中对齐查询
样本和支持样本提供了证据。通过所提出的原型特征对齐
（PFA）和归一化分布对齐（NDA）模块可以发现，查询样
本及其对应的支持样本被转化为相同的簇，这对于进一步
的少样本测量具有很大的益处。
E. 局限性和未来工作
尽管该方法已取得了有前景的结果，但值得注意的是，在
跨域设置中仍面临巨大挑战。例如，在难度最高的ChestX
数据集[56]上，最佳模型在5 次设置下的准确率不足30%。
这表明，像ImageNet[52]这样的常识只能为初始化提供合
理的分布，但在某些医学应用中，很难学习到真正的专家
知识。此外，我们探索的设置仍处于N 向K 次学习系统
下，而现实世界的需求往往需要一种自适应的

## [第 11 页]

图6. 5-way 5-shot 支持集嵌入的T-SNE 可视化。基线方法和我们的方法采用相同的训练协议进行训练，而基线方法去除了原型特征和归一化分布
对齐。每种颜色代表一个特定类别。
图7. K-way 支持与查询联合嵌入的T-SNE 可视化。a) 无原型特征对齐（PFA）和归一化分布对齐（NDA）的基线模型。b) 带有PFA 模块的基
线模型。c) 带有PFA 和NDA 模块的本研究模型。
被选中以获得更好的视图。
在学习和推理过程中同时采用X-way 或Y -shot 方法，这
应在未来的工作中进一步探索。我们认为，通过学习与输
入实例高度相关的自适应重投影和对齐策略，可以解决这
一问题。
V. 结论
在本文中，我们提出探索在目标域中只有少量样本可用
的跨域少样本学习问题。与专注于领域泛化的现有方法不
同，我们提出了一种双自适应表示对齐方法，该方法将现
有知识快速适应到目标查询中，该方法由两个基本模块组
成。第一个模块通过微分闭式解，将支持实例和原型重新
投影到目标查询的特征空间，该方法可以在很少的额外参
数下快速进行特征级别的转换。第二个模块引入了一种新
的归一化分布对齐策略，通过计算统计量，将现有基础知
识与目标查询的分布对齐
先验知识。借助这两个高效模块，我们进一步提出了一种渐
进式元学习框架，该框架既约束特征学习的泛化能力，又
同时对最终识别空间进行快速适应。

## [第 12 页]

参考文献
[1] K. He, X. Zhang, S. Ren, and J. Sun, “Deep resid-
ual learning for image recognition,”in Proc. IEEE Conf.
Comput. Vis. Pattern Recognit., 2016, pp. 770-778.
[2] K. Simonyan and A. Zisserman, “Very deep convo-
lutional networks for large-scale image recognition,”2015,
arXiv:1409.1556.
[3] J. Long, E. Shelhamer, and T. Darrell, “Fully convolu-
tional networks for semantic segmentation,”in Proc. IEEE
Conf. Comput. Vis. Pattern Recognit., 2015, pp. 3431-
3440.
[4] J. Redmon, S. Divvala, R. Girshick, and A. Farhadi,
“You only look once: Uniﬁed, real-time object detection,”
in Proc.
IEEE Conf.
Comput.
Vis.
Pattern Recognit.,
2016, pp. 779-788.
[5] E. G. Miller, N. E. Matsakis, and P. A. Viola,“Learning
from one example through shared densities on transforms,”
in Proc.
IEEE Conf.
Comput.
Vis.
Pattern Recognit.,
2000, pp. 464-471.
[6] L. Fei-Fei, R. Fergus, and P. Perona,“One-shot learning
of object categories,”IEEE Trans. Pattern Anal. Mach.
Intell., vol. 28, no. 4, pp. 594-611, Apr. 2006.
[7] B. M. Lake, R. Salakhutdinov, and J. B. Tenenbaum,
“Human-level concept learning through probabilistic pro-
gram induction,”Science, vol. 350, no. 6266, pp. 1332-
1338, 2015.
[8] S.Ravi andH.Larochelle, “Optimization as amodel for
few-shot learning,”in Proc. Int. Conf. Learn. Represen-
tations, 2017.
[9] C. Finn, P. Abbeel, and S. Levine, “Model-agnostic
meta-learning for fast adaptation of deep networks,”in
Proc. Int. Conf. Mach. Learn., 2017, pp. 1126-1135.
[10] Z. Yu, L. Chen, Z. Cheng, and J. Luo, “Transmatch:
A transfer-learning scheme for semi-supervised few-shot
learning,”in Proc.
IEEE Conf.
Comput.
Vis. Pattern
Recognit., 2020, pp. 12 856-12 864.
[11] O. Vinyals, C. Blundell, T. Lillicrap, K. Kavukcuoglu,
and D. Wierstra, “Matching networks for one shot learn-
ing,”in Proc. Adv. Neural Inf. Process. Syst., 2016, pp.
3637-3645.
[12] J. Snell, K. Swersky, and R. Zemel,“Prototypical net-
works for few-shot learning,”in Proc.
Adv.
Neural Inf.
Process. Syst., 2017, pp. 4080-4090.
[13] B. N. Oreshkin,
P. Rodriguez,
and A. Lacoste,
“TADAM: Task dependent adaptive metric for improved
few-shot learning,”in Proc.
Adv.
Neural Inf.
Process.
Syst., 2018, pp. 719-729.
[14] B. Liu et al., “Negative margin matters: Understand-
ing margin in few-shot classiﬁcation,”in Proc. Eur. Conf.
Comput. Vis., 2020, pp. 438-455.
[15] G. S. Dhillon, P. Chaudhari, A. Ravichandran, and S.
Soatto, “A baseline for few-shot image classiﬁcation,”in
Proc. Int. Conf. Learn. Representations, 2019.
[16] Y. Tian, Y. Wang, D. Krishnan, J. B. Tenenbaum, and
P. Isola,“Rethinking few-shot image classiﬁcation: A good
embedding is all you need?,”in Proc. Eur. Conf. Comput.
Vis., 2020, pp. 266-282.
[17] H.-J.Ye,H.Hu,D.-C. Zhan, and F. Sha,“Few-shot learn-
ing via embedding adaptation with set-to-set functions,”in
Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2020,
pp. 8808-8817.
[18] C. Zhang, Y. Cai, G. Lin, and C. Shen, “Deep-
EMD: Few-shot image classiﬁcation with diﬀerentiable
earth mover’s distance and structured classiﬁers,”in Proc.
IEEE Conf. Comput. Vis. Pattern Recognit., 2020, pp.
12200-12210.
[19] Y. Guo et al., “A broader study of cross-domain few-
shot learning,”in Proc. Eur. Conf. Comput. Vis., 2020,
pp. 124-141.
[20] W.-Y. Chen, Y.-C. Liu, Z. Kira, Y.-C. F. Wang, and
J.-B. Huang, “A closer look at few-shot classiﬁcation,”in
Proc. Int. Conf. Learn. Representations, 2019.
[21] C. P. Phoo and B. Hariharan, “Self-training for
few-shot transfer across extreme task diﬀerences,”inProc.
Int.Conf. Learn.Representations, 2021.
[22] H. Liang, Q. Zhang, P. Dai, and J. Lu, “Boosting the
generalization capability in cross-domain few-shot learning
via noise-enhanced supervised autoencoder,”in Proc. IEEE
Int. Conf. Comput. Vis., 2021, pp. 9424-9434.

## [第 13 页]

[23] H. Wang and Z. Deng, “Cross-domain few-shot classi-
ﬁcation via adversarial task augmentation,”in Proc. 13th
Int. Joint Conf. Artif. Intell., 2021, pp. 1075-1081.
[24] L. Bertinetto, J. F. Henriques, P. Torr, and A. Vedaldi,
“Meta-learning with diﬀerentiable closed-form solvers,”in
Proc. Int. Conf. Learn. Representations, 2018.
[25] D. Wertheimer, L. Tang, and B. Hariharan,“Few-shot
classiﬁcation with feature map reconstruction networks,”in
Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2021,
pp. 8012-8021.
[26] Z. Li, F. Zhou, F. Chen, and H. Li,“Meta-SGD: Learn-
ing to learn quickly for few-shot learning,”2017, arXiv:
1707.09835.
[27] D. Rezende et al., “One-shot generalization in deep
generative models,”in Proc. Int. Conf. Mach. Learn.,
2016, pp. 1521-1529.
[28] A. Santoro, S. Bartunov, M. Botvinick, D. Wierstra,
and T. Lillicrap, “Meta-learning with memory-augmented
neural networks,”in Proc. Int. Conf. Mach. Learn., 2016,
pp. 1842-1850.
[29] A. Nichol, J. Achiam, and J. Schulman,“On ﬁrst-order
meta-learning algorithms,”2018, arXiv: 1803.02999.
[30] S. Laenen and L.Bertinetto, “On episodes, prototypi-
cal networks, and fewshot learning,”in Proc. Adv. Neural
Inf. Process. Syst., 2021, pp. 2458124592.
[31] E. Triantaﬁllou, R. S. Zemel, and R. Urtasun, “Few-
shot learning through an information retrieval lens,”in
Proc. Adv. Neural Inf. Process. Syst., 2017, pp. 2252-
2262.
[32] M. Ren et al.,“Meta-learning for semi-supervised few-
shot classiﬁcation,”in Proc. Int. Conf. Learn. Represen-
tations, 2018.
[33] F. Sung, Y. Yang, L. Zhang, T. Xiang, P. H. Torr, and
T. M. Hospedales, “Learning to compare: Relation net-
work for few-shot learning,”in Proc. IEEE Conf. Comput.
Vis. Pattern Recognit., 2018, pp. 1199-1208.
[34] S. Tang, D. Chen, L. Bai, K. Liu, Y. Ge, and W.
Ouyang,“Mutual CRFGNN for few-shot learning,”in Proc.
IEEE Conf. Comput. Vis. Pattern Recognit., 2021, pp.
2329-2339.
[35] Z. Zhou, X. Qiu, J. Xie, J. Wu, and C. Zhang,“Binoc-
ular mutual learning for improving few-shot classiﬁcation,”
in Proc. IEEE Int. Conf. Comput. Vis., 2021, pp. 8402-
8411.
[36] Z. Gao, Y. Wu, Y. Jia, and M. Harandi, “Curvature
generation in curved spaces for few-shot learning,”in Proc.
IEEE Int. Conf. Comput. Vis., 2021, pp. 8691-8700.
[37] S. P. Mohanty, D. P. Hughes, and M. Salathé, “Us-
ing deep learning for image-based plant disease detection,”
Front. Plant Sci., vol. 7, 2016, Art. no. 1419.
[38] Y. Chen, W. Li, C. Sakaridis, D. Dai, and L. Van Gool,
“Domain adaptive faster R-CNN for object detection in the
wild,”in Proc. IEEE Conf. Comput. Vis. Pattern Recog-
nit., 2018, pp. 3339-3348.
[39] E. Tzeng, J. Hoﬀman, N. Zhang, K. Saenko, and T.
Darrell, “Deep domain confusion: Maximizing for domain
invariance,”2014, arXiv:1412.3474.
[40] Y. Li, N. Wang, J. Shi, J. Liu, and X. Hou, “Revisit-
ing batch normalization for practical domain adaptation,”
inProc. Int.Conf. Learn.Representations Workshop, 2017.
[41] K.M.Borgwardt,A.Gretton,M. J.Rasch,H.-P.Kriegel,B.
Schölkopf, and A. J. Smola, “Integrating structured bio-
logical data by kernel maximum mean discrepancy,”Bioin-
formatics, vol. 22, no. 14, pp. e49-e57, 2006.
[42] S. Ioﬀe and C. Szegedy,“Batch normalization: Acceler-
ating deep network training by reducing internal covariate
shift,”in Proc. Int. Conf. Mach. Learn., 2015, pp. 448-
456.
[43] H.-Y. Lee, H.-Y. Tseng, J.-B. Huang, M. Singh, and
M.-H. Yang, “Diverse image-to-image translation via dis-
entangled representations,”in Proc. Eur. Conf. Comput.
Vis., 2018, pp. 35-51.
[44] J. Hoﬀman et al., “CyCADA: Cycle-consistent ad-
versarial domain adaptation,”in Proc. Int. Conf. Mach.
Learn., 2018, pp. 1989-1998.
[45] M.-Y. Liu et al., “Few-shot unsupervised image-to-
image translation,”in Proc.
IEEE Int.
Conf.
Comput.
Vis., 2019, pp. 10 551-10 560.

## [第 14 页]

[46] B. Liu, Z. Zhao, Z. Li, J. Jiang, Y. Guo, and J. Ye,
“Feature transformation ensemble model with batch spec-
tral regularization for cross-domain fewshot classiﬁcation,”
2020, arXiv: 2005.08463.
[47] H.-Y. Tseng, H.-Y. Lee, J.-B. Huang, and M.-H. Yang,
“Cross-domain few-shot classiﬁcation via learned feature-
wise transformation,”in Proc. Int. Conf. Learn. Repre-
sentations, 2020.
[48] P. Li, S. Gong, C. Wang, and Y. Fu, “Ranking dis-
tance calibration for cross-domain few-shot learning,”in
Proc. IEEEConf.Comput. Vis. Pattern Recognit., 2022,
pp. 9099-9108.
[49] D. Das, S. Yun, and F. Porikli, “ConFeSS: A frame-
work for single source cross-domain few-shot learning,”in
Proc. Int. Conf. Learn. Representations, 2021.
[50] Y. Xu, L. Wang, Y. Wang, C. Qin, Y. Zhang, and Y.
Fu, “MemREIN: Rein the domain shift for cross-domain
few-shot learning,”in Proc. 31st Int. Joint Conf. Artif.
Intell., 2022, pp. 3636-3642.
[51] A. Islam, C.-F. R. Chen, R. Panda, L. Karlinsky, R.
Feris, and R. J. Radke, “Dynamic distillation network for
cross-domain few-shot recognitionwith unlabeled data,”in
Proc. Adv. Neural Inf. Process. Syst., 2021, pp. 35843595.
[52] J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, and
L. Fei-Fei, “ImageNet: A large-scale hierarchical image
database,”in Proc. IEEE Conf. Comput. Vis. Pattern
Recognit., 2009, pp. 248-255.
[53] P.Helber, B. Bischke,A.Dengel, andD. Borth, “Eu-
roSAT:Anovel dataset and deep learning benchmark for
land use and land cover classiﬁcation,”IEEE J. Sel. Top-
ics Appl. Earth Observ. Remote Sens., vol. 12, no. 7, pp.
2217-2226, Jul. 2019.
[54]
P.Tschandl,C.Rosendahl,
andH.Kittler,
“The-
HAM10000 dataset, a large collection of multi-source der-
matoscopic images of common pigmented skin lesions,”Sci.
Data, vol. 5, no. 1, pp. 1-9, 2018.
[55] N.Codella et al.,“Skin lesion analysis towardmelanoma
detection 2018:A challenge hosted by the international skin
imaging collaboration (ISIC),”2019, arXiv: 1902.03368.
[56] X.Wang,Y. Peng, L. Lu, Z. Lu,M.Bagheri, andR.M.
Summers,
“ChestXray8:
Hospital-scale
chest
X-ray
database and benchmarks on weaklysupervised classiﬁca-
tion and localization of common thorax diseases,”in Proc.
IEEE Conf. Comput. Vis. Pattern Recognit., 2017, pp.
2097-2106.
[57] K. Tanwisuth et al., “Aprototype-oriented framework
for unsupervised domain adaptation,”inProc.Adv.Neural
Inf.Process. Syst., 2021, pp. 1719417208.
[58] X. Yue et al.,
“Prototypical cross-domain self-
supervised learning for fewshot unsupervised domain adap-
tation,”in Proc. IEEE Conf. Comput. Vis. Pattern Recog-
nit., 2021, pp. 13 834-13 844.
[59] H. Nam and H.-E. Kim, “Batch-instance normaliza-
tion for adaptively style-invariant neural networks,”in Proc.
Adv. Neural Inf. Process. Syst., 2018, pp. 2558-2567.
[60] D. Ulyanov, A. Vedaldi, and V. Lempitsky, “Instance
normalization: The missing ingredient for fast stylization,”
2016, arXiv:1607.08022.
[61] J.-F. Yeh, H.-Y. Lee, B.-C. Tsai, Y.-R. Chen, P.-
C. Huang, and W. H. Hsu, “Largemarginmechanismand
pseudo query set on cross-domain few-shot learning,”2020,
arXiv: 2005.09218.
[62] J. Krause, M. Stark, J. Deng, and L. Fei-Fei, “3D
object representations for ﬁne-grained categorization,”in
Proc. IEEE Int. Conf. Comput. Vis. Workshops, 2013,
pp. 554-561.
[63] C.Wah, S. Branson, P.Welinder, P. Perona, and S. Be-
longie, “The CaltechUcsd birds-200-2011 Dataset,”Cal-
ifornia Inst.
Technol., Pasadena, CA, USA, Tech.
Rep.
CNS-TR-2011-001, 2011.
[64] G. Van Horn et al., “The inaturalist species classiﬁca-
tion and detection dataset,”in Proc. IEEE Conf. Comput.
Vis. Pattern Recognit., 2018, pp. 8769-8778.
[65] B. Zhou, A. Lapedriza, A. Khosla, A. Oliva, and A.
Torralba, “Places: A 10 million image database for scene
recognition,”IEEE Trans. Pattern Anal. Mach. Intell.,
vol. 40, no. 6, pp. 1452-1464, Jun. 2018.

## [第 15 页]

Yifan Zhao（IEEE 会
员）于2016 年7 月获得哈尔滨工业大学学士学
位，2021 年10 月获得北京航空航天大学计算机
科学与工程学院博士学位。他目前在中国北京的
北京大学计算机学院担任博士后研究员。他的研
究方向包括计算机视觉和图像/视频理解。
Tong Zhang 目前就读
于北京航空航天大学计算机科学与工程学院虚拟
现实技术与系统国家重点实验室，攻读硕士学位。
他的研究方向包括计算机视觉和图像处理。
Jia Li（IEEE 高级会员）
于2005 年获得清华大学学士学位，2011 年获得
中国科学院计算技术研究所博士学位。他现任中
国北京北航大学计算机科学与工程学院正教授。
他作为作者或合著者在IEEE Transactions on
Pattern Analysis and Machine Intelligence、In-
ternational Journal of Computer Vision、IEEE
Transactions on Image Pro 等期刊和会议上发
表了100 多篇技术文章
cessing, CVPR 和ICCV。他的研究兴趣包括计
算机视觉和多媒体大数据，特别是视觉内容的理解和生成。自2019 年起，
他获得了中国国家自然科学基金优秀青年研究基金的支持。他还入选了北
京新星计划（2017 年），并曾获得中国电子学会二等奖（2018 年）、中
国科学院（2012 年）和北京市教育委员会（2012 年）颁发的两篇优秀博
士论文奖，以及中国教育部一等奖（2010 年）。他是IET Fellow，也是
ACM、CIE 和CCF 的高级会员。
田永红（IEEE Fellow）现
任中国北京大学电子与计算机工程学院院长、计算
机学院博雅特聘教授，同时担任中国深圳鹏城实验
室人工智能研究部副主任。他的研究方向包括神经
形态视觉、分布式机器学习和多媒体大数据。他独
立或合作撰写了300 多篇技术论文，发表于各类
期刊和会议。他曾/现任IEEE 副主编
《视频技术电路与系统汇刊》
（2018.1-
2021.12）、《IEEE 多媒体汇刊》（2014.8-
2018.8）、《IEEE 多媒体杂志》（2018.1-2022.8）
和《IEEE Access》（2017.1-2021.12）。他共同发起了IEEE 国际多媒体
大数据会议（BigMM），并担任BigMM 2015 的技术程序委员会（TPC）
联合主席，还担任IEEE ICME 2015、IEEE ISM 2015 和IEEE MIPR
2018/2019 的技术程序委员会联合主席，以及IEEE MIPR 2020 和
ICME 2021 的总体联合主席。他是CVPR、ICCV、ACM KDD、AAAI、
ACM MM 和ECCV 等十多个会议的技术程序委员会成员。他于2018
年获得中国国家杰出青年科学基金，获得两项国家科学技术奖和中国三项
部级奖项，并获得2015 年EURASIP 图像与视频处理期刊最佳论文奖、
IEEE BigMM 2018 最佳论文奖，以及2022 年IEEE SA 标准奖章和
SA 新兴技术奖。他是CIE 和CCF 的高级会员，也是ACM 的会员。