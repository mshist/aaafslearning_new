---
type: source
title: "全文：Angular Isotonic Loss Guided Multi-Layer Integration for Few-Shot Fine-Grained Image Classification"
paper: "[[067 Angular Isotonic Loss Guided Multi-Layer]]"
source_file: "科研/第六周/Angular_Isotonic_Loss_Guided_Multi-Layer_Integration_for_Few-Shot_Fine-Grained_Image_Classification.pdf"
chars: 80538
created: 2026-11-29
---

# 全文：Angular Isotonic Loss Guided Multi-Layer Integration for Few-Shot Fine-Grained Image Classification

> [!warning] 自动抽取
> 由 `tools/ingest_batch.py` 从原件抽取，未校对；公式、表格、图注可能丢失或错位。原件：`科研/第六周/Angular_Isotonic_Loss_Guided_Multi-Layer_Integration_for_Few-Shot_Fine-Grained_Image_Classification.pdf`

## [第 1 页]

3778
IEEE TRANSACTIONS ON IMAGE PROCESSING, VOL. 33, 2024
Angular Isotonic Loss Guided Multi-Layer
Integration for Few-Shot Fine-Grained
Image Classification
Li-Jun Zhao , Zhen-Duo Chen , Zhen-Xiang Ma, Xin Luo , and Xin-Shun Xu , Senior Member, IEEE
Abstract— Recent research on few-shot fine-grained image
classification (FSFG) has predominantly focused on extracting
discriminative features. The limited attention paid to the role of
loss functions has resulted in weaker preservation of similarity
relationships between query and support instances, thereby
potentially limiting the performance of FSFG. In this regard,
we analyze the limitations of widely adopted cross-entropy loss
and introduce a novel Angular ISotonic (AIS) loss. The AIS
loss introduces an angular margin to constrain the prototypes to
maintain a certain distance from a pre-set threshold. It guides the
model to converge more stably, learn clearer boundaries among
highly similar classes, and achieve higher accuracy faster with
limited instances. Moreover, to better accommodate the feature
requirements of the AIS loss and fully exploit its potential in
FSFG, we propose a Multi-Layer Integration (MLI) network that
captures object features from multiple perspectives to provide
more comprehensive and informative representations of the input
images. Extensive experiments demonstrate the effectiveness of
our proposed method on four standard fine-grained benchmarks.
Codes are available at: https://github.com/Legenddddd/AIS-MLI.
Index
Terms— Fine-grained
image
classification,
few-shot
learning, metric learning, deep neural network.
I. INTRODUCTION
O
VER the last several years, classifiers based on deep
neural networks have achieved excellent performance
in fine-grained image classification with sufficient labeled
training images [1], [2], [3]. However, labeled fine-grained
training instances are often limited in practice, because it
is much more time-consuming to collect fine-grained images
than traditional coarse-grained images, and usually requires
experts in related fields to recognize the objects. Therefore,
many researchers in the community of computer vision have
Manuscript
received
2
February
2024;
revised
30
April
2024;
accepted 31 May 2024. Date of publication 13 June 2024; date of
current version 18 June 2024. This work was supported in part by the
National Natural Science Foundation of China under Grant 62202272,
Grant 62172256, and Grant 62202278; and in part by the Natural Science
Foundation of Shandong Province under Grant ZR2019ZD06. The associate
editor coordinating the review of this manuscript and approving it for
publication was Prof. Raja Giryes. (Corresponding author: Zhen-Duo Chen.)
Li-Jun Zhao, Zhen-Duo Chen, Zhen-Xiang Ma, and Xin Luo are with
the School of Software, Shandong University, Jinan 250101, China (e-mail:
lj_zhao1028@163.com;
chenzd.sdu@gmail.com;
mazhenxiang0923@
163.com; luoxin.lxin@gmail.com).
Xin-Shun Xu is with the School of Software, Shandong University, Jinan
250101, China, and also with the Quan Cheng Laboratory, Jinan 250103,
China (e-mail: xuxinshun@sdu.edu.cn).
Digital Object Identifier 10.1109/TIP.2024.3411474
turned their attention to the few-shot fine-grained image clas-
sification (FSFG) problem recently [4], [5], [6].
The goal of few-shot image classification problem is to
obtain well-performed classification models with very limited
training instances with the assistance of extra datasets that
are related to but share no classes with the target tasks. For
this target, many existing works design their models based on
the basic idea of meta-learning and metric learning. These
methods [7], [8], [9] would first re-organize the assistance
dataset into a series of tasks with support and query instances
according to the target ones, and then train the model to
preserve the similarity relationships defined by labels between
class prototype vectors obtained from support instances and
query vectors in each task. After training, the model is forced
to learn transferable representations across different tasks and
can finally be adapted to the target ones.
Although few-shot learning is a promising solution to
reduce
the
over-dependence
on
labeled
images
in
the
fine-grained image classification problem, regular few-shot
methods cannot well handle fine-grained datasets with subtle
inter-class differences. To address this issue, recently proposed
FSFG methods mainly follow the convention of fine-grained
image classification methods to design more powerful feature
learning models to extract discriminative feature vectors [4],
[6], [10], [11], [12], but fewer of them have attempted to
provide a more appropriate optimization direction for fea-
ture space despite few-shot learning being a metric learning
problem. A well-designed loss function can significantly
optimize the mapping results of original input images in
feature space, efficiently guide the model to generate more
discriminative feature vectors with neither extra parameters
nor computational costs, and also take further advantage of
the improved feature learning models. However, the widely
adopted cross-entropy loss is not a satisfactory choice for the
fine-grained problem because it lacks reasonable constraints to
maintain and enhance the necessary differences among highly
similar fine-grained classes in the feature space; some existing
metric learning loss functions [13], [14], [15], [16] and existing
variants of cross-entropy loss [17], [18], [19] without specific
design for limited instances are also not very suitable for being
directly used in few-shot learning schema because of limited
tuples and inadequate or unreasonable optimization objectives
according to our analyses and experiments in Sec. IV-D4.
As a result, we believe that a loss function specially designed
1941-0042 © 2024 IEEE. Personal use is permitted, but republication/redistribution requires IEEE permission.
See https://www.ieee.org/publications/rights/index.html for more information.
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 2 页]

ZHAO et al.: AIS LOSS GUIDED MLI FOR FSFG
3779
Fig. 1.
Illustration of our proposed Angular ISotonic (AIS) loss. Given a
query and class prototypes within a task, cross-entropy loss forces the positive
prototype (with the same class as the query) to be closer to the query than
other negative prototypes (with different classes from the query), but the AIS
loss is designed to use the angular margin to constrain the prototypes to
maintain a certain distance from the pre-set threshold, similar to isotonic
regression. First, the margin could increase the separability among different
classes and preserve the diversity within each class. In addition, the threshold,
in conjunction with the margin, could constrain the absolute distance between
the prototypes and the query, to further help the model achieve higher accuracy
faster and improve the stability of the feature space. Therefore, AIS loss could
guide the model to converge more stably and more accurately.
for the FSFG problem is necessary for further performance
improvement.
Inspired by the above discussion, in this paper, we start by
analyzing the limitations of cross-entropy loss in FSFG and
introduce a novel loss function to improve the training of a
modified feature extraction network. Through a comprehensive
analysis of optimization objectives in the feature space, our
goal is to alleviate the current situation of concentrating
all performance improvement pressure on feature extraction.
Specifically, an Angular ISotonic loss guided Multi-Layer
Integration network, AIS-MLI for short, is proposed for the
FSFG problem. As core to our proposed method, the Angular
ISotonic (AIS) loss function is designed to guide model
training in extracting more discriminative fine-grained feature
vectors with limited instances. Concretely, the angular margin
related to the threshold is employed to force prototype vectors
of different classes to maintain a certain distance from the pre-
set threshold. This directly constrains the absolute distance
between all prototypes and the query, and indirectly forces
prototypes to move away from each other while preserving
intra-class diversity for fine-grained categories. Therefore, AIS
loss could guide the model to converge more stably and
more accurately with limited fine-grained instances, which
is demonstrated in Fig. 6. The optimization objectives of
cross-entropy loss and AIS loss are illustrated in Fig. 1.
In addition, to further adapt and exploit the proposed AIS
loss’s ability to optimize feature space, the Multi-Layer Inte-
gration (MLI) network is designed to provide more informative
and complementary features by ingeniously integrating the
outputs from different layers of the backbone network to
expand the feature space.
In particular, the contributions of the proposed method can
be summarized as follows:
• We
analyze
the
limitations
of
the
widely
adopted
cross-entropy loss function and propose a novel AIS loss
for the FSFG problem. According to our experiments,
the proposed AIS loss can effectively guide the model
to converge more stably and accurately with limited fine-
grained instances. It is more suitable for the FSFG problem
than other loss functions and improves the performance
significantly.
• A MLI network is proposed based on a novel cross-layer
integration strategy for providing embedding vectors with
more fine-grained information to ensure the superiority
of the AIS loss, further expanding the feature space for
classification. In comparison to classical multi-layer fusion
strategies, it attains markedly superior results in the FSFG
problem.
• Extensive experiments have been conducted on four FSFG
benchmark datasets, and results demonstrate that the pro-
posed method can achieve promising performance in the
FSFG problem.
II. RELATED WORKS
A. Few-Shot Classification
Current works on few-shot classification can be roughly
divided into three categories: 1) Optimization-based methods
[20], [21] that learn excellent initialization parameters to help
the model adapt novel classes quickly; 2) Metric-based meth-
ods [7], [8], [22] that use a distance metric to learn semantic
relations between different images; 3) Data augmentation-
based methods [23] that generate more samples in the training
process to solve the problem of performance degradation.
In recent years, there are some few-shot classification meth-
ods specifically designed for fine-grained images. They put
more emphasis on feature learning than traditional methods.
Wei et al. [4] first defined the few-shot fine-grained image
classification (FSFG) problem and proposed a method to learn
a piecewise mapping classifier using the bilinear features.
BSnet [5] is another method that uses two different similarity
measures to jointly optimize the network so that producing
more discriminative feature maps. MattML [24] uses attention
mechanisms of the base learner and task learner to capture
discriminative parts of the images. VFDNet [12] is a feature
disentanglement framework, which augments features with
randomly sampled intra-class variations while preserving their
class-discriminative features. The difference is that our method
does not involve feature augmentation, but fully discovers and
effectively utilizes existing features. OLSA [10] is an object-
aware long-short-range spatial alignment approach that aims
to strengthen those discriminative object features and learn
the transferable long-range semantic correspondence. PaCL
[25] introduces contrast learning to extract more discriminative
features from different regions of the object. Dual Attention
Network [26] captures the fine-grained details of the object
through a spatial attention mechanism and captures the global
context of the image through a channel attention mechanism.
TDM [6], as a component, produces task-specific channel
weights to localize the class-wise discriminative regions,
thereby further enhancing the effectiveness of existing methods
such as FRN [27]. Bi-FRN [28] not only employs the support
set to reconstruct the query set as FRN [27], but also uses
the query set to reconstruct the support set. It can be seen
that existing FSFG methods mainly aim at designing a more
powerful feature learning network to get more discriminative
final layer feature vectors.
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 3 页]

