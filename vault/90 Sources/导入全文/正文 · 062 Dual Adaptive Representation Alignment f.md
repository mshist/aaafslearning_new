---
type: source
title: "全文：Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning"
paper: "[[062 Dual Adaptive Representation Alignment f]]"
source_file: "科研/第三周/Dual_Adaptive_Representation_Alignment_for_Cross-Domain_Few-Shot_Learning.docx"
chars: 71421
created: 2026-11-29
---

# 全文：Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning

> [!warning] 自动抽取
> 由 `tools/ingest_batch.py` 从原件抽取，未校对；公式、表格、图注可能丢失或错位。原件：`科研/第三周/Dual_Adaptive_Representation_Alignment_for_Cross-Domain_Few-Shot_Learning.docx`

## 正文

Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning
Yifan Zhao, Member, IEEE, Tong Zhang, Jia Li, Senior Member, IEEE, and Yonghong Tian, Fellow, IEEE

Abstract—Few-shot learning aims to recognize novel queries with limited support samples by learning from base knowledge. Recent progress in this setting assumes that the base knowledge and novel query samples are distributed in the same domains, which are usually infeasible for realistic applications. Toward this issue, we propose to address the cross-domain few-shot learning problem where only extremely few samples are available in target domains. Under this realistic setting, we focus on the fast adap- tation capability of meta-learners by proposing an effective dual adaptive representation alignment approach. In our approach, a prototypical feature alignment is ﬁrst proposed to recalibrate supportinstances as prototypesandreprojectthese prototypes with a differentiable closed-form solution. Therefore feature spaces of learned knowledge can be adaptively transformed to query spaces by the cross-instance and cross-prototype relations. Besides the feature alignment, we further present a normalized distribution alignment module, which exploits prior statistics of query samples for solving the covariant shifts among the support and query sam- ples. With these two modules, a progressive meta-learning frame- work is constructed to perform the fast adaptation with extremely few-shot samples while maintaining its generalization capabilities. Experimental evidence demonstrates our approach achieves new state-of-the-art results on4CDFSL benchmarks and4ﬁne-grained cross-domain benchmarks.
Index Terms—Adaptive representation alignment, cross- domain, few-shot learning.

I. INTRODUCTION
S
UPERVISED learningwithlarge amounts ofannotateddata
299633927904has undoubtedly achieved success in object recognition [1],

Manuscript received 1 March 2022; revised 20 January 2023; accepted 26 April 2023. Date of publication 3 May 2023; date of current version 5 Septem- ber 2023. This work was supported in part by the National Natural Science Foundation of China under Grants 62132002, 61825101, and 62202010, and in part by the China Postdoctoral Science Foundation under Grant 2022M710212. Recommended for acceptance by Y. Guo. (Y. Zhao and T. Zhang contributed equally to this work.) (Corresponding authors: Jia Li; Yonghong Tian.)
Yifan Zhao is with the School of Computer Science, Peking University, Beijing 100871, China (e-mail: zhaoyf@pku.edu.cn).
Tong Zhang is with the State Key Laboratory of Virtual Reality Technology and Systems, School ofComputer Science and Engineering,Beihang University, Beijing 100191, China (e-mail: tongzhang@buaa.edu.cn).
Jia Li is with the State Key Laboratory of Virtual Reality Technology and Systems, School of Computer Science and Engineering, Beihang University, Beijing 100191, China, and also with the Pengcheng Laboratory, Shenzhen, Guangdong 518055, China (e-mail: jiali@buaa.edu.cn).
Yonghong Tian is with the School of Computer Science, Peking University, Beijing 100871, China, and with the Pengcheng Laboratory, Shenzhen, Guang- dong 518055, China, and also with the School of Electronic and Computer Engi- neering, Peking University Shenzhen Granduate School, Shenzhen, Guangdong 518055, China (e-mail: yhtian@pku.edu.cn).
Digital Object Identiﬁer 10.1109/TPAMI.2023.3272697

[2], semantic segmentation [3] and other computer vision top- ics[4]. However, suchsufﬁcienthigh-qualityannotations are not always available in real-world applications, leading to a huge demand for recognizing objects with few-shot learning [5],[6], [7]. Given sufﬁcient annotated basedata, few-shot recognition aims to distinguish objects with novel concepts with limited samples, which presents great challenges to existing supervised learning systems.
To solve thischallenge,recent works[8],[9],[10]tryto extend thebaseknowledgeto novelconceptsin a meta-learning manner. These works focus on learning a robust meta-learner to extract task-agnosticknowledgeandthenfacilitatethelearningoftarget tasks. For example, Finn et al. [9] propose a Model-Agnostic Meta-Learning (MAML) strategy to learn the initial parameters ofthegeneralizedmodel. Differentfromtheseapproaches, some ideas [11],[12],[13],[14],[15],[16]tend to solve this problem in a metric-learning manner, which focuses on embedding these samples into a measurable space [17], [18]. Representative works propose to construct a Matching Net [11] or cluster the few-shot samples as Prototypes [12],[13]to alleviate the outlier instances during distance measurements. Although impressive progress has been achieved, the few-shot learning setting is based on such two hypotheses: 1) the novel dataset for recog- nition and the base dataset for pretraining are sampled from the same domain; 2) there exists sufﬁcient training samples of base classes in the same domain, which are usually infeasible in realistic industrial applications.
Different from the conventional setting, Cross-Domain Few- Shot Learning (CDFSL) [19] assumes that the pretraining base dataset and the target novel dataset for inference are distributed in different domains, and only few-shot samples in the target domain are available as support set. Prior studies [19], [20] indicate that existing few-shot learning methods fail to gener- alize on this cross-domain challenge, which does not take the huge domain gap into consideration. To tackle this new chal- lenging problem, recent efforts learn to construct a generalized feature embedding to ensure the adaptation to target domains, including adopting self-supervised mechanisms [21] and task space augmentations [22]. Besides, Wang et al. [23] propose a supervised noise encoder-decoder framework to reconstruct the signal of input images, which aims to form a generalized feature representation with fewer information losses. However, these research efforts only focus on the generalization capability of learning models, and the fast adaptation with few samples are less considered, which are more crucial issues in cross-domain few-shot learning.

0162-8828 © 2023 IEEE. Personal use is permitted, but republication/redistribution requires IEEE permission.
See https://www.ieee.org/publications/rights/index.html for more information.

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

statistical
Transform.
↓ 
c) prototypical Feature Alignment d) Dual Representation Alignment
a) Initial Distribution b) Normalized Distribution Alignment

Target Domain

source Domain

Feature Transform. Feature Transform.

source Domain Target Alignment

statistical

Transform.

source Domain
Target Domain
pre trained source
Query Target
support Target
Feasible Joint space
Fig. 1. Motivation of proposed approach. Our proposed approach jointly considers the distribution gap with b) normalized distribution alignment and the feature space shifting with c) prototypical feature alignment, forming d) dual representation alignment in one uniﬁed learning framework.

Keeping this in mind, our key idea is to fast adapt a few target queries to existing learning spaces. As in Fig. 1(a), the initial distribution shows two major problems: 1) domain shift: the source domain and target domain are sampled from two different distributions; 2) covariate shift: as target samples are extremely rare, target queries for testing usually not fallin the inductive space of target support set. To this end, we propose a Dual adaptive representation alignment (Dara) approach, which is composed of two essential alignment modules,i.e., normal- ized distribution alignment and prototypical feature alignment. The ﬁrst normalized distribution alignment in Fig. 1(b) aims to transform the statistics of the source domain aligning with the target domain, hence the query target can be deduced by existing base knowledge. However, although these two distributions are transformed into the same cluster, the huge covariate shift between the query and support targets still exists, which restricts the measurements of novel query classes.
To address this problem, in Fig. 1(c), we propose a prototypi- cal feature alignment module to reproject the support prototypes and target queries into another feature space. Beyond Pro- toNet[12]infew-shotlearning, weﬁrstpresent an instance-level recalibration to alleviate the outliers in each prototype. With these recalibrated prototypes, each support prototype is then reprojected into another space based on its relationship to target queries. This new learning space ensures a differentiable closed- form solution with ridge regression [24], [25] to reduce the covariate shifts between query and support features. Similarly, this feature alignment operation also neglects the divergence between query samples and other learnable knowledge, i.e., pretrained source and target supports. Hence to jointly consider the feature alignment and distribution alignment in Fig.1(d), our proposed Dara approach not only maintains the generalization capabilityofmeta-learners,butfast alignsthebaseknowledgeto thequerytargetbased on itscharacteristicsandrelationsbetween them. Moreover, our approach shows robust adaptation ability