3780
IEEE TRANSACTIONS ON IMAGE PROCESSING, VOL. 33, 2024
For
problems
like
multi-class
classification,
although
CNN-based classification methods have achieved great suc-
cess, these methods are complex and challenging to interpret,
so the Semantic Correlations Loss [29], which is very easy to
implement, is designed. As mentioned above, similar situations
exist in the FSFG problem. Therefore, we design the novel
AIS loss specifically for the FSFG problem, aiming to guide
the model to converge more stably and more accurately with
limited fine-grained instances.
B. Metric Learning
Metric learning focuses on learning an optimal metric to
make more similar data points get closer. The methods can be
categorized into two groups, pair-based losses and proxy-based
losses. Pair-based losses optimize the distance of data points
in tuples with hard sample mining or general pair weighting.
For example, Triplet loss [13] constructs hard triplets and
encourages the network to learn a feature space where the
distance between instances of the same class is smaller than
the distance between instances of the different classes. Multi-
Similarity (MS) loss [16] is a variation of the SoftMax loss that
assigns different weights to different pairs. However, the num-
ber of tuples increases exponentially leading to high training
complexity and slow convergence speed. Proxy-based losses
can solve the problem by optimizing the distance between the
proxy and the related data points. A subset of training data is
represented as a proxy. For example, Proxy-NCA loss [14] and
Proxy Anchor loss [15] assign a single proxy to each class,
SoftTriple loss [30] assigns multiple proxies to each class.
In the case where a class comprises only a single instance,
few-shot learning takes an instance-level optimization that is
akin to pair-based losses. When a class corresponds to a proxy,
the meaning of proxy is similar to that of prototypes [7] in few-
shot learning. The difference is the prototypes are calculated
from the support set of the current task but the proxies are
parameters kept in memory. Qian et al. [30] also showed
that SoftMax loss is equivalent to a smoothed Triplet loss.
In addition, there are also some loss functions that directly
improve upon the cross-entropy loss, including SphereFace
loss [17], CosFace loss [18], and ArcFace loss [19]. They all
aim to enhance the discriminative power of the cross-entropy
loss by adding a margin. The classification weights in these
loss functions are similar to proxies and are also stored in
memory.
The above discussion touches briefly upon the consis-
tency between metric learning and few-shot learning, and
the relationship between prototype, proxy, and classification
weight. Nevertheless, due to limited tuples and inappropriate
constraints, existing metric learning loss functions are not
particularly well-suited for the few-shot learning schema,
resulting in the majority of existing approaches relying solely
on cross-entropy loss. As a consequence, it is necessary
to design a loss function tailored specifically to the FSFG
problem leveraging the principles of metric learning.
Different from the previous loss functions, the AIS loss we
designed uses an angular margin to constrain the prototypes
to maintain a certain distance from a preset threshold, which
could guide the model to converge more stably and accurately
with limited instances.
C. Fine-Grained Image Classification
Fine-grained image classification is a challenging and active
research topic in recent years, as it requires distinguishing
among fine-grained sub-classes that have low inter-class vari-
ance and high intra-class variance.
Due to the advancement of powerful deep learning tech-
niques on large labeled datasets, many recent fine-grained
image classification methods have achieved high performance.
M2DRL [31] uses deep reinforcement learning to learn
multi-granularity discriminative region attention and multi-
scale region-based feature representation. RAMS-Trans [32]
utilizes the transformer’s self-attention mechanism to recur-
sively learn discriminative region attention in a multi-scale
manner. P2P-Net [33] incorporates a pose-insensitive config-
uration of local details into object representation via utilizing
self-supervised pose alignment. The three aforementioned
methods recognize the importance of local features for fine-
grained images, but they still require using local images as
input again. SPS [34] performs element-wise swapping for
partial features between samples to inject noise during training
to enhance model generalization, but it requires complex
cross instances operations. DSE [35] expands features into
high-dimensional space and normalizes them to highlight
the object region and the discriminative parts. SAM [36]
enforces the network to fit the generated attention map to
focus on the key regions shared across instances and classes.
While the aforementioned methods no longer require inputting
cropped local images, they still overlook the economically
practical approach of leveraging low-level features to comple-
ment fine-grained information. PMG [37] uses a progressive
training scheme to mine multi-granularity information from
multi-granularity jigsaw patches, but jigsaw patches introduce
artificial boundaries to make the feature learning process more
complicated, and it still concatenates multi-scale features.
On this basis, PMG-V2 [38] replaces jigsaw patches with a
consistent block convolution for feature granularity control-
ling, which does not introduce the artificial boundary but still
needs progressive training. SIM-Trans [39] incorporates object
structure information into the transformer to enhance discrim-
inative representation learning, capturing both appearance and
structural information. Even though it considers multi-layer
features, it still utilizes concatenated multi-layer features and
simultaneously requires the optimization of both classification
loss and contrastive learning loss. In contrast, our MLI network
could effectively utilize multi-layer features without resorting
to intricate training strategies and is trained simply with the
summation of three identical losses. Furthermore, to enhance
the exploration and utilization of complementary information,
our MLI network incorporates high-level features to help
locate low-level features for information supplementation.
Unlike the above work, we explore the fine-grained image
classification problem in a more challenging few-shot learning
setting, where the model has to recognize novel fine-grained
classes with limited labeled instances. Therefore, we aim to
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 4 页]

ZHAO et al.: AIS LOSS GUIDED MLI FOR FSFG
3781
Fig. 2.
Illustration of the margin and threshold we added. The margin forces the prototypes of different classes to maintain a certain distance. The threshold,
in conjunction with the margin, is used to constrain the absolute distance between the prototypes and the query to avoid the prototypes drifting in the same
direction. Furthermore, the margin penalizes the prototypes related to the threshold rather than each other.
fully discover and utilize complementary and discriminative
information. This enables the network to adapt and exploit
the powerful loss function with limited fine-grained instances,
thereby mitigating potential underfitting issues associated with
the sole utilization of coarse-grained feature vectors derived
from the final layer.
III. METHOD
A. Problem Formulation
In the standard few-shot classification problem, the dataset
D = {(Xi, yi), yi
∈L} is usually divided into training
set Dtrain = {(Xi, yi), yi ∈Ltrain}, validation set Dval =
{(Xi, yi), yi ∈Lval}, and test set Dtest = {(Xi, yi), yi ∈
Ltest}. The label sets Ltrain, Lval, and Ltest are disjoint.
Generally, Dtrain, Dval, and Dtest are composed of episodes
and each episode is regarded as a few-shot classification task
T . Besides, every episode is composed of randomly selected
C classes and each class consists of K labeled images named
support set S and U unlabeled images named query set Q. The
sets S and Q are disjoint. The few-shot classification problem
described above is often called C-way K-shot problem.
B. Angular Isotonic Loss
In this section, according to the limitations of standard
cross-entropy loss in FSFG, we gradually present our Angular
ISotonic (AIS) loss. For ease of expression, we assume the
following sections are discussed within a task T .
1) The Limitation of Cross-Entropy Loss: As aforemen-
tioned, the cross-entropy loss is widely used in existing FSFG
methods [5], [6], [7], [25], which is usually formulated as
follows,
L = −log
e−d( fφ(Xq),pcq )
PC
j=1 e−d( fφ(Xq),p j) ,
(1)
where fφ represents the feature learning model generating
embedded vectors, d(·, ·) denotes the L2 distance between
two vectors, p j is the prototype of the j-th class, that is, the
average vector of support images’ vectors from the j-th class,
Xq is the q-th query image belonging to the cq-th class, and
C indicates the number of classes within the task.
For ease of interpreting, we can rewritten Eq. (1) to the
following form,
L = Softplus{LSE
j̸=cq
[d( fφ(Xq), pcq) −d( fφ(Xq), p j)]},
(2)
where Softplus = log(1+ez), ∀z ∈R, a smooth approximation
of ReLU, and LSE is Log-Sum-Exp function, a smooth
approximation of the max operation. Therefore, Eq. (2)
requires input features to meet
d( fφ(Xq), pcq) < min
j̸=cq
d( fφ(Xq), p j) .
(3)
Obviously, Eq. (3) aims to make the distance between the
query and the nearest prototype of different classes greater
than the distance between the query and the prototype of
the same class. Although it forces query and prototype of
the same class to be in a cluster, the gap among different
prototypes could be insufficient as shown in the left figure of
Fig. 2a, which makes it difficult for the model to distinguish
fine-grained images. In addition, similar to the left figure of
Fig. 2b, all prototypes may drift in the same direction making
the model converge instability with limited instances.
For subsequent improvement, we add a normalization layer
and a scale layer to dispose the vectors,
ˆx =
√
λx
∥x∥2
=
√
λx
qP
i x2
i + ϵ
,
(4)
where ϵ is a small positive value to avoid dividing by zero,
and λ is a scaling factor to magnify the hypersphere because
converging on a unit hypersphere is difficult. Here x can be
either a query vector fφ(Xq) or a prototype vector p j, and the
following fφ(Xq) and p j has been processed in this way.
Accordingly, the L2 distance is transformed into the cosine
similarity as
S( fφ(Xq), p j) =

fφ(Xq), p j

|| fφ(Xq)||2||p j||2
,
(5)
and Eq. (1) can be rewritten as
L = −log
eλS( fφ(Xq),pcq )
PC
j=1 eλS( fφ(Xq),p j) .
(6)
2) Margin and Threshold: In order to better distinguish
highly similar fine-grained images, we add a margin δ with
an appropriate value as follows,
S( fφ(Xq), pcq) −max
j̸=cq
S( fφ(Xq), p j) > δ,
(7)
where two cosine similarities share the feature vector of
Xq, so Eq. (7) actually adds a margin between the positive
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 5 页]

3782
IEEE TRANSACTIONS ON IMAGE PROCESSING, VOL. 33, 2024
Fig. 3. Illustration of the relationship of cosine margin (the margin outside the
cosine similarity) and angular margin (the margin inside the cosine similarity)
in a two-dimensional unit circle. In order to push prototypes with the same
intensity in the feature space, m1 = m2 should be satisfied. However,
m1̸ = m2 when margin m′
1 = m′
2. Therefore, the margin is moved into
the cosine similarity.
prototype pcq and the most similar negative prototype as
shown in Fig. 2a. Therefore, the margin magnifies the gap
among prototypes of different classes to increase inter-class
separability while preserving intra-class variance to enjoy
appropriate flexibility. Accordingly, Eq. (6) can be rewritten
as,
L = −log
eλ(S( fφ(Xq),pcq )−δ)
eλ(S( fφ(Xq),pcq )−δ) + PC
j=1, j̸=cq eλS( fφ(Xq),p j) .
(8)
Moreover, a threshold r is added as shown in Fig. 2b. The
threshold, in conjunction with the margin, constrains the abso-
lute distance between prototypes and query, to improve the
stability of the feature space and further help the model achieve
higher accuracy faster. Therefore, the following constraints are
introduced,
S( fφ(Xq), pcq) > r + m′,
(9)
max
j̸=cq
S( fφ(Xq), p j) < r −m′,
(10)
where m′ = δ/2, a newly defined margin related to the
threshold. Thereafter, the corresponding loss function can be
redefined as,
L = log[1 + e−λ(S( fφ(Xq),pcq )−r−m′)]
+ log[1 +
C
X
j=1, j̸=cq
eλ(S( fφ(Xq),p j)−r+m′)].
(11)
Like isotonic regression, we choose to penalize the proto-
types related to the estimated threshold rather than each other.
The margin m′ is based on the threshold to help the model
achieve higher accuracy faster and improve the stability of the
feature space, resulting in a more stable model convergence
process, which is different from other metric learning loss
functions limited to learning more discriminative features by
adding a margin [13], [19].
3) The Angular Isotonic Loss Function: When the margin
is outside the cosine similarity, the two angles are slightly
different in the feature space as shown in Fig. 3, so the
intensities of penalizing prototypes are different. For this
reason, we move the margin m′ into the cosine similarity
expressed as m, thereby representing the margin directly as
an angle in the feature space inspired by [19],
cos(θq,cq + m) > r,
(12)
max
j̸=cq
cos(θq, j −m) < r,
(13)
where θq,cq is the angle between fφ(Xq) (abbreviated as fq)
and pcq, θq, j is the angle between fq and p j. The angular
margin has a superior geometric property to other margins,
as it exhibits an exact correspondence between the angular
margin and the unit feature space distance.
It should be noted that in order to ensure that θq,cq + m
and θq, j −m are within monotone interval [0, π], we need to
discuss them. As a result, the overall AIS loss is defined as,
L =
1
CU
CU
X
q=1
{log[1 + e−λ(cos θ′
q,cq −r)]
+ log[1 +
X
j̸=cq
eλ(cos θ′
q, j−r)]}
=
1
CU
CU
X
q=1
{Softplus[−λ(cos θ′
q,cq −r)]
+ Softplus[LSE
j̸=cq
λ(cos θ′
q, j −r)]},
(14)
θ′
q,cq =
(
θq,cq, θq,cq ≥arcr
θq,cq + m, θq,cq < arcr,
(15)
θ′
q, j =
(
θq, j, θq, j ≤arcr
θq, j −m, θq, j > arcr,
(16)
where r and m are determined by linear search and fixed
across datasets. We further analyze the effects of different r
and m values and summarize regular patterns in Sec. IV-D2.
In practical applications, the loss value can be computed by
inputting queries and prototypes into Algorithm 1.
Our AIS loss is designed to push and pull all embedding
vectors in the current episode to the proper positions in
the feature space. In addition, given a query, the farther
the negative prototypes are from the optimization goal, the
greater the gradient they will get. The specific gradient can be
calculated as follows,
∂L
∂cos θ′q,cq
=
−λg(pcq)
1 + g(pcq),
(17)
∂L
∂cos θ′
q, j′
=
λh(p j′)
1 + P
j̸=cq
h(p j),
(18)
where g(pcq) = e−λ(cosθ′
q,cq −r) and h(p j′) = eλ(cosθ′
q, j′−r)
measure how much pcq and p j′ violate the constraint given
a query Xq, respectively, and j′ represents any j.
C. Multi-Layer Integration Network
Considering the shared and private natures of multi-view
data is essential for accurate label predictions [40]. Similarly,
for a given input image, outputs from different layers of the
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 6 页]

ZHAO et al.: AIS LOSS GUIDED MLI FOR FSFG
3783
Algorithm 1 The Pseudo-Code of AIS Loss Within a Task T
on ProtoNet
Fig. 4.
The overall architecture of Multi-Layer Integration (MLI) network.
It provides embedding vectors with more fine-grained information by integrat-
ing the outputs from three layers of the backbone network, further expanding
the feature space for classification.
network also contain both shared and distinct information,
playing a crucial role in achieving accurate classification. For
instance, features from the shallow and deep layers jointly
focus on describing the same object. However, the shallow
layer’s output contains fine-grained information that the deep
layer output lacks, while the deep layer output more accurately
emphasizes discriminative regions. In order to further ensure
the superiority of the AIS loss in maintaining fine-grained
similarities among instances, a Multi-Layer Integration (MLI)
network is proposed based on a novel cross-layer integration
strategy to leverage features from different perspectives. AIS
loss is applied to the network’s multiple outputs, guiding
the model to extract more informative and complementary
features, further expanding the feature space for classification.
Fig. 4 represents the overall architecture of the MLI Network.
Different from the conventional idea that simply concate-
nates different layer features together, the MLI network assigns
distinct roles to different layers based on their character-
istics. In addition to using the well-formed feature maps
from the last two layers to complement each other, we also
generate attention maps from the last layer to help locate
fine-grained information from the second layer. This integra-
tion approach effectively characterizes the object features from
various perspectives, providing the AIS loss with a more com-
prehensive feature space and avoiding potential under-fitting
issues that may arise from a powerful loss function based on
coarse-grained feature vectors from only the last layer.
Specifically, the MLI network attempts to combine the
outputs of the last three layers (stages for ResNet) of the
backbone network to generate a final similarity relationship
between prototype vectors and queries. For the outputs of
the last two layers Ft and Fl, they are transformed into
feature vectors using convolutional block with max pooling
for ResNet-12, as well as averaged into the same dimension
and flattened for Conv-4, expressed as follows,
ft = gt(Ft),
fl = gl(Fl).
(19)
Then we re-attention the output from the second layer
Fs ∈RCs × Hs × W s by incorporating the feature maps
Fl ∈RCl×Hl×Wl from the last layer, where Cs, Hs, and
W s denote the channel, height, and width dimensions of the
feature map from the second layer, respectively. Cl, Hl, and
Wl denote the channel, height, and width dimensions of the
feature map from the last layer, respectively. To avoid the
high dimension after fusion, b uses bilinear interpolation,
a two-layer convolutional network, and sigmoid activation to
transform the feature maps Fl to N attention maps,
M = b(Fl) ∈RN×Hs×W s,
(20)
Then we can obtain the fusion feature of the second and the
last layer by dot multiplying each channel in M with Fs and
concatenating them,
fs
i = Fs ⊗Mi =
PHs,W s
h,w
Fs
h,w · Mi
h,w
ε + PHs,W s
h,w
Mi
h,w
, i = 1, . . . , N
(21)
fs = Concat
 fs
1, . . . , fs
i , . . . , fs
N

∈RNCs,
(22)
where ε is a small positive value, Fs
h,w is the feature vector at
position (h, w) of feature maps Fs, and Mi
h,w is the value at
position (h, w) in i-th attention map (channel) of M.
Thereafter, extracted fs, ft and fl are mapped to feature space
as follows,
fs′ = αfs + (1 −α)hs(fs),
ft′ = αft + (1 −α)ht(ft),
fl′ = αfl + (1 −α)hl(fl),
(23)
where hs, ht, and hl denote fully-connected blocks that consist
of batch normalization, a fully connected layer, and an Elu
activation function. α is a balancing hyper-parameter of the
short-cut connection.
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 7 页]