on different domains with various levels of similarity to natural images.
Contributions of this paper are summarized as:
1) We propose a novel Dual adaptive representation align- ment(Dara)approachfor cross-domainfew-shotlearning, which exploits the fast adaptive alignment based on the characteristics and relations of target queries and base training knowledge.
2) We propose a normalized distribution alignment module to align statistics of the source domain with the target domain, and a prototypical feature alignment module to reproject the support and query samples into the same learning space.
3) We present a progressive meta-learning framework for cross-domain few-shot tasks, and conduct extensive ex- periments to demonstrate the robust adaptation capability of our model on diverse levels of benchmarks.
The remainder of this paper is organized as follows: Section II reviews related works and Section III describes the proposed dual adaptive representation alignment approach. Qualitative and quantitative experiments are reported in Section IV. Sec- tion Vﬁnally concludes the paper.
II. RELATED WORK
A. Few-Shot Learning
Recent studies solve this important problem from two differ- ent aspects: meta-learning [8], [9], [26], [27], [28], [29], [30] and metric learning manners [11], [12], [13], [31], [32], [33]. Meta-learning based models aims to learn a meta-learner for task agnostic knowledge and then facilitate the learning of target tasks. Some pioneer works [8], [27], [28] adopt the recurrent scheme for encoding the few labeled images of novel classes. For example, Rezendeet al. [27]develop a generative algorithm for sequentialgenerationandinferencebased on theprinciplesof feedback and attention mechanisms, which demonstrate the ef- fectiveness andfeasibilityof one-shotgeneration. Tangetal.[34] introduce the conditional random ﬁeld to graph neural models, which helps to implement dependencies in the meta-learning procedure. Other works [9], [29] propose the model-agonistic meta-learning algorithms which explicitly train the learning model with a limited number of gradient steps, showing the ability for fast adaptation on new novel tasks.
Another line of works [11], [12], [13], [31], [32], [33] tends to solve the few-shot learning task with metric-learning techniques, which constructs an optimal embedding space for distance measurements [17], [18], [24], [25], [35], [36]. For example, MatchNet [11] encodes the few-shot samples with an LSTM network that maps labeled support set with an un- labelled example. ProtoNet [12] clusters the support samples and forms an average feature vector as prototypes to alleviate the outliers. Further advanced improvements [33] propose to model a relationship between the query and support samples in the end-to-end network optimization, while TADAM [13] constructs a task-dependent metric for adaptive measurement based on clustered prototypes. Zhang et al. [18] adopt the earth mover’s distance as the metric for computing the structure distance between dense image-level representations. Ravi et

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

al. [8]propose an LSTM-based meta-learner to learn the exact optimization algorithm for providing a general initialization for the main learning network. In this paper, we follow the metric learning-based methods to generate adaptive prototypes, which can alleviate the overﬁtting and quickly adapt to generalize on novel classes.

B. Domain Adaptation
Deep neural networks trained on the data of source domains face challenges when applied to the target domains. Methods to solve this problem can be divided into two groups. The ﬁrst group of methods [38], [39], [40] tends to solve this problem based on thediscrepancy ofdifferentdomains, whiletransferring the statistics or network architectures to the target domain. Tzeng et al. [39]propose a Maximum Mean Discrepancy [41] (MMD) loss constraints to maximize the domain confusions while minimizing the classiﬁcation error at the same time. Li et al. [40]propose to recalculate the batchnorm [42] layer to shift the feature-wise distribution to the target domains. The second group of methods [43], [44], [45] learns to simulate the target domain with training samples of source domains. Hoffman et al. [44] propose to solve this problem with adversarial training to maintain the cycle-consistency of different domains. Besides, Liu et al.[45]propose to conduct the image-to-image translation with only few-shot learning samples in an adversarial manner.

C. Domain Problems in Few-Shot Learning
Few research efforts [19], [21], [46], [47], [48], [49], [50], [51]have paid their attention to the domain shifting problems in few-shot learning. Tsenget al.[47]construct feature-wise trans- formations to learn a generalized distribution that can adapt to any unseen domains. Cross-Domain Few-Shot Learning [19]is introduced as a challenge and establishes the BSCD-FSL bench- mark with a collection of various datasets, where the base and novel classes are drawn from different domains and span over plant diseases, satellite, and medical images. With this new chal- lenging problem, several works [19],[20],[21],[22] show that existingfew-shotmethodsfailtogeneralize onthis cross-domain task. Phoo et al. [21] propose a self-training procedure with unlabeled data from target domains, which constructs a teacher model with distillation techniques. Islam et al. [51] propose a dynamic distillation-based approach that uses the unlabeled data to learn cross-domain feature representations. While Xu et al. [50] also focus on the distillation method with a memorized and restitution strategy for discriminative information learning. However, these existing techniques [19],[21] do not regularize the task learning with well-distributed hyper-planes, and neglect the domain shifts of source domains [52] for pretraining and target domains [37],[53],[54],[55],[56]for inference, leading to an incomplete usage of existing network knowledge.

D. Discussions and Relations
As aforementioned, this paper focuses on the cross-domain few-shot learning problem, which assumes that: 1) the source knowledge and inference query samples are from two distinct

distributions, and 2) there only exists limited samples in the target domains. Existing few-shot learning works, e.g., Pro- toNet [12], MatchNet [11], are theoretically based on the hy- pothesis that the base samples and query samples are sampled from the same distribution, which neglects to discover the do- main shifts in real applications. Besides these few-shot learning methods, this cross-domain problem also stands at a different perspective from other domain adaptation settings [38], [57], including the few-shot domain adaptation [58], which learns with limited labels but sufﬁcient samples in target domains. To solve this less-explored task, we propose a novel dual adap- tive representation alignment approach, which focuses on the adaptation ability by utilizing two fast transformation cues: the feature-wiserelationshipbetweenthe query andsupport samples and the distribution gap among query samples and existing knowledge.

III. METHOD
In this section, we introduce a dual adaptive representation alignment approach for cross-domain few-shot learning, which iscomposedoftwo essentialmodulesinthreelearningstages. As inFig.2, weﬁrstpresent a prototypicalfeature alignmentmodule in Section III-B torecalibrate the sample features within each prototype and toreproject the prototypes by their relationship to query features. Besides this improvement, we then introduce a normalized distribution alignment module in Section III-C to shift the base knowledge to target queries. With these two effective modules, in Section III-D, we present a progressive meta-learning framework to optimize this learning process for fast adaptation.

A. Problem Formulation
Cross-domain few-shot learning problem is derived from the basic few-shot learning setting, which aims to recognize novel concepts based on the existing base knowledge. Let X andY de- note the image space and label space and (x, y) ∈ X × Ybe the input and its corresponding label. The major difference between these two tasks is that the cross-domain setting assumes that the target novel samples and base samples are distributed in two different domains,i.e., (xs , ys ) ∈ S , (xt , yt ) ∈ Tand P(S) P(T) with distribution function P. Based on the learning of source domain S, the target domain T = {Ts , Tq } is further divided into two sub-tasks for support Ts and query distribution Tq , where sample pairs are notated as {xts , yts {xtq , ytq from Yts. Following the original work[19], the learning process follows a meta-learning trend with an N-way K-shot labeled subset for support, which is available for target domain tuning, and then constructs a generalized representation to measure the distance of M query samples.

B. Prototypical Feature Alignment
Given the input samples x with a meta-learning feature extractor F = Φ(x) ∈ RW ×H×C, the most common way for measuring the distance of query and support samples is to form

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

Fig. 2. Proposed dual adaptive representation alignment approach consists of two essential modules: 1) prototypical feature alignment exploits the relations across different instances and prototypes for reprojecting learned features and target queries into the same space; 2) normalized distribution alignment focuses on transforming the statistical priors of query knowledge to alleviate the distribution gap between support and query samples. Source domain: miniImageNet[11]. Target domain: CropDiseases [37]for illustration.

prototype embedding [12]. Prototype networks ﬁrst aggregate the support samples of the nth category as a uniﬁed cluster Pn = query samples and category prototypes.
Instance-Level Feature Recalibration. Meta-learning meth- ods follow anepisodictrainingprocedure,inwhich samples sup- portand query instancesfrom a large-scaledataset,which can be deemed as a uniformed distribution space and shows strong gen- eralization capability. However, in this cross-domain setting, the learnable samples in the target domains Ts are extremely lim- ited, e.g., only 25 samples for 5-way 5-shot learning. This would leadto an obviousissue:duringtheﬁnetuning on targetdomains, learning systems always construct ﬁxed prototypes using all these limited supported samples, and outlier samples would cause a severe inductive bias in the gradient descent process.
To this end, in Fig. 3, we ﬁrst establish a meta-ﬁnetuning strategy and ran~dom~ly split target support samples Ts into two parts, Ts = {Tps , Tpq } for pseudo support and pseudo query in each episode. Each set follows~ the standard way-shot task split, i.e., N-way Kps-shot for Tps. In this manner, we then introduce an adaptive instance-level feature recalibration oper- ation to reweight each sample based on the overall similarities to other samples:

An,i = ~ nxn,Σi, , F = Φ(x),
|Tps |
|Tps | k=1
Pn = ~1 Σ Ak · Fn,k, n = 1 . . . N, (1)