3784
IEEE TRANSACTIONS ON IMAGE PROCESSING, VOL. 33, 2024
TABLE I
THE SPLITS OF DATASETS. Ctrain, Cval, AND Ctest ARE THE NUMBER
OF TRAINING, VALIDATION, AND TEST CLASSES
Finally, given the above feature extraction process, for each
task T , we can compute three prototypes for each class by
separately averaging the K feature vectors extracted from K
support images within the j-th class like ProtoNet [7],
p∗
j = 1
K
K
X
p=1
f∗′
j,p, ∗∈{s, t,l},
(24)
as well as three query vectors fs′
q , ft′
q , and fl′
q for each input
query instance Xq.
During the meta-training process, by providing Algorithm 1
with three sets of queries (i.e., {(fs′
q , yq)}CU
q=1, {(ft′
q , yq)}CU
q=1,
and {(fl′
q, yq)}CU
q=1), along with prototypes ({ps
j}C
j=1, {pt
j}C
j=1,
and {pl
j}C
j=1) as input, the values Ls, Lt, and Ll of the three
AIS loss functions are output. Then, the model can be trained
with the summation of three separate AIS losses as follows,
Ltotal = Ls + Lt + Ll.
(25)
During the validation/test process, we assign the query
image to the class with the maximum average of three cosine
similarities,
ˆyq = arg max
j
1
3

Ss
q, j + St
q, j + Sl
q, j

, j ∈{1, . . . , C},
(26)
where Sq, j = S(fq, p j), which is consistent with Eq. (5).
IV. EXPERIMENTS
A. Datasets
We conducted experiments on four widely-used FSFG
benchmarks and followed the commonly used standard data
split for each dataset in [6] as shown in Table I.
CUB-200-2011 [41] contains 200 classes, totaling 11,788
bird images. This benchmark can be divided into two
ways in terms of data preprocessing: raw form [42] rep-
resented as CUB_raw and preprocessed form cropped by
a human-annotated bounding box [43], [44] represented as
CUB_cropped. For a fair comparison, we experimented on
the above two settings.
Stanford Dogs [45] consists of 20,580 images and 120 sub-
classes of dogs around the world.
meta-iNat [46], [47] is a benchmark of animal species in
the wild. This benchmark poses significant challenges due
to imbalanced classes, fine-grained distinctions, and images
are uncropped or uncentered images, and may contain mul-
tiple animal instances. It encompasses 1135 animal species
across 13 supercategories, with imbalanced class sizes ranging
from 50 to 1000 images.
tiered meta-iNat [47] is a more difficult version of
meta-iNat which has a large domain gap between train and test
classes. The 354 test classes consist of insects and arachnids,
while the remaining 781 classes encompass mammals, birds,
reptiles, and other categories in the training set.
B. Implementation Details
Following common protocols in FSFG [48], [49], [50], [51],
we adopted two widely used backbones: Conv-4 and ResNet-
12. The input image size for them is 84 × 84. The output
feature map shapes of Conv-4 and ResNet-12 are 64 × 5 ×
5 and 640 × 5 × 5, respectively. We adopted the same
standard data augmentation techniques including random crop,
horizontal flip, and color jitter as existing methods [27], [42],
[43], [44].
Across all benchmarks, we set r to 0.8 for both ResNet-
12 and Conv-4. Additionally, we set m to 0.05 and 0.1 for
ResNet-12 and Conv-4, respectively. ϵ and λ is set to 10−12
and 32, respectively, as [15]. We controlled the dimensionality
of the feature vectors so that N is fixed at 1 for ResNet-12 and
5 for Conv-4. Furthermore, given that the model complexity
of the backbones varies, α is set to 0.3 for ResNet-12 and
0.05 for Conv-4. The other parameters such as learning rate
are the same as [6]. More details are shown in the released
codes.
During evaluation, we employed standard 5-way 1-shot and
5-way 5-shot settings [43], [52]. The results are reported with
mean accuracy with 0.95 confidence intervals over sampled
2000 testing sets.
C. Comparison to State-of-the-Art Methods
We compared our method with state-of-the-art few-shot
methods and FSFG methods, including some recent boosting
methods. The results of Bi-FRN [28] are reimplemented based
on public code with our settings. As the experimental settings
used by Bi-FRN differ from commonly used standard settings
(e.g., CUB-100-2011 is split into 130 classes for training,
20 classes for validation, and 50 classes for testing), the results
in its paper tend to be higher than those achieved by methods
using standard settings (e.g., the results of the baseline method
ProtoNet reported in its paper achieves 91.93% in 5-shot
on CUB_cropped with ResNet-12, far surpassing standard
experimental results).
Table II and Table III report the experimental results
on CUB_cropped and CUB_raw datasets, respectively. Our
method outperforms recent state-of-the-art methods. Interest-
ingly, we observed that, similar to FRN [27] and TDM [6],
our method exhibits better results on the CUB_raw dataset
compared to the CUB_cropped dataset. We speculate that this
may be attributed to our MLI network under the guidance of
the AIS loss could focus on category-relevant parts without
depending on bounding box information, and images that
utilize bounding box information in subsequent cropping steps
may lead to the loss of critical discriminative information.
We will further explore this issue in our future work.
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 8 页]

ZHAO et al.: AIS LOSS GUIDED MLI FOR FSFG
3785
TABLE II
PERFORMANCE ON CUB USING BOUNDING-BOX CROPPED IMAGES AS
INPUT.⋆: REIMPLEMENTED BASED
ON PUBLIC CODE WITH OUR
SETTING.- DENOTES NOT REPORTED.THE HIGHEST-ACCURACY
METHODS ARE HIGHLIGHTED.THESE METHODS ARE
PARTICULARLY DIVIDED INTO FEW-SHOT
METHODS AND FSFG METHODS
We also conducted experiments on Stanford Dogs dataset
and observed a consistent improvement in accuracy as shown
in Table IV. Compared to the 5-shot scenario, our method
exhibits a more pronounced performance improvement in the
1-shot setting. We speculate that this is due to the optimization
of the feature space by our loss function being more apparent
when the sample size is limited.
Moreover, to exhibit the scalability of our proposed method,
we conducted experiments on two more complex and realistic
datasets: meta-iNat and tiered meta-iNat. Our method shows
excellent performance and the results are reported in Table V,
indicating its effectiveness in handling more complex datasets.
Besides, when the dataset has a large domain gap, our method
can still exhibit robust performance.
D. Ablation Study and Analysis
We conducted ablation studies and analyses with ProtoNet
[7] as the baseline.
1) Ablation Study: Table VI reports the effects of our Angu-
lar ISotonic (AIS) loss function and Multi-Layer Integration
(MLI) network on CUB_cropped datasets. It could be observed
that both of them play a positive role in the final classification
performance. As the fourth row shows, the best result is
obtained by integrating them together.
2) Hyper-Parameters Analysis: In order to evaluate the
effect of the m and r hyper-parameters of the proposed AIS
loss, we further conducted experiments with different m and
r values with Conv-4 backbone on CUB_cropped dataset and
presented the experimental results in Fig. 5. It could be found
that the accuracy of the base model is stable and high when
TABLE III
PERFORMANCE ON CUB USING RAW IMAGES AS INPUT.⋆: REIMPLE-
MENTED BASED ON PUBLIC CODE WITH OUR SETTING.- DENOTES
NOT REPORTED.THE HIGHEST-ACCURACY METHODS ARE HIGH-
LIGHTED.THESE METHODS ARE PARTICULARLY DIVIDED INTO
FEW-SHOT METHODS AND FSFG METHODS
r is greater than 0.6 and m is 0.05–0.1. This regular pattern
is also followed on other datasets and networks. Therefore,
in our experiments, the two hyper-parameters are the same for
all datasets with the same backbone.
3) Different Layer Integration in MLI Network: The way
we integrate multi-layer information works better than other
ways as shown in Table VII. In comparison to solely utilizing
the last layer feature vector (as indicated in the first row of the
table), the improvement in performance for other fusion ways
(from the second to the fourth row in the table) is marginal in
FSFG. However, our fusion way (represented in the last row
of the table) notably enhances the performance.
Specifically, as shown in the first three lines, integrating
the third and last layer feature vectors by concatenating is
worse than just using the last layer vector, but integrating
them using our similarity integration strategy is better than
just using the last layer vector. On this basis, integrating the
second layer features using our similarity integration strategy
directly may introduce excessive background noise, resulting
in poor performance as shown in the fourth row. As reported
in the last row, using the second layer features by masking it
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 9 页]

3786
IEEE TRANSACTIONS ON IMAGE PROCESSING, VOL. 33, 2024
TABLE IV
PERFORMANCE
ON STANFORD DOGS.⋆: REIMPLEMENTED BASED
ON
PUBLIC CODE WITH OUR SETTING.- DENOTES NOT REPORTED.THE
HIGHEST-ACCURACY
METHODS
ARE
HIGHLIGHTED.THESE
METHODS ARE PARTICULARLY DIVIDED INTO FEW-SHOT
METHODS AND FSFG METHODS
TABLE V
PERFORMANCE ON META-INAT AND TIERED META-INAT USING
CONV-4 BACKBONES. THE HIGHEST-ACCURACY METHODS ARE HIGH-
LIGHTED. THESE METHODS ARE PARTICULARLY DIVIDED INTO
FEW-SHOT METHODS AND FSFG METHODS
with the attention maps generated from the last layer output
can further improve the performance.
In addition, we investigated the impact of two different fea-
ture fusion ways in the third branch on different datasets and
different backbones, i.e., the first way is obtaining attention
maps from the second layer output to supplement fine-grained
details to the last layer output, and the second way is obtaining
attention maps from the last layer output to help the second
layer locate fine-grained information and filter background
information (we ultimately adopt in this paper). As shown in
Table VIII, the first way achieves the better performance of
ResNet-12 on CUB_cropped dataset, possibly because when
TABLE VI
ABLATION STUDIES ON AIS LOSS(AIS) AND MLI NETWORK(MLI).
THE BEST RESULTS ARE HIGHLIGHTED IN BOLD.
BASE MODEL IS PROTONET
Fig. 5.
Impact of two hyper-parameters of the proposed AIS loss in 1-shot
scenarios on ProtoNet. The best result is highlighted in bold.
TABLE VII
THE PERFORMANCE OF DIFFERENT LAYERS COMBINED IN VARIOUS
WAYS ON THE CONV-4 BACKBONE USING CUB_CROPPED DATASET. THE
BEST RESULTS ARE HIGHLIGHTED IN BOLD. Concat(layer x + y)
DENOTES INTEGRATING THE x-TH LAYER AND THE x-TH LAYER
FEATURE VECTORS BY CONCATENATING. MLI (layer x + y)
DENOTES OUR MLI NETWORK RESERVES THE BRANCH OF
THE x-TH LAYER AND THE y-TH LAYER
the dataset is cropped and the network is relatively deep, using
the feature map output from the second layer to generate atten-
tion maps could help the last layer retain more fine-grained
texture details without introducing much background noise.
However, in other cases, the second way performs better.
For datasets with more background information and shallow
networks, using the second layer output to generate attention
maps may introduce more background information, and the
high-level features from the last layer more accurately focus
on the target object area. So using the high-level features to
generate attention maps could help the second layer output
better select target fine-grained texture details information.
The visualization results in Fig. 9 also confirm this viewpoint.
Therefore, we ultimately adopt the second feature fusion way
because it is more universal.
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 10 页]