Fig. 3. Illustration of Prototypical Feature Alignment (PFA) module. Our PFA module ﬁrst exploits the instance-wise relationshipstorecalibrate different support samples and conducts a closed-form regression by the relations among query and support prototypes.

where each feature Fn,i is vectorized with the size of R1×WHC . In (1), A ∈ RN ×Kps is the adaptive weight calculated by the similarity scores of one instance to others in the pseudo support set. Despite its simplicities, this operation can easily construct a pair-wise relationship andrecalibrate the instances for correct prototypes.
Prototypical Feature Reprojection. After obtaining the estab- lished prototypes, the standard way is to measure the distance between query samples and support prototypes. As the samples are very limited in the target domain, there usually exists a covariant shift between support and query samples. Hence our goal is toreproject the prototypes to another measuring space where the query samples are also distributed. Following this idea, we introduce the differentiable regression manner to build

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

reprojection matrices W ∈ RR×KR, R = W × H for learning this embedding. Pioneer works [24], [25] have shown their effectiveness by using a closed-form solution for prototypical reprojection,whichperformsthe conventionalRidge regression:
W∗ = arg min ||WPi − Q||2 + λ||W||2 , (2)
W
where Q = Φ(xpq ) ∈ RR×C denotes the extracted features of pseudo query samples xpq by the same meta-learner. Follow- ing [25], we keep the spatial dimension R of feature maps for learning a concrete reprojection. With closed-form solution for
(2), prototypes ˆP are reprojected as:
ˆP = W∗P = QPT (PPT + λI)−1P ∈ RKR×C . (3)
This means the projection for each prototype is constrained by two factors: the distribution space of query feature Q and the regularization term controlled by λ . ~
Given random pseudo~query samples xpq ∈ Tpq and pseudo support samples xps ∈ Tps in each episode, the overall mea- surementsM(·) with a learnable temperature γ, following[15], [25], can be presented as:
M(W∗Pi, Q) = . (4)
Hence the distance of query feature Q andreprojected proto- types W∗P can beformulated as a probabilitydistribution. With this closed-form solution, our learning objective ﬁrst trains the parameters θ in meta-learners Φ:
arg min θ
E(~Tps ,~Tpq )∼Ts Lm (M(W∗ Φθ (xps ), Φθ (xpq )); ypq ),
(5)
where Lm denotes the meta-learning loss (Stage 1 in Fig. 3), which is a standard cross-entropy loss of N classes.
Duringthispseudoepisodictrainingprocess, themeta-learner
converges with optimized parameters ˆθ to adapt to target do-
mains. However, thereprojection matrices W∗ are still ﬁxed in this meta-ﬁnetuning, which is only the quasi-optimal solution for embedding owing to the matrix inversion operation. We therefore use learnable matrices R(Z) = QZT (ZZT + λI)−1Z instead of the calculated W∗P, and only ﬁnetune thereprojec-
tion prototypes Z with the ﬁxed feature extractor Φˆθ:
arg min
Z
(6)
E(~Tps ,~Tpq )∼Ts Lz (M(R(Z), Φˆθ(xpq )); ypq ),
where Lz is the cross-entropy loss which only optimizes matri- ces Z (Stage 2 in Fig. 3). Different from previous methods [24], [25], the reason for our stage-wise training mechanism is that when jointly optimizing Z and meta-learner Φθ , reprojection prototypes Z ∈ RR×C are only deemed as a special classiﬁca- tion head with MLPs for N categories. Hence we ﬁrst obtain a quasi-optimal reprojection W∗ for learning generalized rep- resentations of meta-learners and then ﬁnetune thereprojection R(Z) to adapt to target domains.
C. Normalized Distribution Alignment
Besides the feature alignment, the other problem for fast domain adaptation is that the query samples are distributed in
131582625623update
18379434279222601434279228061134279233312634279
18103214673816112791025162309643146738工
18103356898222670056898Input
Input C
59500624071713776167496l z面
C

2862525118524BN

statistics
Instance-wise
Normalization
Batch -wise
Normalization
OBN

Batch -wise
Normalization

200580555006254784135817
output
167200489382228207-49187
1152061405213893874853工
1672003339622153133396
B C
a) Batch Normalization
C
b) Batch- Instance Normalization
support Feature Fts Query Feature Ftq

工 B 工
C
1366275257002317927244242449245114167244924569932244924523616234143423616
B C
BN

124063526054346370332107922453611870052245361333512
BN

Instance-wise
Normalization
Batch wise
Normalization

12943411406461467867249491136075620388514153532038851337261227380

B
1337261147206
工
144438511334c)Target Adaptive Normalization
C
Fig. 4. Illustration of different normalization strategies. a) Conventional batch normalization[42]with running statistics. b) BIN[59]with fused batch[42]and instancenormalization[60]. c)Ours:transformingthe statisticsofquery features for support feature space, while learning an feature-related gating strategy.

differentsubspaces frombothtargetsupportand source samples. As the available instances in target domains are extremely lim- ited, conducting distribution alignments using learning methods would also lead to severe overﬁtting issues. Hence we propose a target adaptive normalization by directly learning statistic priors from query samples.
Preliminaries. Conventional Batch Normalization (BN) [42] or InstanceNormalization(IN)[60]follows a minibatchlearning trend, which constrains feature distributions to a standard space. Let F ∈ RB×W/ H/ ×C/ denote the input feature of certain layer for easy notation, batch normalization[42]operation in Fig.4(a) has the following form:
FBN = 
F − μBN
√σ2BN + ∈ ,
μBN = Σb1 1 1 Fb,c,w,h ∈ RC/ ,
σ2BN = Σb=1 (Fb,c,w,h − μBN )2 . (7)
Similarly, Instance Normalization (IN) [60]is proposed to learn the per-instance statistics, whose mean μIN and σIN are calcu- lated over the resolution dimensions:
μIN = 1 1 Fb,c,w,h ∈ RB×C/ ,
σ2IN = 1 1 (Fb,c,w,h − μIN )2 . (8)

 

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

In this manner, the instance-wise style differences are also removed inIN operation, resultingin a better measurablefeature FIN for classiﬁcation. Hence BIN [59]in Fig. 4(b)is proposed to balance the style-invariant features (IN) and the style-related features (BN):
FBIN = α · FIN +(1 − α) · FBN , (9)
where α ∈ [0, 1] to balance this fusion operation and the follow- ing afﬁneweights are omitted for easy notation.
Target Adaptive Normalization. Although BIN [59] has en- hanced style-invariant features for classiﬁcation embedding, the query samples are usually distributed in different subspaces which diverge hugely from the support ones. This covariant shift is very hard to obviate by existing domain generalization techniques. To this end, our goal is to transform the distribution of target support Fts to align with the query ones Ftq , based on statistics of query features:

whereσ(·),μ(·) denotecalculatingthe mean and variancestatis- tics ofinputfeatures. Moreover, as IN andBNplaydifferentroles across different datasets and even instances, hence in Fig. 4(c), we propose to learn the adaptive function τ(·) to balance the fusion weight:
~tsH TAN
= (1 − τ(w; Fts )) · NTBN (Fts ; Ftq )
(11)
+ τ(w; Fts ) · NTIN (Fts ; Ftq ).
Thisformulaconstraintsto learn anadaptive fusion strategyτ(·), which should be learned using target support samples Fts. The typical manner to implement τ(·) is using single parameter w or linear transformation i.e., τ(F) = Sigmoid(w · Pool(F)+ b) with learnable weights w only related to Fts. During the in- ference time f~or different queries, the learnable τ(·) is ﬁxed. The
ﬁnal feature HtsTAN shows two distinct advantages under this
extremefew-shotsetting:1)transformingthesupport samplesto query distributions with the statistic prior guidance; 2) learning an instance-aware fusion to enhance the adaptive representation of different normalization strategies.
D. Progressive Meta-Learning Framework
As illustrated in Fig. 2, in our framework, we summarize the cross-domain few-shot learning process into three progressive procedures.
1) Source domain pretraining: given the large pretraining source dataset,i.e., miniImageNet[11], and let (xs , ys ) ∈ S be any sampled paired data, our aim in this phase is to learn a generalized feature extractor Φθ (·). We ﬁrst randomly initialized base prototypes P for all N base classes, and then conduct the standard learning process following the measurements in previous studies [25] to obtain the generalized network parameter θp.
2) Target domain meta-ﬁnetuning: afterthepretraining stage, the meta-learner Φθ (·) is initialized with pretraining pa- rameters θp. With this feature extractor, we split the target

support samples into the pseudo query and pseudo support to conduct meta-learning on target domains. In this man- ner, weﬁrstperform an instance-levelfeaturerecalibration based on the relationships of support instances. After that, our optimization includes two stages: i) in the ﬁrst stage, we optimize meta-learner parameters θ with a calculated reprojection weight W∗ , which reﬂects the relations of query samplesandsupport samples;ii)inthe secondstage,
the meta-learner are ﬁxed with learned ˆθ and then we
perform optimization on reprojection weights Z.
3) Target domain querying: With the optimized ˆZ and ˆθ,
in the querying phase, we repeat the above feature ex- traction operations and prototypical feature construc- tion operation, and then calculate the statistics of each query instance, i.e., μ(Ftq ),σ(Ftq ). Then we inject the query statistics to embed the support samples for distri- bution normalization. The ﬁnal measurement scores S can be obtained using transformed support and original queries.
With this meta-Learning framework, the existing seen knowl- edge, including statistical prior and network parameters, can be progressively transferred to target queries with few-shot limited samples.

IV. EXPERIMENTS
A. Experiment Settings
Dataset and Benchmarks. Guo et al. [19]ﬁrst setup a Cross- Domain Few-Shot Learning (CDFSL) benchmark. Following this CDFSL benchmark, which spans over different challenges for cross-domain transformation, we adopt 4 standard datasets reﬂecting the real-world applications for few-shot learning: 1) CropDiseases [37]: natural images of agricultural diseases; 2) EuroSAT[53]:satelliteimageswhichcapturedindifferentviews but their colors are still natural; 3) ISIC [54],[55]: skin diseases with lost perspective distortions; 4) ChestX [56]: gray images of different splanchnic diseases which are most dissimilar with the natural images. Note that the above dataset also has huge amounts of unlabelled data in the target domain, which we do not take as unsupervised training data.
For the ﬁne-grained setting of cross-domain few-shot learn- ing, following previous work [22], [23], [47], we also conduct veriﬁcations of model generalization capabilities on the widely- used ﬁne-grained datasets i.e., CUB [63], Stanford-Cars [62], Places[65]and Plantae[64]. Differentfromthedatasetsadopted in CDFSL [19], these ﬁne-grained datasets consist of natural ﬁne-grained categories and share similarities with the pretrain- ing dataset miniImageNet [11].
Evaluation Protocols. For all datasets, we take miniIma- geNet [11] as natural base knowledge for source training data and then use the above datasets for ﬁnetuning. Following prior works[21],[23], we consider1-shot,5-shot,and20-shotsettings with 5-ways for testing, where larger shot numbers would be better learned by supervised training techniques. We follow the benchmark evaluation protocols [19], which simulates 600 independent few-shot episodes, and report the average accuracy with 95% conﬁdence intervals.

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