ZHAO et al.: AIS LOSS GUIDED MLI FOR FSFG
3787
TABLE VIII
THE PERFORMANCE OF TWO DIFFERENT FEATURE FUSION METHODS OF
THE THIRD BRANCH WHEN ALL THREE BRANCHES ARE PRESERVED.
a mask b DENOTES OBTAINING ATTENTION MAPS FROM THE a-TH
LAYER OUTPUT TO MASK THE b-TH LAYER OUTPUT
Fig. 6.
Validation accuracy curve of cross-entropy loss and our AIS loss.
4) Comparison to Other Loss Functions: We compared the
validation accuracy curve of cross-entropy loss and our AIS
loss on ProtoNet using Conv-4 backbone and CUB_cropped
dataset. The original learning curves are shown in Fig. 6a,
and the accuracy curve after Min-Max scaling could show the
stability difference more clearly, as shown in Fig. 6b. It can
be seen that the learning curve of cross-entropy loss fluctuates
greatly at both the initial stage and after convergence. AIS
loss, which uses the margin based on the threshold, makes the
model reach higher accuracy faster, converging more stably
and more accurately with limited fine-grained instances.
In addition, to further evaluate the effectiveness of the
proposed AIS loss in the FSFG problem, we analyzed and
compared it with other loss functions, including widely
adopted cross-entropy loss and its modified version, as well
as some representative metric learning losses, i.e., Triplet loss,
MS loss, Proxy-NCA loss, and Proxy-Anchor loss, particularly
including loss functions that add margin to cross-entropy loss,
i.e., SphereFace loss, Cosface loss, and Arcface loss. Among
them, the modified cross-entropy loss used by some methods
improves the performance of common cross-entropy loss to
some extent by adding a trainable scale layer outside the cosine
similarity. Since the limited number of prototypes, Triplet loss
uses all available triplet tuples without hard sample mining.
To use the proxy-based losses and loss functions based on
cross-entropy loss in the few-shot learning schema, the proxy
parameters in proxy-based losses and the classification weight
in loss functions based on cross-entropy loss are replaced by
prototypes for each class. The experimental results are given
in Table IX.
TABLE IX
RESULTS OF ADOPTING DIFFERENT LOSS FUNCTIONS ON PROTONET
WITH THE CONV-4 BACKBONE. THE BEST RESULTS ARE
HIGHLIGHTED IN BOLD
Our AIS loss significantly outperforms other existing loss
functions in the FSFG problem. Among them, the method
that exhibits the closest performance to our loss function
is ArcFace loss; however, significant differences still exist.
These results show that existing loss functions are not suitable
for being directly used in FSFG, and further demonstrate
the necessity of loss functions particularly designed. In the
following paragraph, we try to give detailed analyses of why
they cannot achieve good performance.
Firstly, Triplet loss [13] requires a sufficient number of
triplets for training and accelerates convergence through hard
sample mining. However, in each few-shot classification task,
the triplets that can be formed are limited, so the capacity
of Triplet loss cannot be fully utilized. Besides, Triplet loss
uses ReLU, which is less generalized than smooth Softplus,
to establish constraints. Similarly, MS loss [16] improves
performance by pair mining and pair weighting, but its perfor-
mance is also constrained when training instances are scarce.
Moreover, although proxy and prototype have similar mean-
ings, the performance of existing proxy-based losses is worse
than cross-entropy loss because of the inadequate or unrea-
sonable optimization objectives. Specifically, Proxy-NCA loss
[14] aims to minimize the distance between queries and
their corresponding class prototypes, while maximizing the
distance between queries and prototypes from different classes.
However, there is a large intra-class variance in fine-grained
images, which requires a certain degree of freedom within the
same class rather than simply minimizing the distance between
the queries and prototype of the same class. Proxy-Anchor
loss [15] forces the cosine similarity between a prototype and
queries from the same class to be greater than a positive value,
and the cosine similarity between a prototype and all queries
from different classes to be smaller than a negative value. This
is equivalent to forcing all queries from different classes to be
on one hemisphere when optimizing on a unit sphere, which
is overly restrictive and unreasonable for few-shot learning
schema so that the model cannot converge under its guidance.
Finally, SphereFace loss [17], CosFace loss [18], and
ArcFace loss [19] each add different types of margin to
the cross-entropy loss, including multiplicative angular mar-
gin, additive cosine margin, and additive angular margin,
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 11 页]

3788
IEEE TRANSACTIONS ON IMAGE PROCESSING, VOL. 33, 2024
TABLE X
COMPARING THE PERFORMANCE OF EXISTING METHODS EMPLOYING
DIFFERENT LOSS FUNCTIONS WITH THE CONV-4 BACKBONE. THE
BEST RESULTS ARE HIGHLIGHTED IN BOLD
Fig. 7.
Classification results under the large-way 1-shot setting with the
Conv-4 backbone on the CUB_cropped dataset.
respectively. Due to the better geometric attribute of additive
angular margin, i.e., it has an exact correspondence to the
geodesic distance, ArcFace loss performs the best among the
three. However, their objectives remain centered on enhancing
intra-class compactness and inter-class discrepancy.
Different from them, our AIS loss aims to constrain the
prototypes by maintaining a specified distance from the preset
threshold. It directly constrains the absolute distance between
all prototypes and the query, and indirectly forces prototypes
to move away from each other while preserving intra-class
diversity for fine-grained categories.
5) Applying Our Loss Function to Other Methods: The
proposed AIS loss can also be applied to other existing
methods with a loss function input format consistent with that
of ProtoNet. The results of these methods on the CUB_raw
dataset with different losses are summarized in Table X.
Cosine Network as a part of BSNet [5], which only uses
cosine similarity measure, achieves even better performance
than BSNet in 1-shot by applying our AIS loss. Besides,
replacing the loss of BSNet with AIS loss also makes its
results better than before. Therefore, AIS loss can boost the
performance of other existing methods and obtain better results
by replacing their original loss function.
6) Large-Way 1-Shot Classification: To further substantiate
the superiority of our proposed method and showcase its
scalability with respect to the number of classes, we com-
pare our proposed method with the baseline ProtoNet [7],
as well as other state-of-the-art methods, such as TDM [6] and
Bi-FRN [28].
From the results in Fig. 7, our proposed method demon-
strates a significant superiority over other methods across
all settings, including 10-way 1-shot, 15-way 1-shot, 20-way
1-shot, and 50-way 1-shot. This underscores the generalization
Fig. 8.
Visualization of feature space with t-SNE on the CUB_cropped test
dataset, where different colors represent different classes.
TABLE XI
THE EXPERIMENTAL RESULTS ON DEEP NETWORKS. THE BEST
RESULTS ARE HIGHLIGHTED IN BOLD
and scalability abilities of our method, enabling it to perform
well even in the face of challenging tasks.
7) Deep Network as Backbone: To demonstrate that our
method exhibits consistently superior performance on deep
networks, we compare our proposed method with some
state-of-the-art methods using ResNet-50 and ResNet-101 on
CUB_raw in Table XI.
E. Visualization
1) Visualization of Feature Space: To further demonstrate
the effectiveness of the proposed method more intuitively,
Fig. 8 shows the t-SNE visualization results in four scenarios
on the Conv-4 backbone, i.e., the baseline model ProtoNet
(Base), baseline model using AIS loss (Base+AIS), baseline
model using MLI network (Base+MLI), and our AIS-MLI
method (Base+AIS+MLI). We randomly selected five novel
classes from the CUB_cropped test set and 50 instances from
each class.
According to Fig. 8a, the baseline model produces unsatis-
factory results, class boundaries are unclear, and classes with
high similarity are not distinguished. Furthermore, when using
only the AIS loss without the MLI network, under the premise
where samples are already distinctly clustered, misclassified
samples are still primarily situated within the clusters, as
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 12 页]