Algorithm 1: Progressive Meta-Learning.
Input: Source domain data (xs , ys ) ∈ S, Base class num
Ns , target domain support set {xts , yts ×1N ∈ Ts ,
target domain query set {xtq , ytq ∈ Tq .
Output: Meta-learner: θ for feature extractor Φ(·), Z for reprojection in (3), measured Scores S.
1: Init. meta-learner: θ in Φ(·) with random norm
D Source Domain Pretraining
2: Random Init. base prototypes: P ∈ RN s ×R×C 3: for ∀(xs , ys ) ∈ S do
4: Extracte features from meta-learner: Fs = Φ(xs ) ∈ RW ×H×C
5: Calculate M(Fs , P) by (4)
6: Optimize θp , P∗ = arg minθ,P LCE (M(·))
D Target Domain Meta-ﬁnetuning
7: Init. meta-learner Φ(·)θ using θp 8: for ∀{(xts , yts 
9: Split {(xts , yts 
{(xps , yps )} and pseudo query set {(xpq , ypq )}
10: Extracte features Fps , Fpq using Φ(·)θ 11: Recalibrate support set using (1)
12: Calculate W∗ using (2)by Fps , Fpq
13: Calculate pseudo support protos:
Pps = Fpnq,i
14: Reproject pseudo support protos ˆPps by (3) 15: Calculate M(Fpq , ˆPps ) by (4)
16: Optimize ˆθ = arg minθ Lm (M(·; Z)) in (5)with
ﬁxed R(Z) = W∗
17: Optimize ˆZ = arg minZ Lw (M(·; ˆθ)) in (6)with ﬁxed ˆθ
D Target Domain Querying 18: for {(xtq , ytq )} ∈ Tq , {xts , yts 
19: Repeat Step 10 to 13 using optimized ˆθ, ˆZ
20: Calculate query statistics μ(Ftq ),σ(Ftq )
21: Normalize HtsTAN , HtqTAN by (10)
22: Measure scores S of HtsTAN , HtqTAN using (4)
23: return. Measured Scores S of N classes

Implementation Details. To perform a fair comparison with existing works [19], [21], [22], [23], [47], we perform all ex- periments using the same ResNet10 backbone [1] with SGD optimizers in PyTorch framework. We perform a pretraining on miniImageNet [11] with a learning rate of 0.05 and batch size of 64 for 350 epochs, and conduct meta-ﬁnetuning on each target domain for 100 epochs (50 epochs for each stage in Section III-B) with a learning rate of 0.01. The input image resolution is 160 × 160, leading to a small resolution in the ﬁnal feature map,i.e., W = H = 5~.In each meta-ﬁnetuning~ episode, the numbers of pseudo query Tpq and support shots Tps are set as 1 and |Ts | − 1 respectively. For the 1-shot learning setting, we take this labeled sample as both the pseudo query and pseudo support set,which can be deemed as a self-reconstruction pro- cess. Code is available at https://github.com/iCVTEAM/Dara .

B. Comparison With State of the Arts
Vanilla Setting for Cross-Domain Few-Shot Learning. In the benchmark setting without additional data augmentations, ex- isting methods on this CDFSL task can be divided into two categories,i.e., transfer learning methods [19], [46] and meta- learning methods [9], [12], [22], [23]. As reported in Table I, state-of-the-artmethodsforgeneralfew-shotlearning,including ProtoNet [12], MAML [9], have achieved inferior results to learn a generalized embedding when compared to the simple ﬁnetuning strategy [19], e.g., 79% accuracy for ProtoNet while 89%forﬁnetuning on the simpleCropDiseases[37]dataset. This indicates that these state-of-the-art few-shot learning methods performbadfeature extraction onnoveltaskswhenfacing severe domain-shifting issues.
Recent ideas [21], [22], [23] propose to learn robust fea- ture generalization for domain transferring. For example, STARTUP [21] shows a notable higher performance than ex- isting learning methods [19], i.e., 93.02% on CropDiseases, while it takes large amounts of unlabelled samples in the tar- get domain. However, in our view, the target of cross-domain few-shot problems is to exploit the extremely limited samples but not labels in target domains for recognition. Sufﬁcient data in target domains with only a few labels could also be solved by label propagation techniques, which may not be the real focus in real-world applications. In Table I, other works following the original settings, including NSAE [22], TPN-ATA [23] show inferior results than our proposed Dara approach, i.e., 93.32% to95.53%for5-shotsetting. WhileNSAE[22]doesnotconsider the1-shotsetting,which often occurs in some extremescenarios. In this 1-shot setting, our proposed approach outperforms the newest TPN-ATA [23]by 4.8% absolute values, which veriﬁes the adaptation abilities of our approach.
Learning WithAugmented Datasets. Besides the conventional setting,the most straightforwardmanner forfew-shot learning is to extend the small datasets to larger ones, which also shows its effectiveness in some scenarios. To perform fair comparisons with existing methods [22], [46], [48], [49], we exhibit the results of existing methods and our approach in the bottom half in Table I. Following the same data augmentation strategies in [22], [46], [61], our results in the last line show a steady improvementcomparedtothe originalsetting,whichboth shows superior results than state-of-the-art methods. In addition, our approachdoesnot use theauxiliarylabel-propagationtechniques as NSAE [22]and RDC [48], which utilized the predicted query labels for reﬁning the network parameters.
Fine-Grained Classiﬁcation for Cross-Domain Few-Shot Learning. The ﬁne-grained CDFSL task leads to a different challenge when compared to the vanilla setting [19]. It requires the model not only to have the ability for generalization but also the quick adaptation ability to ﬁt the details. To verify the robustness of our proposed approach, here we also adopt the same ResNet-10 backbone following the training protocol in benchmark [19]. As in Table II, it can be found that our model shows clearly leading performance on this ﬁne-grained setting with less domain shifting. For example, in the 5-way 5-shot setting on CUB dataset[63], our proposed Dara approach

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

ZHAO et al.: DUAL ADAPTIVE REPRESENTATION ALIGNMENT FOR CROSS-DOMAIN FEW-SHOT LEARNING 11727

TABLE I
5-WAY K-SHOT CLASSIFICATION ACCURACY ON MINIIMAGENET → BSCD-FSL DATASET. MEAN ACCURACIES AND 95% CONFIDENCE INTERVAL ARE REPORTED.
TOP HALF: TRAINING UNDER THE ORIGINAL SETTING[19]. BOTTOM HALF: TRAINING UNDER USING ADDITIONAL AUGMENTATIONS. * MEANS THE RESULTS ARE
REPORTED BY THE ORIGINAL BSCD-FSL BENCHMARKS [19]. A: LEARNING WITH AUGMENTED LARGER DATASETS. L: USING LABEL PROPAGATION IN TEST
QUERIES. HIGHER PERFORMANCE UNDER THE SAME SETTING IS BOLDED FOR A BETTER VIEW

Dara (ours) 80.740.76 95.320.34 98.58±0.15

65.940.5 79.470.3 -
63.880.84 82.290.60 89.260.43

67.420.80 85.840.54 93.140.30

34.700.4 45.830.3 -
32.660.60 47.220.61 58.630.58

36.420.64 56.280.66 67.360.57

21.670.2 23.600.2 -
23.090.43 26.940.44 33.19土0.46

22.920.40 27.54土0.42 35.950.47

BSR (A) [46] - 93.990.39 98.62±0.15

- 28.200.46 36.720.51

NSAE (A+L) [22] - 96.090.35 99.20±0.14 RD C-FT (A+L) [48] 86.33±0.5 93.550.3 -
Dara (ours) (A) 81.50±0.66 96.230.34 99.21±0.11

71.57士0.5 84.670.3 -
69.39土0.84 87.67土0.54 94.400.27

35.840.4 49.060.3 -
38.490.66 57.540.68 68.430.54

22.270.2 25.480.2 -
22.93土0.40 28.78土0.45 36.20土0.43

TABLE II
5-WAY K-SHOT CLASSIFICATION ACCURACY ON MINIIMAGENET → FINE-GRAINED BENCHMARK DATASETS. MEAN ACCURACIES AND 95% CONFIDENCE
INTERVAL ARE REPORTED. THE TRAINING SETTINGS FOLLOW THE ORIGINAL SETTING[19]ON THESE DATASETS. t MEANS THE RESULTS ARE REPORTED BY[22].
HIGHER PERFORMANCE IN THE SAME SETTING IS BOLDED FOR A BETTER VIEW

BSR [46]t - 57.49±0.72 81.56±0.78 Dara (ours) 35.25土0.57 58.44士2.39 81.38±0.59

50.260.5 65.310.4 -

52.700.83 77.510.65 89.600.43

39.830.4 55.080.3 -

42.080.55 65.40土1.95 79.540.64

57.03士0.5 72.12土0.4 -

51.25土0.58 72.150.43 83.12土0.54

TABLE III
N-WAY 5-SHOT CLASSIFICATION ACCURACY ON MINIIMAGENET →
BSCD-FSL DATASET. MEAN ACCURACIES AND 95% CONFIDENCE INTERVAL
ARE REPORTED. THE TRAINING SETTINGS FOLLOW THE ORIGINAL
63095271045chest x-All
Method
SETTING [19]ON THESE DATASETS

crop Diseases-10
Euros AT-All
IS IC-All

Fine tune [19]
78.040.57
64.250.44
39.560.54
19.180.40
BSR [46]
88.620.41
71.710.50
46.940.56
21.440.43
T PN-AT A [23]
80.970.49
67.61土0.36
37.330.43
17.340.28
Dara (ours)
91.600.36
77.330.38
49.070.57
21.820.46

outperforms the fused method BSR [46] by 8.2%. Despite other works also performing well on some speciﬁc datasets, our approach shows a robust performance on these ﬁne-grained datasets.
Cross-Domain Testing With Higher Ways. To verify the gen- eralization ability when facing more categories in the target domain, we conduct a performancecomparisonwiththreerecent methods [19],[23],[46] with public codes. Table III shows the N-way 5-shot settings on the BSCD-FSL dataset. For datasets that contain less than 10 categories, we use all categories for cross-domain testing, denoted as “-All” . Under this setting, our

TABLE IV
ABLATION STUDIES OF 5-WAY 5-SHOT LEARNING ON THREE BENCHMARKS.
Mpretrain, M PFA, M NDA DENOTES THE SOURCE PRETRAINING,
PROTOTYPICAL FEATURE ALIGNMENT AND NORMALIZED DISTRIBUTION
63262252903ALIGNMENT RESPECTIVELY
63263323578Euros AT
2590937180437Mpretrain MPFA MNDA Crop Diseases 

Baseline [19] - -
87.480.58
75.690.66
43.560.60
Ridge - -
73.830.51
63.18土0.77
36.790.59
Ridge - Mean
92.35土0.46
81.250.57
49.930.60
 
93.550.42
80.130.61
51.700.63
 
95.320.34
85.840.54
56.280.66

proposed method Dara shows high generalization capability in higher ways compared to existing methods [19],[23],[46].
C. Ablation Study
Effect of Dual Alignment Modules. To evaluate the effective- ness of our proposed modules, we conduct an ablation study in Table IVof our proposed two alignment modules i.e., proto- typical feature alignment MPFA , and normalized distribution MNDA . The baseline [19] embedding indicates the vanilla cross-entropy learning, and Ridge denotes learning using con- straintsin (2). It can befound our two modules works effectively and can fast adapt the existing knowledge to the target queries

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

Distrib-utionGap
Feature Gap

Distance scores Distance scores

Fig. 5. Distance scores of query samples to support samples with the ablation of our proposed two modules. Blue: original distance without our module. Orange: with our proposed alignment.

TABLE V
PERFORMANCES ANALYSES OF DIFFERENT STATISTICS AND GATING
STRATEGIES AFTER FINETUNING FOR THE PROPOSED NORMALIZED
DISTRIBUTION ALIGNMENT M NDA . 5-WAY 5-SHOT ACCURACIES WITH
CONFIDENCE INTERVALS ARE REPORTED. S,Q DENOTE THE SUPPORT AND
6954626411569547457790695471056172695471383132statistics (μ,o)
2804986337444S
Q-All Q-All Q-All
51.690.63 51.29土0.61 52.870.66 53.840.64
S+Q-1
S+Q- 1 x 5
55.120.61 55.940.65
Q-All
56.280.66
QUERY STATISTICS RESPECTIVELY

(r,1-T)
crop Diseases
Euros AT

BN (1,0)
93.55土0.42
80.13土0.61
BN (1,0)
94.49土0.39
81.330.63
IN (0,1)
93.660.41
81.730.60
Mean (0.5,0.5)
94.08土0.40
83.750.55

Learn able
94.850.37
84.450.57
Learn able
95.250.33
86.06土0.53

Learn able
95.320.34
85.840.54
6954717856
in the last line. Moreover, we also present the distance scores of query instances to support set in Fig. 5, where the left and right subplots visualize the feature and distribution gap with or without our alignments respectively. It can be found that distributiondistanceswith our alignmentmodules(orangecolor) are much closer than the original ones.
Different Types of Distribution Alignment. Despite the in- tuition for aligning the statistics with different normalization strategies, we have performed different variants of our proposed distribution alignment modules. As in Table V, we ﬁxthe gating hyperparameter with all parameters equaling 1 or 0 for simulat- ing the conventional BN and IN operation. After transferring the query statistics from the second line, the performances show a notable improvement compared to the target statistics. Although the average fusion of these two norm features leads to higherperformance,thelearnable gating strategy shows a steady improvement to ﬁnal results, e.g., 2.4% on the ISIC benchmark dataset.
As our proposed method relies on the querying statistics for distribution alignment, we conduct experiments onthree variants of our proposedmethodatthebottom ofTableV:1)S+Q-1:using support statistics with the current one query sample; 2)S+Q-1 × 5: using support statistics with 1-shot query per class; 3)Q-All: using all query statistics. From TableV, weﬁndthatusing1-shot or only current samples shows comparative performance, which veriﬁes the effectiveness of our proposed distribution alignment module.

TABLE VI
PERFORMANCES ANALYSES OF DIFFERENT FEATURE EMBEDDING STRATEGIES
FOR THE PROTOTYPICAL FEATURE ALIGNMENT. 5-WAY 5-SHOT ACCURACIES
WITH CONFIDENCE INTERVALS ARE REPORTED. P: PROTOTYPICAL
REPROJECTION. I: INSTANCE RECALIBRATION
71060138589
7106019762436.790.59 51.690.63 55.400.65 56.28土0.66
244809316420MNDA Feature Embedding crop Diseases Euros AT Is irc

In it.
73.830.51
63.180.77
P
93.550.42
80.130.61
P
95.250.35
85.460.52
I + P
95.320.34
85.84土0.54
7106021210
TABLE VII
PERFORMANCES ANALYSES OF DIFFERENT META FINETUNING STRATEGIES
FOR THE PROTOTYPICAL FEATURE ALIGNMENT. 5-WAY 5-SHOT ACCURACIES
WITH CONFIDENCE INTERVALS ARE REPORTED. θ OPT.: OPTIMIZING THE
META-LEARNER BACKBONES θ . Z OPT.: ONLY OPTIMIZING THE
PROTOTYPICAL REPROJECTION WEIGHT Z
71060142892
Datasets
Meta strategy

Z Opt.
crop Diseases
Euros AT

73.830.51
63.180.77
36.790.59

94.420.38
83.94土0.56
53.26土0.60

94.870.40
85.200.51
55.90土0.63

95.320.34
85.84土0.54
56.280.66

Effect of Prototypical Alignment. In Table VI, we conduct experimentswithfourdifferent manners for constructingfeature embedding. The ﬁrst line shows the initial embedding without any alignments. Starting from this initialization, incorporating
our prototypical embedding P shows an effective improvement for fast domain adaptation. In addition, after performing the instance-level recalibration I, steady improvements can also be made, e.g., 0.9% on ISIC based on the high baseline perfor- mance.
Effect of Meta-Finetuning Strategies. To evaluate the effec- tiveness of our two-stage ﬁnetuning strategy, we conduct a detailed ablation in Table VII. Interestingly, with the initial- izedpretrained measurements in the ﬁrst line, only optimizing the reprojection weights Z would lead to over 20% accuracy improvement on CropDiseases and EuroSAT dataset, which is relatively lightweight for training compared to ﬁnetuning the whole backbone network with parameters θ . With the joint optimization in the last line, our model shows a better perfor- mance than solely conducting the one-stage optimization. In addition, when taking the backbone features θ andreprojection weights Z as a holistic part for joint training, it would lead to bad optimizations due to the reprojection weights Z being very easy to overﬁt on the limited training samples. Hence our meta-ﬁnetuning strategy follows a stage-wise training manner for optimizing θ and Z, which is proposed in SectionIII-D.
D. Performance Analysis
Pseudo Sampling Strategies for Meta-Finetuning. One ob- vious issue for meta-ﬁnetuning is~ that~ the pseudo query and pseudo support samples from {Tpq , Tps } are partitioned by the target query samples. Hence the partition rate of query and support samples are thus important in the meta-learning

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

ZHAO et al.: DUAL ADAPTIVE REPRESENTATION ALIGNMENT FOR CROSS-DOMAIN FEW-SHOT LEARNING 11729

TABLE VIII
5-WAY K-SHOT CLASSIFICATION ACCURACY ON MINIIMAGENET → BSCD-FSL DATASET. MEAN ACCURACIES AND 95% CONFIDENCE INTERVAL ARE REPORTED.
THE TRAINING SETTINGS FOLLOW THE ORIGINAL SETTING[19]ON THESE DATASETS. QUERY VS. SUPPORT: THE PARTITION OF PSEUDO QUERY AND PSEUDO
SUPPORT DURING META-FINETUNING. HIGHER PERFORMANCE IN THE SAME SETTING IS BOLDED FOR A BETTER VIEW

383609165744104166058086Query vs. support {Tpa,Tps}

{5% 95%}
N/A 98.58土0.15
N/A 93.14土0.30

N/A 35.95土0.47
{20% 80%}
95.320.34 98.570.15
85.840.54 92.11土0.33
56.28土0.66 69.120.57
27.540.42 34.79土0.46
{40% 60%}
94.900.37 98.27土0.17
85.460.56 91.850.33
56.03土0.67 68.100.59
27.030.43 34.200.50
{60%,40%}
95.020.36 98.180.19
85.140.55 92.040.33
56.050.64 68.120.58
26.900.43 33.600.47
{80%,20%}
94.720.36 98.130.19
84.15土0.56 91.50土0.33
54.710.61 68.030.59
26.430.44 33.16土0.47

TABLE IX
PERFORMANCES ANALYSES OF DIFFERENT RESOLUTIONS IN FEATURE SPACE.
6979224584169792440125chest x
R
11508031842127.570.44 27.450.44 27.540.42 26.340.43 26.000.43
4079045079175-WAY 5-SHOT ACCURACIES WITH CONFIDENCE INTERVALS ARE REPORTED

crop Diseases
Euros AT

93.27土0.42
84.800.50
53.950.67
94.33土0.41
85.450.53
55.500.61
95.320.34
85.84土0.54
56.280.66
95.350.35
85.050.56
55.970.66
95.380.35
84.480.54
56.070.69
6979317088
phase. Table VIII exhibits the different rates of query samples vs. support samples. Note that the 5-shot setting only consists of 5 samples for learning, thus the 5% partition is not applicable. It can be found that with fewer samples as the support set, the performance shows an improvement, especially on the “hard” dataset, e.g., ChestX dataset with medical gray images. More- over, as discovered both theatrically and empirically, the query and support set must be disjointed, otherwise, the Ridge Re- gression of W∗ = arg minW ||WPi − Q||2 + λ||W||2 would be meaningless when P ≡ Q.
Resolutions for Cross-Domain Feature Reconstruction. In our prototypical feature reconstruction module, we maintain the spatial resolutions for representation learning instead of the conventional pooling operation. This leads to an interesting exploration in Table IX. It is observed that easy dataset (i.e., CropDiseases) requires dense features while the difﬁcult dataset (i.e., ChestX) shows better performance with sparse features. This indicates that our proposed method is adaptive when tack- ling datasets with different difﬁculties.
Normalization Rate for Cross-Domain Feature Reconstruc- tion. The other important factor in prototypical feature recon- struction is the normalization rate, i.e., λ = denotes the normalization scales related to the reconstruction process. As in Table X, the normalization process is indispens- able but not sensitive during the training phase. We empirically set β = 1 for all experiments in this work.
Visualization for Fast Cross-Domain Adaptations. Besides the quantitative veriﬁcations, we also conduct a visualization of support samples in Fig.6for a better understanding of our align- ment approach. We ﬁrst exhibit the support samples on two easy datasets which share similarities with the natural images, i.e., CropDiseases and EuroSAT in [19]. It can be found that both baseline and Dara approach shows distinguishable embedding on this 2-dimension space using t-SNE visualization, but the

TABLE X
PERFORMANCES ANALYSES OF DIFFERENT NORMALIZATION RATES
λ = β . 5-WAY 5-SHOT ACCURACIES WITH CONFIDENCE INTERVALS
63906231923Normalization Rate
2703677322385ARE REPORTED

crop Diseases
Euros AT

β = 0
95.030.38
82.380.50
55.450.63
-70859570682-39562974936
95.010.36
84.490.52
56.090.64
β = 1
95.320.34
85.840.54
56.280.66
β = 10
95.270.35
85.540.52
55.990.68

baseline model faces difﬁculties on the CropDiseases dataset. In the second row, we exhibit two difﬁcult datasets,i.e., ISIC and ChestX, whichshow themostdissimilar visual appearances with natural source data. The baseline model denotes the identical training protocol to our model but removes the two alignment modules. These visualized cluster exemplars show that our approach (Dara) has a strong potential for distinguishing hard instances in extreme domain-shifting scenarios.
Joint Distribution Visualization on Category Clusters. To ver- ify the joint distribution of both query and support samples, we present a 5-way X-shot setting in Fig. 7with randomly selected three categories for a better view. The triangles and circles represent the query samples and support samples respectively. Besides the visualizations on support samples above, this joint distributionprovides evidencefor aligningthe query andsupport samples in the feature space. It can be found with the proposed prototypical feature alignment (PFA) and normalized distribu- tion alignment (NDA) modules, the query samples, and their referred support samples are transformed into the same clusters, which shows great beneﬁts for further few-shot measurements.

E. Limitations and Future Work
Although promising results have been achieved in this pro- posed approach, it should be noted that the challenges are still huge in the cross-domain setting. For example, the best model performs less than 30% accuracy for the 5-shot setting on the most difﬁcult ChestX dataset [56]. This reveals that common knowledge like ImageNet [52] can only provide a reasonable distribution for initialization, but it is very hard to learn the real expert knowledge in some medical applications. Moreover, the setting we explored is still under the N-way K-shot learning system, while the real-world demands often require an adaptive

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

63626172323a) Euros AT benchmark

Baseline Dara (ours)
c) ISIc benchmark

Baseline Dara (ours)

b) crop Diseases benchmark

Baseline Dara (ours)
d) chest x benchmark