ZHAO et al.: AIS LOSS GUIDED MLI FOR FSFG
3789
Fig. 9.
Visualization of the feature maps from different layers under our MLI network with the Conv-4 backbone on the CUB_raw test dataset. The first
column is the input images. The second to fourth columns are the backbone network output of the second, third, and last layers, respectively. The last five
columns are the second layer output selected by the last layer output. M1 −M5 represents the first to fifth attention maps from the output of the last layer.
shown in Fig. 8b. This suggests that these samples are indis-
tinguishable at the feature level, meaning that the features
extracted by the model are insufficient to differentiate the
categories to which these samples belong. Such a problem is
almost impossible to resolve solely through the loss function.
As shown in Fig. 8c, the MLI network enhances the model’s
ability to capture and extract fine-grained details, providing
sufficient fine-grained information. It preliminary facilitates a
more effective differentiation of samples from different classes
in the feature space, significantly reducing the number of
samples that are indistinguishable at the feature level. In such
a scenario, with a more appropriately designed loss function
that provides better guidance, there is a possibility of correctly
classifying these samples. Finally, Fig. 8d clearly shows that,
by combining MLI network and AIS loss, while achieving
greater intra-class compactness and inter-class discrepancy,
there is also a reduction in the number of misclassified
samples, and they no longer appear within the clusters.
Therefore, in situations where there is sufficient information
provided by the sample, a higher-quality loss function is
more conducive to optimizing the feature space in a superior
direction. However, if the initial information is insufficient,
a superior loss function still may result in inaccurate judg-
ments. These further confirm the close connection between
our MLI network and AIS loss in the FSFG task, highlighting
the essential role played by each component.
2) Visualization of the Feature Map: We randomly selected
four images from CUB_raw test dataset and visualized the
feature maps from different layers under our MLI network
with Conv-4 backbone as shown in Fig. 9. The first column
is the input images, and the second to fourth columns are the
backbone network output of the second, third, and last layers,
respectively. As observed in the second to fourth columns,
the backbone network outputs of different depths exhibit
different characteristics. Moreover, guided by the AIS loss, our
MLI network demonstrates enhanced capability in extracting
fine-grained features from critical regions, as exemplified in
the last five columns. This underscores the necessity and
rationale behind our MLI network in excavating and leveraging
features across multiple layers.
To be specific, the outputs of the last layer Fl tend to focus
on overall features within a larger context, lacking attention to
local details; the output of the third layer Ft tends to emphasize
specific local details, but its focus often remains confined to
the most salient parts, neglecting other regions; the output of
the second layer Fs emphasizes fine-grained texture details,
but for images with complex backgrounds, as seen in the
second and third rows, it tends to focus on a lot of background
information.
In summary, the information provided by these three layers
is complementary, but utilizing information from the second
layer directly may introduce additional noise. This aspect is
further demonstrated through the experiments in Table VII:
the performance of MLI (layer 3 + 4) is superior to that of
only layer 4, yet the combination of MLI (layer 3 + 4) with
layer 2 results in a slight performance decrease.
Therefore, the characteristics of different layers can be
summarized as follows: the last layer Fl provides an over-
all description of the target, and the third layer Ft offers
crucial fine-grained discriminative features. The second layer
Fs, by utilizing attention maps M from the last layer, not
only excludes background information but also further selects
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 13 页]

3790
IEEE TRANSACTIONS ON IMAGE PROCESSING, VOL. 33, 2024
Fig. 10.
Failure cases in 5-way 1-shot tasks are showcased. The image
enclosed in green corresponds to the correct support image with the same
label as the query, while the red box indicates the misclassified support image
with the highest score.
several areas most relevant to class discrimination, achieving
the capture of additional fine-grained discriminative features
overlooked by the third layer (as shown in the last five columns
of the figure). From the experimental results, the combination
of outputs from the three layers with different focuses yields
a significant performance improvement.
3) Visualization of the Failure Cases: Several failure cases
under the 5-way 1-shot setting are illustrated in Fig. 10. The
examples are presented for four target datasets.
Despite our method optimizing the feature space and incor-
porating fine-grained and local information into the feature
learning process, when the query or support image fails to pro-
vide crucial class-discriminative information, the model tends
to rely on posture or hue for classification. For example, the
pattern on the wings of a bird becomes blurred due to lighting
conditions, so the model misclassified it into the category
of a support image with a similar posture. This ensures the
method’s accuracy on images of lower quality but also results
in a small number of failure cases. Existing FSFG methods
have not effectively addressed the above issue, indicating that
this could be a promising direction for future research.
V. CONCLUSION
In this paper, we proposed an Angular ISotonic loss guided
Multi-Layer Integration network (AIS-MLI) for few-shot fine-
grained image classification (FSFG). The Angular ISotonic
(AIS) loss provides a moderate and rational optimization
direction for the feature space, aiding the network’s learn-
ing and convergence in the FSFG problem. Furthermore,
the Multi-Layer Integration (MLI) network characterizes the
object features from various perspectives, providing the AIS
loss with a more comprehensive feature space. The AIS-MLI
shows consistent and substantial accuracy gains on four fine-
grained benchmarks. Currently, AIS loss only considers the
FSFG problem, which is defined as few-shot classification on
a single fine-grained dataset. However, the cross-domain few-
shot problem, which is more flexible and practical than the
conventional one, has recently attracted increasing attention.
We intend to study the cross-domain few-shot problem in the
future.
REFERENCES
[1] J. Fu, H. Zheng, and T. Mei, “Look closer to see better: Recurrent atten-
tion convolutional neural network for fine-grained image recognition,”
in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), Jul. 2017,
pp. 4476–4484.
[2] D. Chang et al., “The devil is in the channels: Mutual-channel loss for
fine-grained image classification,” IEEE Trans. Image Process., vol. 29,
pp. 4683–4695, 2020.
[3] W. Deng, J. Marsh, S. Gould, and L. Zheng, “Fine-grained classification
via categorical memory networks,” IEEE Trans. Image Process., vol. 31,
pp. 4186–4196, 2022.
[4] X. Wei, P. Wang, L. Liu, C. Shen, and J. Wu, “Piecewise classifier
mappings: Learning fine-grained learners for novel categories with few
examples,” IEEE Trans. Image Process., vol. 28, no. 12, pp. 6116–6125,
Dec. 2019.
[5] X. Li, J. Wu, Z. Sun, Z. Ma, J. Cao, and J. Xue, “BSNet: Bi-similarity
network for few-shot fine-grained image classification,” IEEE Trans.
Image Process., vol. 30, pp. 1318–1331, 2021.
[6] S. Lee, W. Moon, and J.-P. Heo, “Task discrepancy maximization for
fine-grained few-shot classification,” in Proc. IEEE/CVF Conf. Comput.
Vis. Pattern Recognit. (CVPR), Aug. 2022, pp. 5321–5330.
[7] J. Snell, K. Swersky, and R. S. Zemel, “Prototypical networks for few-
shot learning,” in Proc. Adv. Neural Inf. Process. Syst. (NIPS), vol. 30,
2017, pp. 4077–4087.
[8] F.
Sung,
Y.
Yang,
L.
Zhang,
T.
Xiang,
P.
H.
S.
Torr,
and
T. M. Hospedales, “Learning to compare: Relation network for few-
shot learning,” in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit.,
Jun. 2018, pp. 1199–1208.
[9] J. Cheng, F. Hao, L. Liu, and D. Tao, “Imposing semantic consistency
of local descriptors for few-shot learning,” IEEE Trans. Image Process.,
vol. 31, pp. 1587–1600, 2022.
[10] Y. Wu et al., “Object-aware long-short-range spatial alignment for few-
shot fine-grained image classification,” in Proc. 29th ACM Int. Conf.
Multimedia, Oct. 2021, pp. 107–115.
[11] H. Tang, C. Yuan, Z. Li, and J. Tang, “Learning attention-guided pyra-
midal features for few-shot fine-grained recognition,” Pattern Recognit.,
vol. 130, Oct. 2022, Art. no. 108792.
[12] J. Xu, H. M. Le, M. Huang, S. Athar, and D. Samaras, “Variational
feature disentangling for fine-grained few-shot classification,” in Proc.
IEEE/CVF Int. Conf. Comput. Vis. (ICCV), Sep. 2021, pp. 8792–8801.
[13] F. Schroff, D. Kalenichenko, and J. Philbin, “FaceNet: A unified
embedding for face recognition and clustering,” in Proc. IEEE Conf.
Comput. Vis. Pattern Recognit. (CVPR), Jun. 2015, pp. 815–823.
[14] Y. Movshovitz-Attias, A. Toshev, T. K. Leung, S. Ioffe, and S. Singh,
“No fuss distance metric learning using proxies,” in Proc. IEEE Int.
Conf. Comput. Vis. (ICCV), Oct. 2017, pp. 360–368.
[15] S. Kim, D. Kim, M. Cho, and S. Kwak, “Proxy anchor loss for
deep metric learning,” in Proc. IEEE/CVF Conf. Comput. Vis. Pattern
Recognit. (CVPR), Jun. 2020, pp. 3235–3244.
[16] X. Wang, X. Han, W. Huang, D. Dong, and M. R. Scott, “Multi-
similarity loss with general pair weighting for deep metric learning,”
in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit., Jun. 2019,
pp. 5022–5030.
[17] W. Liu, Y. Wen, Z. Yu, M. Li, B. Raj, and L. Song, “SphereFace:
Deep hypersphere embedding for face recognition,” in Proc. IEEE Conf.
Comput. Vis. Pattern Recognit. (CVPR), Jul. 2017, pp. 6738–6746.
[18] H. Wang et al., “CosFace: Large margin cosine loss for deep face
recognition,” in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit.,
Jun. 2018, pp. 5265–5274.
[19] J. Deng, J. Guo, J. Yang, N. Xue, I. Kotsia, and S. Zafeiriou, “ArcFace:
Additive angular margin loss for deep face recognition,” IEEE Trans.
Pattern Anal. Mach. Intell., vol. 44, no. 10, pp. 5962–5979, Oct. 2022.
[20] C. Finn, P. Abbeel, and S. Levine, “Model-agnostic meta-learning for
fast adaptation of deep networks,” in Proc. 34th Int. Conf. Mach. Learn.,
vol. 70, Aug. 2017, pp. 1126–1135.
[21] K. Lee, S. Maji, A. Ravichandran, and S. Soatto, “Meta-learning with
differentiable convex optimization,” in Proc. IEEE/CVF Conf. Comput.
Vis. Pattern Recognit. (CVPR), Jun. 2019, pp. 10649–10657.
[22] O. Vinyals, C. Blundell, T. Lillicrap, and D. Wierstra, “Matching
networks for one shot learning,” in Proc. Adv. Neural Inf. Process. Syst.
(NIPS), 2016, pp. 3630–3638.
[23] K. Li, Y. Zhang, K. Li, and Y. Fu, “Adversarial feature hallucination
networks for few-shot learning,” in Proc. IEEE/CVF Conf. Comput. Vis.
Pattern Recognit. (CVPR), Jun. 2020, pp. 13467–13476.
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 14 页]