Baseline Dara (ours)

Fig. 6. T-SNE visualization of 5-way 5-shot support set embedding. Baseline and Ours are trained with identical training protocols, while Baseline removes prototypical feature and normalized distribution alignments. Each color represents one speciﬁccategory.

6476-410573crop Diseases

a) Baseline
c) Dara (PFA+NDA)
2474506140611ΔΔ Query Δ sample
 
 

a) Baseline

c)Dara (PFA+NDA)

Fig. 7. T-SNE visualization of K-way support and query joint embedding. a) Baseline without prototypical feature alignment (PFA) and normalized distribution
alignment (NDA). b) Baseline model with PFA module. c) Ours with PFA and NDA modules. K = 3 are selected for better view.

X-way or Y-shot for both learning and inference, which should also be explored in future work. We believe that this could be solved by learning adaptive reprojections and alignment strategies which are highly related to input instances.

V. CONCLUSION
Inthispaper, we proposeto explorethe cross-domainfew-shot learning problems with only a few samples available in the target domain. Different from the existing methods focusing on

domain generalizations, we propose to fast adapt the existing knowledge to the target queries with a dual adaptive repre- sentation alignment approach, which consists of two essential modules. The ﬁrst module focuses on reprojecting the support instances and prototypes to the feature space of target queries by a differential closed-form solution, which can perform a fast feature-wise transformation with few additional parameters. The second module introduces a new normalized distribution alignment strategy that aligns the existing base knowledge to the distribution of target queries by calculating the statistical

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

priors. With these two efﬁcient modules, we further present a progressive meta-learning framework, which constrains the generalization of feature learning and performs a fast adaptation to the ﬁnal recognition space simultaneously.

REFERENCES
[1] K. He, X. Zhang, S. Ren, and J. Sun, “Deep residual learning for image recognition,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2016, pp. 770–778.
[2] K. Simonyan and A. Zisserman, “Very deep convolutional networks for large-scale image recognition,” 2015, arXiv:1409.1556.
[3] J. Long, E. Shelhamer, and T. Darrell, “Fully convolutional networks for semantic segmentation,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2015, pp. 3431–3440.
[4] J. Redmon, S. Divvala, R. Girshick, and A. Farhadi, “You only look once: Uniﬁed, real-time object detection,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2016, pp. 779–788.
[5] E. G. Miller,N. E. Matsakis, and P. A. Viola, “Learning from one example through shared densities on transforms,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2000, pp. 464–471.
[6] L. Fei-Fei, R. Fergus, and P. Perona, “One-shot learning of object categories,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 28, no. 4, pp. 594–611,Apr. 2006.
[7] B. M. Lake, R. Salakhutdinov, and J. B. Tenenbaum, “Human-level con- cept learning through probabilistic program induction,” Science, vol. 350, no. 6266, pp. 1332–1338, 2015.
[8] S. Ravi andH. Larochelle,“Optimization as a modelfor few-shotlearning,” in Proc. Int. Conf. Learn. Representations, 2017.
[9] C. Finn, P. Abbeel, and S. Levine, “Model-agnostic meta-learning for fast adaptation of deep networks,” in Proc. Int. Conf. Mach. Learn., 2017, pp. 1126–1135.
[10] Z. Yu, L. Chen, Z. Cheng, and J. Luo, “Transmatch: A transfer-learning scheme for semi-supervised few-shot learning,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2020, pp. 12 856–12 864.
[11] O. Vinyals, C. Blundell, T. Lillicrap, K. Kavukcuoglu, and D. Wierstra,
“Matching networks for one shot learning,” in Proc. Adv. Neural Inf. Process. Syst., 2016, pp. 3637–3645.
[12] J. Snell, K. Swersky, and R. Zemel, “Prototypical networks for few-shot learning,” in Proc. Adv. Neural Inf. Process. Syst., 2017, pp. 4080–4090.
[13] B. N. Oreshkin, P. Rodriguez, and A. Lacoste, “TADAM: Task dependent adaptive metric for improved few-shot learning,” in Proc. Adv. Neural Inf. Process. Syst., 2018, pp. 719–729.
[14] B. Liu et al., “Negative margin matters: Understanding margin in few-shot classiﬁcation,” in Proc. Eur. Conf. Comput. Vis., 2020, pp. 438–455.
[15] G. S. Dhillon, P. Chaudhari, A. Ravichandran, and S. Soatto, “A baseline for few-shot imageclassiﬁcation,” in Proc. Int. Conf. Learn. Representa- tions, 2019.
[16] Y. Tian,Y. Wang,D. Krishnan,J. B. Tenenbaum, and P. Isola, “Rethinking few-shot image classiﬁcation: A good embedding is all you need?,” in Proc. Eur. Conf. Comput. Vis., 2020, pp. 266–282.
[17] H.-J. Ye,H. Hu,D.-C. Zhan, and F. Sha,“Few-shotlearningvia embedding adaptation with set-to-set functions,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2020, pp. 8808–8817.
[18] C. Zhang, Y. Cai, G. Lin, and C. Shen, “DeepEMD: Few-shot image classiﬁcation with differentiable earth mover’s distance and structured classiﬁers,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2020, pp. 12200–12210.
[19] Y. Guo et al., “A broader study of cross-domain few-shot learning,” in Proc. Eur. Conf. Comput. Vis., 2020, pp. 124–141.
[20] W.-Y. Chen, Y.-C. Liu,Z. Kira, Y.-C. F. Wang, and J.-B. Huang, “A closer look at few-shot classiﬁcation,” in Proc. Int. Conf. Learn. Representations, 2019.
[21] C. P. Phoo and B. Hariharan, “Self-training for few-shot transfer across extremetaskdifferences,”in Proc.Int. Conf. Learn. Representations,2021.
[22] H. Liang, Q. Zhang, P. Dai, and J. Lu, “Boosting the generalization ca- pability in cross-domain few-shot learning via noise-enhanced supervised autoencoder,” in Proc. IEEE Int. Conf. Comput. Vis., 2021,pp.9424–9434.
[23] H. Wang and Z. Deng, “Cross-domain few-shot classiﬁcation via adver- sarial task augmentation,” in Proc. 13thInt. Joint Conf. Artif. Intell., 2021, pp. 1075–1081.

[24] L. Bertinetto,J. F. Henriques,P. Torr, and A. Vedaldi, “Meta-learning with differentiable closed-form solvers,” in Proc. Int. Conf. Learn. Represen- tations, 2018.
[25] D. Wertheimer, L. Tang, and B. Hariharan, “Few-shot classiﬁcation with feature map reconstruction networks,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2021, pp. 8012–8021.
[26] Z. Li, F. Zhou, F. Chen, and H. Li, “Meta-SGD: Learning to learn quickly for few-shot learning,” 2017, arXiv: 1707.09835.
[27] D. Rezende et al., “One-shot generalization in deep generative models,” in Proc. Int. Conf. Mach. Learn., 2016, pp. 1521–1529.
[28] A. Santoro, S. Bartunov, M. Botvinick, D. Wierstra, and T. Lillicrap, “Meta-learning with memory-augmented neural networks,” in Proc. Int. Conf. Mach. Learn., 2016, pp. 1842–1850.
[29] A. Nichol, J. Achiam, and J. Schulman, “On ﬁrst-order meta-learning algorithms,” 2018, arXiv: 1803.02999.
[30] S. Laenen and L. Bertinetto,“On episodes,prototypicalnetworks, andfew- shot learning,” in Proc. Adv. Neural Inf. Process. Syst., 2021, pp. 24581– 24592.
[31] E. Triantaﬁllou, R. S. Zemel, and R. Urtasun, “Few-shot learning through an information retrieval lens,” in Proc. Adv. Neural Inf. Process. Syst., 2017, pp. 2252–2262.
[32] M. Ren etal., “Meta-learning for semi-supervised few-shot classiﬁcation,” in Proc. Int. Conf. Learn. Representations, 2018.
[33] F. Sung, Y. Yang, L. Zhang, T. Xiang, P. H. Torr, and T. M. Hospedales, “Learning to compare: Relation network for few-shot learning,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2018, pp. 1199–1208.
[34] S. Tang, D. Chen, L. Bai, K. Liu, Y. Ge, and W. Ouyang, “Mutual CRF- GNN for few-shot learning,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2021, pp. 2329–2339.
[35] Z. Zhou, X. Qiu, J. Xie, J. Wu, and C. Zhang, “Binocular mutual learning for improving few-shot classiﬁcation,” in Proc. IEEE Int. Conf. Comput. Vis., 2021, pp. 8402–8411.
[36] Z. Gao, Y. Wu, Y. Jia, and M. Harandi, “Curvature generation in curved spaces for few-shot learning,” in Proc. IEEE Int. Conf. Comput. Vis., 2021, pp. 8691–8700.
[37] S. P. Mohanty, D. P. Hughes, and M. Salathé, “Using deep learning for image-based plant disease detection,” Front. Plant Sci., vol. 7, 2016, Art. no. 1419.
[38] Y. Chen, W. Li, C. Sakaridis, D. Dai, and L. Van Gool, “Domain adaptive
faster R-CNN for object detection in the wild,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2018, pp. 3339–3348.
[39] E. Tzeng,J. Hoffman,N. Zhang,K. Saenko, and T. Darrell, “Deep domain confusion: Maximizing for domain invariance,” 2014, arXiv:1412.3474.
[40] Y. Li,N. Wang,J. Shi,J. Liu, and X. Hou, “Revisiting batch normalization forpracticaldomainadaptation,”in Proc.Int. Conf. Learn. Representations Workshop, 2017.
[41] K.M. Borgwardt,A. Gretton,M.J.Rasch,H.-P. Kriegel,B. Schölkopf, and
A. J. Smola, “Integrating structured biological data by kernel maximum mean discrepancy,” Bioinformatics, vol. 22, no. 14, pp. e49–e57, 2006.
[42] S.Ioffe and C. Szegedy, “Batch normalization: Accelerating deep network training by reducing internal covariate shift,” in Proc. Int. Conf. Mach. Learn., 2015, pp. 448–456.
[43] H.-Y. Lee,H.-Y. Tseng,J.-B. Huang,M. Singh, and M.-H. Yang, “Diverse image-to-imagetranslation viadisentangledrepresentations,”in Proc. Eur. Conf. Comput. Vis., 2018, pp. 35–51.
[44] J. Hoffman et al., “CyCADA: Cycle-consistent adversarial domain adap- tation,” in Proc. Int. Conf. Mach. Learn., 2018, pp. 1989–1998.
[45] M.-Y. Liu et al., “Few-shot unsupervised image-to-image translation,” in Proc. IEEE Int. Conf. Comput. Vis., 2019, pp. 10 551–10 560.
[46] B. Liu,Z. Zhao,Z. Li,J. Jiang, Y. Guo, and J. Ye, “Feature transformation ensemble model with batch spectral regularization for cross-domain few- shot classiﬁcation,” 2020, arXiv: 2005.08463.
[47] H.-Y. Tseng, H.-Y. Lee, J.-B. Huang, and M.-H. Yang, “Cross-domain few-shot classiﬁcation via learned feature-wise transformation,” in Proc. Int. Conf. Learn. Representations, 2020.
[48] P. Li, S. Gong, C. Wang, and Y. Fu, “Ranking distance calibration for cross-domainfew-shotlearning,”in Proc.IEEE Conf. Comput. Vis. Pattern Recognit., 2022, pp. 9099–9108.
[49] D. Das, S. Yun, and F. Porikli, “ConFeSS: A framework for single source cross-domain few-shot learning,” in Proc. Int. Conf. Learn. Representa- tions, 2021.
[50] Y. Xu, L. Wang, Y. Wang, C. Qin, Y. Zhang, and Y. Fu, “MemREIN: Rein the domain shift for cross-domain few-shot learning,” in Proc. 31st Int. Joint Conf. Artif. Intell., 2022, pp. 3636–3642.

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.