ZHAO et al.: AIS LOSS GUIDED MLI FOR FSFG
3791
[24] Y. Zhu, C. Liu, and S. Jiang, “Multi-attention meta learning for few-
shot fine-grained image recognition,” in Proc. 29th Int. Joint Conf. Artif.
Intell., Jul. 2020, pp. 1090–1096.
[25] C. Wang, H. Fu, and H. Ma, “PaCL: Part-level contrastive learning for
fine-grained few-shot image classification,” in Proc. 30th ACM Int. Conf.
Multimedia, Oct. 2022, pp. 6416–6424.
[26] S.-L. Xu, F. Zhang, X.-S. Wei, and J. Wang, “Dual attention networks
for few-shot fine-grained recognition,” in Proc. AAAI Conf. Artif. Intell.,
Jun. 2022, vol. 36, no. 3, pp. 2911–2919.
[27] D. Wertheimer, L. Tang, and B. Hariharan, “Few-shot classification with
feature map reconstruction networks,” in Proc. IEEE/CVF Conf. Comput.
Vis. Pattern Recognit. (CVPR), Jun. 2021, pp. 8012–8021.
[28] J. Wu et al., “Bi-directional feature reconstruction network for fine-
grained few-shot image classification,” in Proc. AAAI Conf. Artif. Intell.,
2023, pp. 2821–2829.
[29] X. Tong, R. Wang, X. Cao, and W. Ren, “Semantic correlations loss:
Improving model interpretability for multi-class classification,” in Proc.
IEEE Int. Conf. Big Data (Big Data), Dec. 2019, pp. 5070–5079.
[30] Q. Qian et al., “SoftTriple loss: Deep metric learning without triplet sam-
pling,” in Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV), Oct. 2019,
pp. 6449–6457.
[31] X. He, Y. Peng, and J. Zhao, “Which and how many regions to gaze:
Focus discriminative regions for fine-grained visual categorization,” Int.
J. Comput. Vis., vol. 127, no. 9, pp. 1235–1255, Sep. 2019.
[32] Y. Hu et al., “RAMS-Trans: Recurrent attention multi-scale transformer
for fine-grained image recognition,” in Proc. 29th ACM Int. Conf.
Multimedia, Oct. 2021, pp. 4239–4248.
[33] X. Yang, Y. Wang, K. Chen, Y. Xu, and Y. Tian, “Fine-grained
object classification via self-supervised pose alignment,” in Proc.
IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), Jun. 2022,
pp. 7389–7398.
[34] S. Huang, X. Wang, and D. Tao, “Stochastic partial swap: Enhanced
model generalization and interpretability for fine-grained recognition,”
in Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV), Oct. 2021,
pp. 600–609.
[35] S. Ye et al., “Discriminative suprasphere embedding for fine-grained
visual categorization,” IEEE Trans. Neural Netw. Learn. Syst., vol. 35,
no. 4, pp. 5092–5102, Apr. 2024.
[36] Y. Shu, B. Yu, H. Xu, and L. Liu, “Improving fine-grained visual
recognition in low data regimes via self-boosting attention mechanism,”
in Proc. Eur. Conf. Comput. Vis. (ECCV), vol. 13685, S. Avidan,
G. J. Brostow, M. Cissé, G. M. Farinella, and T. Hassner, Eds., 2022,
pp. 449–465.
[37] R. Du et al., “Fine-grained visual classification via progressive multi-
granularity training of jigsaw patches,” in Proc. 16th Eur. Conf. Comput.
Vis., vol. 12365, A. Vedaldi, H. Bischof, T. Brox, and J. Frahm, Eds.,
Aug. 2020, pp. 153–168, doi: 10.1007/978-3-030-58565-5_10.
[38] R. Du, J. Xie, Z. Ma, D. Chang, Y. Song, and J. Guo, “Progressive learn-
ing of category-consistent multi-granularity features for fine-grained
visual classification,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 44,
no. 12, pp. 9521–9535, Dec. 2022.
[39] H. Sun, X. He, and Y. Peng, “SIM-Trans: Structure information mod-
eling transformer for fine-grained visual categorization,” in Proc. 30th
ACM Int. Conf. Multimedia (ACM MM), Oct. 2022, pp. 5853–5861.
[40] Z. Xue, J. Du, D. Du, W. Ren, and S. Lyu, “Deep correlated pre-
dictive subspace learning for incomplete multi-view semi-supervised
classification,” in Proc. 28th Int. Joint Conf. Artif. Intell., Aug. 2019,
pp. 4026–4032.
[41] C. Wah, S. Branson, P. Welinder, P. Perona, and S. J. Belongie,
“The Caltech-UCSD birds-200-2011 dataset,” California Inst. Technol.,
Pasadena, CA, USA, Tech. Rep. CNS-TR-2011-001, 2011.
[42] W. Chen, Y. Liu, Z. Kira, Y. F. Wang, and J. Huang, “A closer look at
few-shot classification,” in Proc. Int. Conf. Learn. Represent., 2019.
[43] H. Ye, H. Hu, D. Zhan, and F. Sha, “Few-shot learning via embedding
adaptation with set-to-set functions,” in Proc. IEEE/CVF Conf. Comput.
Vis. Pattern Recognit. (CVPR), Jun. 2020, pp. 8805–8814.
[44] C. Zhang, Y. Cai, G. Lin, and C. Shen, “DeepEMD: Few-shot image
classification with differentiable Earth mover’s distance and structured
classifiers,” in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit.
(CVPR), Jun. 2020, pp. 12200–12210.
[45] A. Khosla, N. Jayadevaprakash, B. Yao, and L. Fei-Fei, “Novel
dataset for fine-grained image categorization: Stanford dogs,” in Proc.
IEEE/CVF Conf. Comput. Vis. Pattern Recognit. Workshops, Jun. 2012.
[46] G. Van Horn et al., “The iNaturalist species classification and detection
dataset,” in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit.,
Jun. 2018, pp. 8769–8778.
[47] D. Wertheimer and B. Hariharan, “Few-shot learning with localization
in realistic settings,” in Proc. IEEE/CVF Conf. Comput. Vis. Pattern
Recognit. (CVPR), Jun. 2019, pp. 6551–6560.
[48] Z. Chen, J. Ge, H. Zhan, S. Huang, and D. Wang, “Pareto self-supervised
training for few-shot learning,” in Proc. IEEE/CVF Conf. Comput. Vis.
Pattern Recognit. (CVPR), Jun. 2021, pp. 13658–13667.
[49] J. Hong et al., “Reinforced attention for few-shot learning and beyond,”
in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR),
Jun. 2021, pp. 913–923.
[50] J. Kim, T. Kim, S. Kim, and C. D. Yoo, “Edge-labeling graph neural
network for few-shot learning,” in Proc. IEEE/CVF Conf. Comput. Vis.
Pattern Recognit. (CVPR), Jun. 2019, pp. 11–20.
[51] J. Zhao, Y. Yang, X. Lin, J. Yang, and L. He, “Looking wider for better
adaptive representation in few-shot learning,” in Proc. AAAI Conf. Artif.
Intell., 2021, pp. 10981–10989.
[52] Y. Chen, X. Wang, Z. Liu, H. Xu, and T. Darrell, “A new meta-baseline
for few-shot learning,” 2020, arXiv:2003.04390.
[53] W. Li, L. Wang, J. Xu, J. Huo, Y. Gao, and J. Luo, “Revisiting local
descriptor based image-to-class measure for few-shot learning,” in Proc.
IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), Jun. 2019,
pp. 7260–7268.
[54] C. Simon, P. Koniusz, R. Nock, and M. Harandi, “Adaptive subspaces
for few-shot learning,” in Proc. IEEE/CVF Conf. Comput. Vis. Pattern
Recognit. (CVPR), Jun. 2020, pp. 4135–4144.
[55] C. Doersch, A. Gupta, and A. Zisserman, “Crosstransformers: Spatially-
aware few-shot transfer,” in Proc. Adv. Neural Inf. Process. Syst., 2020,
pp. 21981–21993.
[56] Y. Wang, C. Xu, C. Liu, L. Zhang, and Y. Fu, “Instance credibility
inference for few-shot learning,” in Proc. IEEE/CVF Conf. Comput. Vis.
Pattern Recognit. (CVPR), Jun. 2020, pp. 12833–12842.
[57] D. Kang, H. Kwon, J. Min, and M. Cho, “Relational embedding for few-
shot classification,” in Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV),
Dec. 2021, pp. 8802–8813.
[58] N. Fei, Y. Gao, Z. Lu, and T. Xiang, “Z-score normalization, hubness,
and few-shot learning,” in Proc. IEEE/CVF Int. Conf. Comput. Vis.
(ICCV), Oct. 2021, pp. 142–151.
[59] F. Hao, F. He, J. Cheng, and D. Tao, “Global-local interplay in semantic
alignment for few-shot learning,” IEEE Trans. Circuits Syst. Video
Technol., vol. 32, no. 7, pp. 4351–4363, Jul. 2022.
[60] J. Zhang, X. Zhang, and Z. Wang, “Task encoding with distribution
calibration for few-shot learning,” IEEE Trans. Circuits Syst. Video
Technol., vol. 32, no. 9, pp. 6240–6252, Sep. 2022.
[61] C. Cao and Y. Zhang, “Learning to compare relation: Semantic align-
ment for few-shot learning,” IEEE Trans. Image Process., vol. 31,
pp. 1462–1474, 2022.
[62] Y. Liu, W. Zhang, C. Xiang, T. Zheng, D. Cai, and X. He, “Learning to
affiliate: Mutual centralized learning for few-shot classification,” in Proc.
IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), Jun. 2022,
pp. 14391–14400.
[63] B. Shi, W. Li, J. Huo, P. Zhu, L. Wang, and Y. Gao, “Global-
and local-aware feature augmentation with semantic orthogonality for
few-shot image classification,” Pattern Recognit., vol. 142, Oct. 2023,
Art. no. 109702.
[64] L. Dong, W. Zhai, and Z. Zha, “Exploring tuning characteristics of
ventral stream’s neurons for few-shot image classification,” in Proc.
AAAI Conf. Artif. Intell., 2023, pp. 534–542.
[65] P. Mangla, M. Singh, A. Sinha, N. Kumari, V. N. Balasubramanian,
and B. Krishnamurthy, “Charting the right manifold: Manifold mixup
for few-shot learning,” in Proc. IEEE Winter Conf. Appl. Comput. Vis.
(WACV), Mar. 2020, pp. 2207–2216.
[66] B. Liu et al., “Negative margin matters: Understanding margin in few-
shot classification,” in Proc. Eur. Conf. Comput. Vis., vol. 12349, 2020,
pp. 438–455.
[67] A. Afrasiyabi, J.-F. Lalonde, and C. Gagné, “Associative alignment for
few-shot image classification,” in Proc. Eur. Conf. Comput. Vis., 2020,
pp. 18–35.
[68] A. Afrasiyabi, J.-F. Lalonde, and C. Gagn’e, “Mixture-based feature
space learning for few-shot image classification,” in Proc. IEEE/CVF
Int. Conf. Comput. Vis. (ICCV), Jun. 2021, pp. 9021–9031.
[69] S. Huang, M. Zhang, Y. Kang, and D. Wang, “Attributes-guided and
pure-visual attention alignment for few-shot recognition,” in Proc. AAAI
Conf. Artif. Intell., 2021, vol. 35, no. 9, pp. 7840–7847.
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply. 