11732 IEEE TRANSACTIONS ON PATTERN ANALYSIS AND MACHINE INTELLIGENCE, VOL. 45, NO. 10, OCTOBER 2023

[51] A. Islam,C.-F. R. Chen,R. Panda,L. Karlinsky,R. Feris, andR. J. Radke, “Dynamicdistillationnetworkfor cross-domainfew-shotrecognition with unlabeled data,” in Proc. Adv. Neural Inf. Process. Syst., 2021, pp. 3584– 3595.
[52] J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, and L. Fei-Fei, “ImageNet: A large-scale hierarchical image database,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2009, pp. 248–255.
[53] P. Helber,B.Bischke,A. Dengel,and D. Borth,“EuroSAT:A noveldataset and deep learning benchmark for land use and land cover classiﬁcation,” IEEE J. Sel. Topics Appl. Earth Observ. Remote Sens., vol. 12, no. 7, pp. 2217–2226, Jul. 2019.
[54] P. Tschandl,C. Rosendahl, and H. Kittler,“TheHAM10000dataset,a large collection of multi-source dermatoscopic images of common pigmented skin lesions,” Sci. Data, vol. 5, no. 1, pp. 1–9, 2018.
[55] N. Codellaetal.,“Skin lesion analysistowardmelanomadetection2018:A challenge hosted by the international skin imaging collaboration (ISIC),” 2019, arXiv: 1902.03368.
[56] X. Wang,Y. Peng,L. Lu,Z. Lu,M.Bagheri, andR.M. Summers,“ChestX- ray8: Hospital-scale chest X-ray database and benchmarks on weakly- supervised classiﬁcation and localization of common thorax diseases,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2017, pp. 2097–2106.
[57] K. Tanwisuthetal.,“Aprototype-orientedframeworkforunsuperviseddo- mainadaptation,”in Proc.Adv. NeuralInf. Process. Syst.,2021,pp. 17194– 17208.
[58] X. Yue et al., “Prototypical cross-domain self-supervised learning for few- shot unsupervised domain adaptation,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2021, pp. 13 834–13 844.
[59] H. Nam and H.-E. Kim, “Batch-instance normalization for adaptively style-invariant neural networks,” in Proc. Adv. Neural Inf. Process. Syst., 2018, pp. 2558–2567.
[60] D. Ulyanov, A. Vedaldi, and V. Lempitsky, “Instance normalization: The missing ingredient for fast stylization,” 2016, arXiv:1607.08022.
[61] J.-F. Yeh, H.-Y. Lee, B.-C. Tsai, Y.-R. Chen, P.-C. Huang, and W. H. Hsu, “Large margin mechanism andpseudo query set on cross-domain few-shot learning,” 2020, arXiv: 2005.09218.
[62] J. Krause, M. Stark, J. Deng, and L. Fei-Fei, “3D object representations for ﬁne-grained categorization,” in Proc. IEEE Int. Conf. Comput. Vis. Workshops, 2013, pp. 554–561.
[63] C. Wah,S. Branson,P. Welinder,P. Perona, and S. Belongie,“The Caltech- Ucsd birds-200–2011 Dataset,” California Inst. Technol., Pasadena, CA, USA, Tech. Rep. CNS-TR-2011-001, 2011.
[64] G. Van Horn et al., “The inaturalist species classiﬁcation and detection dataset,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2018, pp. 8769–8778.
[65] B. Zhou, A. Lapedriza, A. Khosla, A. Oliva, and A. Torralba, “Places: A 10 million image database for scene recognition,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 40, no. 6, pp. 1452–1464, Jun. 2018.

028366Yifan Zhao (Member, IEEE) received the BE degree from the Harbin Institute of Technology, in Jul. 2016, and the PhD degree from the School of Computer Science and Engineering, Beihang University, in Oct. 2021. He is currently a Boya postdoc researcher with the School of Computer Science, Peking University, Beijing, China. His research interests include com- puter vision and image/video understanding.

709563
Tong Zhang is currently working toward the MS degree with the State Key Laboratory of Virtual Re- ality Technology and System, School of Computer Science and Engineering, Beihang University. His research interests include computer vision and image processing.

70928401Jia Li (Senior Member, IEEE) received the BE de- gree from Tsinghua University, in 2005, and the PhD degree from the Institute of Computing Technology, Chinese Academy of Sciences, in 2011. He is cur- rently a full professor with the School of Computer Science and Engineering, Beihang University, Bei- jing, China. He is the author or coauthor of more than 100 technical articles in refereed journals and confer- ences such as IEEE Transactions on Pattern Analysis and Machine Intelligence, International Journal of Computer Vision, IEEE Transactions on Image Pro-
cessing, CVPR and ICCV. His research interests include computer vision and multimedia Big Data, especially the understanding and generation of visual contents. He is supported by the Research Funds for Excellent Young Re- searchers from National Nature Science Foundation of China since 2019. He was also selected into the Beijing Nova Program (2017) and ever received the Second-grade Science Award of Chinese Institute of Electronics (2018), two Excellent Doctoral Thesis Award from Chinese Academy of Sciences (2012) and the Beijing Municipal Education Commission (2012), and the First-Grade Science-Technology Progress Award from Ministry of Education, China (2010). He is an IET Fellow, and a senior member of ACM, CIE, and CCF.

70928814Yonghong Tian (Fellow, IEEE) is currently the dean with the School of Electronics and Computer Engineering, a Boya distinguished professor with the School of Computer Science, Peking University, China, and is also the deputy director of Artiﬁcial Intelligence Research, PengCheng Laboratory, Shen- zhen, China. His research interests include neuro- morphic vision, distributed machine learning, and multimedia Big Data. He is the author or coauthor of over 300 technical articles in refereed journals and conferences. He was/is an associate editor of IEEE
Transactions on Circuits and Systems for Video Technology (2018.1-2021.12), IEEE TransactionsonMultimedia(2014.8-2018.8),IEEEMultimediaMagazine (2018.1-2022.8), and IEEE Access (2017.1-2021.12). He co-initiated IEEE Intl Conf. on Multimedia Big Data (BigMM) and served as the TPC Co-chair of BigMM 2015, and also served as the Technical Program Co-chair of IEEE ICME 2015, IEEE ISM 2015 and IEEE MIPR 2018/2019, and General Co-chair of IEEE MIPR 2020 and ICME 2021. He is a TPC Member of more than ten conferences such as CVPR, ICCV, ACM KDD, AAAI, ACM MM, and ECCV. He was the recipient of the Chinese National Science Foundation for Distinguished Young Scholars in 2018, two National Science and Technology Awards, and three ministerial-level awards in China, and obtained the 2015 EURASIP Best Paper Award for Journal on Image and Video Processing, and the best paper award of IEEE BigMM 2018, and the 2022 IEEE SA Standards Medallion and SA Emerging Technology Award. He is a senior member of CIE and CCF, and a member of ACM.

Authorized licensed use limited to: Yanshan University. Downloaded on August 10,2026 at 07:29:26 UTC from IEEE Xplore. Restrictions apply.