## [第 15 页]

3792
IEEE TRANSACTIONS ON IMAGE PROCESSING, VOL. 33, 2024
[70] Z. Zhou, X. Qiu, J. Xie, J. Wu, and C. Zhang, “Binocular mutual learning
for improving few-shot classification,” in Proc. IEEE/CVF Int. Conf.
Comput. Vis. (ICCV), Oct. 2021, pp. 8382–8391.
[71] R. Ma et al., “Learning instance and task-aware dynamic kernels for
few-shot learning,” in Proc. Eur. Conf. Comput. Vis., vol. 13680, 2022,
pp. 257–274.
[72] Z. Ji, Z. Hou, X. Liu, Y. Pang, and J. Han, “Information symmetry mat-
ters: A modal-alternating propagation network for few-shot learning,”
IEEE Trans. Image Process., vol. 31, pp. 1520–1531, 2022.
[73] T. Yu, S. He, Y.-Z. Song, and T. Xiang, “Hybrid graph neural networks
for few-shot learning,” in Proc. AAAI Conf. Artif. Intell., 2022, vol. 36,
no. 3, pp. 3179–3187.
[74] A. Afrasiyabi, H. Larochelle, J.-F. Lalonde, and C. Gagné, “Matching
feature sets for few-shot image classification,” in Proc. IEEE/CVF Conf.
Comput. Vis. Pattern Recognit. (CVPR), Jun. 2022, pp. 9004–9014.
[75] P. Chikontwe, S. Kim, and S. H. Park, “CAD: Co-adapting discriminative
features for improved few-shot classification,” in Proc. IEEE/CVF Conf.
Comput. Vis. Pattern Recognit. (CVPR), Jun. 2022, pp. 14534–14543.
[76] Y. Zhou, Y. Guo, S. Hao, and R. Hong, “Hierarchical prototype refine-
ment with progressive inter-categorical discrimination maximization for
few-shot learning,” IEEE Trans. Image Process., vol. 31, pp. 3414–3429,
2022.
[77] H. Cheng, S. Yang, J. T. Zhou, L. Guo, and B. Wen, “Frequency
guidance matters in few-shot learning,” in Proc. IEEE/CVF Int. Conf.
Comput. Vis. (ICCV), Oct. 2023, pp. 11814–11824.
[78] J. Zhao, X. Lin, J. Zhou, J. Yang, L. He, and Z. Yang, “Knowledge-
based fine-grained classification for few-shot learning,” in Proc. IEEE
Int. Conf. Multimedia Expo. (ICME), Jul. 2020, pp. 1–6.
[79] S. Tian, H. Tang, and L. Dai, “Coupled patch similarity network FOR
one-shot fine-grained image recognition,” in Proc. IEEE Int. Conf. Image
Process. (ICIP), Sep. 2021, pp. 2478–2482.
[80] Z. Zha, H. Tang, Y. Sun, and J. Tang, “Boosting few-shot fine-grained
recognition with background suppression and foreground alignment,”
IEEE Trans. Circuits Syst. Video Technol., vol. 33, no. 8, pp. 3947–3961,
Aug. 2023.
[81] B. Munjal, A. Flaborea, S. Amin, F. Tombari, and F. Galasso, “Query-
guided networks for few-shot fine-grained classification and person
search,” Pattern Recognit., vol. 133, Jan. 2023, Art. no. 109049.
[82] W. Li, J. Xu, J. Huo, L. Wang, Y. Gao, and J. Luo, “Distribution
consistency based covariance metric networks for few-shot learning,” in
Proc. Conf. AAAI Artif. Intell., vol. 33, no. 1, Jul. 2019, pp. 8642–8649.
[83] C. Dong, W. Li, J. Huo, Z. Gu, and Y. Gao, “Learning task-aware local
representations for few-shot learning,” in Proc. Int. Joint Conf. Artif.
Intell., Jul. 2020, pp. 716–722.
[84] H. Huang, J. Zhang, J. Zhang, J. Xu, and Q. Wu, “Low-rank pairwise
alignment bilinear network for few-shot fine-grained image classifica-
tion,” IEEE Trans. Multimedia, vol. 23, pp. 1666–1680, 2021.
[85] H. Huang, J. Zhang, L. Yu, J. Zhang, Q. Wu, and C. Xu, “TOAN: Target-
oriented alignment network for fine-grained image categorization with
few labeled samples,” IEEE Trans. Circuits Syst. Video Technol., vol. 32,
no. 2, pp. 853–866, Feb. 2022.
Li-Jun Zhao received the bachelor’s degree in soft-
ware engineering from Shandong University, Jinan,
China, in 2022, where she is currently pursuing the
degree with the School of Software. Her current
research interests include machine learning, few-shot
learning, and fine-grained image analysis.
Zhen-Duo Chen received the bachelor’s degree in
computer science and technology and the Ph.D.
degree in software engineering from Shandong
University, Jinan, China, in 2016 and 2021, respec-
tively. He is currently an Associate Professor with
the School of Software, Shandong University. His
current research interests include machine learn-
ing, hashing-based retrieval, and fine-grained image
analysis.
Zhen-Xiang Ma received the bachelor’s degree
in software engineering from Shandong University,
Jinan, China, in 2022, where he is currently pursuing
the degree with the School of Software. His current
research interests include machine learning, few-shot
learning, and fine-grained image analysis.
Xin
Luo
received the Ph.D. degree in com-
puter science from Shandong University, Jinan,
China, in 2019. He is currently an Associate Pro-
fessor with the School of Software, Shandong
University. He has published more than 50 papers
on IEEE TRANSACTIONS ON IMAGE PROCESS-
ING, IEEE TRANSACTIONS ON KNOWLEDGE AND
DATA ENGINEERING, ACM MM, SIGIR, WWW,
and IJCAI. His research interests include machine
learning, multimedia retrieval, and computer vision.
He serves as a reviewer for the ACM International
Conference on Multimedia, International Joint Conference on Artificial Intel-
ligence, AAAI Conference on Artificial Intelligence, IEEE TRANSACTIONS
ON CYBERNETICS, Pattern Recognition, and other prestigious conferences
and journals.
Xin-Shun Xu (Senior Member, IEEE) received the
M.S. degree in computer science from Shandong
University, China, in 2002, and the Ph.D. degree in
computer science from Toyama University, Japan,
in 2005. In 2005, he joined the School of Computer
Science and Technology, Shandong University, as an
Associate Professor. In 2009, he joined the LAMDA
Group, Nanjing University, China, as a Postdoctoral
Fellow. From 2010 to 2017, he was a Professor with
the School of Computer Science and Technology,
Shandong University. He is currently a Professor
with the School of Software, Shandong University. He is also the Founder and
the Leader of the Machine Intelligence and Media Analysis (MIMA) Group,
Shandong University. He has published in IEEE TRANSACTIONS ON IMAGE
PROCESSING, IEEE TRANSACTIONS ON KNOWLEDGE AND DATA ENGI-
NEERING, IEEE TRANSACTIONS ON MULTIMEDIA, IEEE TRANSACTIONS
ON CIRCUITS AND SYSTEMS FOR VIDEO TECHNOLOGY, AAAI, CIKM,
IJCAI, MM, SIGIR, and WWW. His research interests include machine learn-
ing, information retrieval, data mining, and image/video analysis and retrieval.
He serves as a PC/SPC Member or a reviewer for various international
conferences and journals, such as AAAI, CIKM, CVPR, ICCV, International
Journal of Computing and Artificial Intelligence, IEEE TRANSACTIONS ON
MULTIMEDIA, IEEE TRANSACTIONS ON CIRCUITS AND SYSTEMS FOR
VIDEO TECHNOLOGY, IEEE TRANSACTIONS ON IMAGE PROCESSING,
IEEE TRANSACTIONS ON KNOWLEDGE AND DATA ENGINEERING, IEEE
TRANSACTIONS ON MULTIMEDIA, and IEEE TRANSACTIONS ON PATTERN
ANALYSIS AND MACHINE INTELLIGENCE.
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:07:22 UTC from IEEE Xplore. Restrictions apply.