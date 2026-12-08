---
type: source
title: "全文：Few-Shot Object Detection via Knowledge Transfer"
paper: "[[068 Few-Shot Object Detection via Knowledge]]"
source_file: "科研/第六周/Few-Shot_Object_Detection_via_Knowledge_Transfer.pdf"
chars: 33907
created: 2026-11-29
---

# 全文：Few-Shot Object Detection via Knowledge Transfer

> [!warning] 自动抽取
> 由 `tools/ingest_batch.py` 从原件抽取，未校对；公式、表格、图注可能丢失或错位。原件：`科研/第六周/Few-Shot_Object_Detection_via_Knowledge_Transfer.pdf`

## [第 1 页]

Few-Shot Object Detection via Knowledge Transfer
Geonuk Kim
Dept. Brain and Cognitive Engineering
Korea University
Seoul, Republic of Korea
geonuk kim@korea.ac.kr
Hong-Gyu Jung
Dept. Brain and Cognitive Engineering
Korea University
Seoul, Republic of Korea
hkjung00@korea.ac.kr
Seong-Whan Lee
Dept. Artiﬁcial Intelligence
Dept. Brain and Cognitive Engineering
Korea University
Seoul, Republic of Korea
sw.lee@korea.ac.kr
Abstract—Conventional methods for object detection usually
require substantial amounts of training data and annotated
bounding boxes. If there are only a few training data and
annotations, the object detectors easily overﬁt and fail to gener-
alize. It exposes the practical weakness of the object detectors.
On the other hand, human can easily master new reasoning
rules with only a few demonstrations using previously learned
knowledge. In this paper, we introduce a few-shot object detection
via knowledge transfer, which aims to detect objects from a
few training examples. Central to our method is prototypical
knowledge transfer with an attached meta-learner. The meta-
learner takes support set images that include the few examples of
the novel categories and base categories, and predicts prototypes
that represent each category as a vector. Then, the prototypes
reweight each RoI (Region-of-Interest) feature vector from a
query image to remodels R-CNN predictor heads. To facilitate
the remodeling process, we predict the prototypes under a
graph structure, which propagates information of the correlated
base categories to the novel categories with explicit guidance of
prior knowledge that represents correlations among categories.
Extensive experiments on the PASCAL VOC dataset veriﬁes the
effectiveness of the proposed method.
Index Terms—few-shot learning, object detection, knowledge
transfer
I. INTRODUCTION
Learning to localize and classify objects in an image is a
fundamental problem in computer vision. It has a wide range
of applications [1], [2], including robotics, autonomous vehi-
cles and video surveillance. With the success of convolutional
neural networks (CNN), great leaps have been achieved in the
object detection by remarkable works including Faster-R-CNN
[3], Mask R-CNN [4], YOLO [5] and SSD [6]. Despite of the
achievements, most object detectors suffer from an important
limitation: they rely on huge amounts of training data and
heavily annotated labels. For object detection, annotating the
data is very expensive, as it requires not only identifying
the categorical labels for all objects in the image but also
providing accurate localization information through bounding
box coordinates. This warrants a demand for effective object
This work was supported by Institute for Information & communica-
tions Technology Planning & Evaluation(IITP) grant funded by the Korea
government(MSIT) (No. 2017-0-01779, A machine learning and statistical
inference framework for explainable artiﬁcial intelligence; No. 2019-0-01371,
Development of brain-inspired AI with human-like intelligence; No. 2019-0-
00079, Artiﬁcial Intelligence Graduate School Program(Korea University)).
detectors that can generalize well from small amounts of anno-
tated data. Recently, several approaches [7], [8] have attempted
at resolving the few-shot object detection that aims to detect
the data-scarce novel categories as well as data-sufﬁcient
base categories. Those methods attach a meta-learner to an
existing object detector. The meta-learner takes support set
images that include the few examples of the novel categories
and a subset of examples from the base categories. Given
the support images, the meta-learner is expected to predict
categorical prototypes which are used to reweight the feature
maps from a query image to build category-discriminative
feature maps that remodel a prediction layer. However, in
those methods remodelling the prediction layers suffers from
a poor embedding space of the prototypes as they predict each
prototype independently without considering each others.
In contrast, human vision system is excellent at recognizing
new concepts even with less supervision by exploiting prior
knowledge accumulated from previous experiences as well as
maintaining performance to recognize base concepts [9]. With
inspiration from the human vision system, we introduce a few-
shot object detection via knowledge transfer (FSOD-KT).
In this theme, we integrate category correlations into a
deep neural network to guide exploiting information of base
categories to learn the novel concept. To achieve the goal, we
construct a meta-graph where each node refers to the prototype
of a category and each edge represents the semantic correlation
between the two corresponding categories, i.e., bicycle is
similar with motorbike, and dissimilar with bird. At this point,
we deﬁne the prior knowledge with a cosine similarity of
two corresponding word vectors from category names. With a
constructed meta-graph, we prepare to use a graph propagation
mechanism to transfer node messages through the graph. In
this way, it allows each category to derive information of the
correlated categories, and prototypes of novel categories to be
predicted with the additional information.
However, simply applying prior knowledge to guide the
model is not suitable, as there is a discrepancy between
prior knowledge from textual corpus and a given training
data distribution [10]. To solve the problem, we propagate
information along a skip connection as well as a meta-graph
to incorporate prior knowledge with the model elastically.
Then, with the predicted prototypes, each RoI feature map is
reweighted to remodel R-CNN predictor heads to detect novel
2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)
October 11-14, 2020. Toronto, Canada
978-1-7281-8526-2/20/$31.00 ©2020 IEEE
3564
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:09:31 UTC from IEEE Xplore. Restrictions apply. 

## [第 2 页]

and base categories in a category-wise reweighted feature map.
We summarize our contributions as follows: 1) We propose
to exploit prior knowledge as a form of a graph to guide
propagating information to help learn the prototypes of novel
categories for few-shot object detection. 2) Unlike previous
works that merely focus on the novel categories, we aim
to detect novel objects while simultaneously maintaining the
performance on base categories via considering each other. 3)
We conduct experiments on PASCAL VOC which is a widely
used dataset for object detection and show that the proposed
method outperforms existing methods.
II. RELATED WORKS
A. Object detection
There are wide range of research areas in computer vision
[11]–[14]. Among them, object detection is a fundamental
problem in computer vision. Deep learning based object de-
tection systems are divided into two approaches: a two-stage
object detector and a one-stage object detector. R-CNN series
[3], [4] represent a two-stage object detector to propose RoI
(Region-of-Interest) and clarify the RoI with classiﬁcation and
localization. Meanwhile, a one-stage object detector including
YOLO [5], SSD [6] and the variants directly detect an object
with a single fully convolutional network and show less
computation complexity than a two-stage detector as these are
proposal free methods.
B. Few-shot learning
Few-shot learning aims to recognize novel objects with a
given few training data and corresponding labels. Until now,
few-shot learning has achieved a lot of progress. Metric-
learning approaches [15], [16] try to learn an appropriate fea-
ture embedding space in which features of same-category ex-
amples are similar while those between different categories are
dissimilar. Meta-learning approaches [17]–[20] design to learn
a meta-learner to parameterize the optimization algorithm or
predict the parameters of a classiﬁer, so-called learning-to-
learn that can help the model adapt to new environments
quickly. Meanwhile, those existing methods simply focus on
image recognition. Recently, there are several attempts on few-
shot object detection using meta-learning. FSRW [7] and Meta
R-CNN [8] apply feature reweighting schemes to a one-stage
object detector (YOLOv2 [21]) and a two-stage object detector
(Faster R-CNN [3]), with the help of a meta-learner that takes
support images as well as bounding box annotations as inputs.
However, those methods suffer base category performance
drop during a ﬁne-tuning phase as optimization in predicting
prototypes of the novel category adapts the representation in
ways that harm the base category. Consequently, it makes an
overall performance drop in the methods.
C. Knowledge transfer visual reasoning
A wide range of prior knowledge has been explored to
incorporate the knowledge with various visual reasoning tasks
ranging from image classiﬁcation to visual relationship rea-
soning. As a pioneering work, [22] builds a knowledge graph
to correlate object categories and learn graph representation
to enhance image representation learning. [23] applies graph
convolutional network (GCN) [24] to explore semantic interac-
tion and direct map semantic vectors to classiﬁer parameters.
To explore high-level tasks, [11], [25], [26] considers the
correlations between speciﬁc object pairs and their correspond-
ing relationships to regularize scene graph generation and
thus alleviate the effect of the uneven distribution issue. In
a few-shot learning scenario, the latest work [27] constructs
a categorical hierarchy by semantic clusters and regularizes
prediction at each hierarchy. In a zero-shot learning scenario,
[28], [29] adopt object attributes as a proxy to learn a visual
representation of unseen categories. [30], [31] design to learn
semantic embeddings from a text corpus and exploit them
to bridge seen and unseen categories. [28], [29] consider
combining word embeddings and attributes to predict classiﬁer
weights of unseen categories by taking linear combinations
of synthetic base classiﬁer weights. However, none of those
works apply knowledge transfer for the few-shot object detec-
tion task which is a challenging problem in computer vision.
III. PROPOSED METHOD
A. Overview
An overview of the proposed FSOD-KT can be found in
Fig. 1. We attach a meta-learner to Faster R-CNN that shares
a backbone with Faster R-CNN. The meta-learner aims to
predict categorical prototypes from a support set with a pro-
totypical knowledge transfer module that propagates semantic
information in a meta-graph structure with prior knowledge. It
propagates information along with all pairs in the meta-graph
and provides additional information to predict a prototype
of each category. Then, the prototypes reweight each RoI
feature map extracted from a query image to remodel R-CNN
predictor heads to detect objects that are consistent with the
prototype represents.
B. Basis object detector
We use Faster R-CNN as a basis object detector that is
trained on base categories. It has two stages to classify and
localize each object in an image. In the ﬁrst stage, the region
proposal network (RPN) predicts each RoI where an object
might exist in a feature map from a CNN backbone. Then, RoI
feature vectors are sampled with RoI-Align [4]. At this point,
we ﬁnd that the RPN captures category agnostic objectness
features in an image. So, we use the RPN to propose RoIs
which are to be classiﬁed and localized for all categories.
C. Prototypical knowledge transfer
The meta-learner f(·; θ) takes support set images {xi}C
i=1
and predicts prototypes {pi}C
i=1 that represent each category
as a vector to remodel the R-CNN predictor heads, where
θ and C denote the parameters of meta-learner and the
number of categories, i.e., Cbase for base a training phase
and Cbase ∪Cnovel for a ﬁne-tuning phase. To facilitate re-
modeling R-CNN predictor heads, we introduce a prototypical
knowledge transfer module that aims to predict the prototypes
3565
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:09:31 UTC from IEEE Xplore. Restrictions apply. 

## [第 3 页]

Fig. 1. An overview of the proposed FSOD-KT. It consists of a basis object detector and a meta-learner. The basis object detector follows a structure of Faster
R-CNN to classify objects and regress the corresponding locations. The meta-learner exploits a prior knowledge of semantic correlations between categories
to predict categorical prototypes and reweights RoI features.
Fig. 2. The prototypical knowledge transfer module. Prototypical features are
aggregated with their neighborhoods through two graph convolution layers
with a meta-graph.
with considering each categorical semantic correlation using
a graph convolutional network. As shown in Fig. 2, none of
the prototypes are predicted independently in this theme. To
transfer prototypical knowledge in the graph structure, we
ﬁrst construct a meta-graph with initial node p0 and edge
A for C categories. Preliminary prototype p0 ∈RC×S is
deﬁned with global average pooled output features of the meta-
learner backbone along with each category, where each node
represents one distinct categorical prototype and S denotes
preliminary prototype features per node. A ∈RC×C represents
semantic correlations among categories in a knowledge graph.
These are encoded in the form of a symmetric adjacency
matrix. With the constructed meta-graph, we aggregate all
node features with each neighborhood node using GCN [24].
H(l+1) = σ(D−1AH(l)Θ(l))
(1)
More speciﬁcally, to predict prototypes p, we employ a simple
propagation rule to perform convolution on the meta-graph
following Eq. (1), where H(l) represents activations in the lth
layer and Θ ∈RS×F denotes a trainable weight matrix for layer
l with F corresponding to the number of learned ﬁlters. For
the ﬁrst layer, H(0) = p0. σ(·) denotes a nonlinear activation
function, in our case ReLU. D is a degree matrix D ∈RC×C
which normalizes rows in A to ensure that the scale of the
feature representations is not modiﬁed by A. This propagation
gives additional information to predict prototypes of novel
categories and generalizes each prototype. On the other hand,
there might exist noisy information to some categories to get
information propagated. To solve the problem, we exploit a
GCN with a residual connection and the ReLU activation func-
tion as shown in Fig. 2. Furthermore, to prevent independent
features diminished along the aggregation process, we use a
skip connection from p0 to a meta-classiﬁer. It makes the prior
knowledge guide visual reasoning on training data elastically.
It also can be seen as deep supervision to solve the vanishing
gradient problem.
D. Remodeling R-CNN predictor heads
With the predicted prototypes from a support set with
knowledge transfer, we introduce to remodel R-CNN predictor
heads. Speciﬁcally, our method reweights each RoI R with a
prototype pi for category i.
Ri = R ⊗pi,
i ∈{1, 2, 3, ..., C}
(2)
In this theme, it remodels R-CNN predictor heads to detect
objects that are consistent with the prototype represents. Each
Ri produces a detection result which refers to the category i.
If the highest classiﬁcation score is lower than an objectness
threshold, the RoI is regarded as a background. Note that each
prototype and RoI have a same length. Meanwhile, to avoid the
ambiguous prediction after RoI-prototype reweighting, we use
meta loss Lmeta with cross entropy as shown in Eq. (3), where
y0
i , yi and y∗
i denote predictions from p0, p and a ground truth
label, respectively. In this theme, the meta-learner predicts a
category-discriminative prototype while predicting the label yi
corresponding to the support image xi.
3566
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:09:31 UTC from IEEE Xplore. Restrictions apply. 

## [第 4 页]

TABLE I
FEW-SHOT OBJECT DETECTION PERFORMANCE (MAP) ON PASCAL VOC 2007 TEST SET IN NOVEL CATEGORIES. WE COMPARE OUR FSOD-KT WITH
EXISTING METHODS UNDER THREE DIFFERENT SPLITS OF NOVEL CATEGORIES. MAP INDICATES MEAN AVERAGE PRECISION OVER ALL NOVEL
CATEGORIES AND BOLD INDICATES STATE-OF-THE-ART (SOTA)
Novel category setup 1
Novel category setup 2
Novel category setup 3
Method/Shot
1
2
3
5
10
1
2
3
5
10
1
2
3
5
10
FRCN+joint [8]
2.7
3.1
4.3
11.8
29
1.9
2.6
8.1
9.9
12.6
5.2
7.5
6.4
6.4
6.4
FRCN+ft [8]
11.9
16.4
29
36.9
36.9
5.9
8.5
23.4
29.1
28.8
5
9.6
18.1
30.8
43.4
FRCN+ft-full [8]
13.8
19.6
32.8
41.5
45.6
7.9
15.3
26.2
31.6
39.1
9.8
11.3
19.1
35
45.1
FSRW [7]
14.8
15.5
26.7
33.9
47.2
15.7
15.3
22.7
30.1
39.2
19.2
21.7
25.7
40.6
41.3
Meta R-CNN [8]
19.9
25.5
35
45.7
51.5
10.4
19.4
29.6
34.8
45.4
14.3
18.2
27.5
41.2
48.1
FSOD-KT (ours)
27.8
41.4
46.2
55.2
56.8
19.8
27.9
38.7
38.9
41.5
29.5
30.6
38.6
43.8
45.7
TABLE II
AP AND MAP ON PASCAL VOC 2007 TEST SET FOR NOVEL CATEGORIES AND BASE CATEGORIES OF THE FIRST BASE/NOVEL SPLIT. WE EVALUATE THE
PERFORMANCE FOR 3/10-SHOT NOVEL-CATEGORY EXAMPLES WITH FRCN UNDER RESNET-101. MAP INDICATES MEAN AVERAGE PRECISION OVER
ALL NOVEL AND BASE CATEGORIES AND BOLD INDICATES THE SOTA
Novel categories
Base categories
mAP
Shot
Method
bird bus cow mbike sofa mean aero bike boat bottle car
cat chair table dog horse person plant sheep train
tv
mean
3
FRCN+joint [8]
13.7 0.4
6.4
0.8
0.2
4.3
75.9 80.0 65.9 61.3 85.5 86.1 54.1 68.4 83.3 79.1
78.8
43.7
72.8
80.8 74.7 72.7
55.6
FRCN+ft [8]
31.1 24.9 51.7
23.5
13.6 29.0 65.4 56.4 46.5 41.5 73.3 84.0 40.2 55.9 72.1 75.6
74.8
32.7
60.4
71.2 71.2 61.4
53.3
FRCN+ft-full [8] 29.1 34.1 55.9
28.6
16.1 32.8 67.4 62.0 54.3 48.5 74.0 85.8 42.2 58.1 72.0 77.8
75.8
32.3
61.0
73.7 68.6 63.6
55.9
FSRW [7]
26.1 19.1 40.7
20.4
27.1 26.7 73.6 73.1 56.7 41.6 76.1 78.7 42.6 66.8 72.0 77.7
68.5
42.0
57.1
74.7 70.7 64.8
55.2
Meta R-CNN [8] 30.1 44.6 50.8
38.8
10.7 35.0 67.6 70.5 59.8 50.0 75.7 81.4 44.9 57.7 76.3 74.9
76.9
34.7
58.7
74.7 67.8 64.8
57.3
FSOD-KT (ours) 40.5 50.8 59.1
45.5
34.9 46.2 75.3 75.3 62.2 58.9 82.7 83.1 49.5 64.4 83.7 78.2
77.8
42.1
64.8
75.0 71.8 69.6
63.7
10
FRCN+joint [8]
14.6 20.3 19.2
24.3
2.2
16.1 78.1 80.0 65.9 64.1 86.0 87.1 56.9 69.7 84.1 80.0
78.4
44.8
74.6
82.7 74.1 73.8
63.6
FRCN+ft [8]
31.3 36.5 54.1
26.5
36.2 36.9 68.4 75.2 59.2 54.8 74.1 80.8 42.8 56.0 68.9 77.8
75.5
34.7
66.1
71.2 66.2 64.8
57.8
FRCN+ft-full [8] 40.1 47.8 45.5
47.5
47.0 45.6 65.7 69.2 52.6 46.5 74.6 73.6 40.7 55.0 69.3 73.5
73.2
33.8
56.5
69.8 65.1 61.3
57.4
FSRW [7]
30.0 62.7 43.2
60.6
39.6 47.2 65.3 73.5 54.7 39.5 75.7 81.1 35.3 62.5 72.8 78.8
68.6
41.5
59.2
76.2 69.2 63.6
59.5
Meta R-CNN [8] 52.5 55.9 52.7
54.6
41.6 51.5 68.1 73.9 59.8 54.2 80.1 82.9 48.8 62.8 80.1 81.4
77.2
37.2
65.7
75.8 70.6 67.9
63.8
FSOD-KT (ours) 50.2 66.3 60.0
58.8
48.4 56.8 71.9 77.8 58.2 58.1 81.3 81.7 45.2 54.0 81.4 80.5
77.4
40.7
67.3
77.2 69.5 68.1
65.3
Lmeta = −
C
X
i=1
y∗
i
logP(yi|xi) + logP(y0
i |xi)
2
(3)
It encourages each prototype to fall in the category each object
belongs to. Finally, we deﬁne a loss on each sampled RoI as
Eq. (4),
L = Lcls(θ, φ) + Lbox(θ, φ) + Lmeta(θ)
(4)
where φ denotes the parameters of Faster R-CNN. The clas-
siﬁcation loss Lcls and bounding-box loss Lbox are identical
as those deﬁned in [3].
IV. IMPLEMENTATION DETAILS
A. Mini batch construction
We follow [7] to construct a mini-batch. In a base training
phase, there exist a large scale training images for base cate-
gories. If a training image contains novel categories, we regard
the region as background. In a ﬁne-tuning phase, to train with
K-shot samples along N novel categories, we randomly select
instance-wise K-shot samples along with N novel categories.
Note that more than one instance can exist in a single image.
Therefore, less than K images can be selected per category. We
construct a mini-batch with images that contain K instances for
both base and novel categories. The samples are shared along a
query image and a support set, and binary masks representing
a location of the objects in an image are attached to the support
set to exploit spatial information in an image.
B. Knowledge graph construction
To construct a knowledge graph that represents semantic
correlations between each category, we calculate a cosine sim-
ilarity between each word vector of category names from the
pretrained GloVe [32] text model. In this way, two categories
show high cosine similarity if their word vectors are embedded
with close. More speciﬁcally, if the categories i and j represent
word embedding wi and wj, we calculate a cosine similarity
between them to deﬁne the knowledge graph.
cos(wi, wj) =
wi · wjT
∥wi∥2 · ∥wj∥2
(5)
C. Training details
We use ResNet-101 as a backbone feature extractor. All
models are trained using the SGD optimizer with the batch
size of 8, the momentum of 0.9 and the weight decay of 0.001.
The learning rate of 0.01 is used during the base training phase
and 0.001 during the few-shot ﬁne-tuning phase.
V. EXPERIMENTAL RESULTS
A. Benchmarks and baselines
1) Benchmark dataset: Following the previous works [7],
[8], we evaluate on PASCAL VOC covering 20 object cate-
gories with three kinds of novel set split settings. The novel
categories are instance-wise sampled K = 1, 2, 3, 5, 10
times from trainval of PASCAL VOC 2007+2012 for training.
PASCAL VOC 2007 test set is used to evaluate mAP (mean
3567
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:09:31 UTC from IEEE Xplore. Restrictions apply. 

## [第 5 页]

Fig. 3. Examples of novel category objects (bird, bus, cow, sofa) detected by Meta R-CNN and our FSOD-KT. RED and GREEN indicate failure and success
cases, respectively. Our method is more accurate than the existing method due to the help of the prototypical knowledge transfer.
TABLE III
ABLATION STUDY BASED ON SKIP CONNECTION BETWEEN PRELIMINARY
PROTOTYPES AND A META CLASSIFICATION LAYER
Shot
Method
Base AP
Novel AP
3
skip connection (w/o)
68.3
44.3
skip connection (w)
69.6
46.2
10
skip connection (w/o)
67.7
52.1
skip connection (w)
68.1
56.8
TABLE IV
EXPERIMENTAL COMPARISON WITH RANDOMLY GENERATED PRIOR
KNOWLEDGE
Shot
Method
Base AP
Novel AP
3
Uniform random
62.3
42.6
Correlation value (ours)
69.6
46.2
10
Uniform random
52.2
54.8
Correlation value (ours)
68.1
56.8
Average Precision) score and we adopt the PASCAL Challenge
protocol that a correct prediction should have more than 0.5
IoU (Intersection over Union) with a ground truth. We evaluate
on three different novel/base category split settings: Novel-
category split 1 (bird, bus, cow, mbike, sofa/ rest); Novel-
category split 2 (aero, bottle,cow,horse,sofa / rest) and Novel-
category split 3 (boat, cat, mbike,sheep, sofa/ rest).
2) Existing baselines: The proposed method is compared
with FRCN+joint, FRCN+ft, FRCN+ft-full, FSRW [7] and
Meta R-CNN [8]. FRCN+joint is to jointly train original
Faster R-CNN with abundant base category data and a few
novel category data. FRCN+ft is to train the model with two-
stage phases but without meta-learner. FRCN+ft-full follows
a same strategy with FRCN+ft but fully converged in a ﬁne-
tuning phase. We also compare our proposed method with the
few-shot object detectors [7], [8], and follow the evaluation
results of existing methods reported in those methods.
B. Results on PASCAL VOC
The experimental results are shown in Table I. The K-shot
object detection is performed in three different novel/base cate-
gory splits. It shows a generic object detector with joint train-
ing or simply ﬁne-tuning is poor to detect novel categories.
The proposed method outperforms the existing methods.
For more detailed comparison, Table II shows AP and mAP
comparison across the categories based on the ﬁrst novel/base
split with K = 3, 10. FRCN+joint outperforms other methods
on base category performance. But at the same time, it shows
extremely poor performance on the novel category that means
it is not plausible to use a conventional object detector to learn
the novel category with few training examples. For the novel
categories, even though there are some cases that existing
methods show higher AP on certain categories, FSOD-KT
shows higher mAP across all novel categories than existing
methods. For base categories, we ﬁnd that base category
performance drop is so marginal that the proposed method
outperforms FSRW and Meta R-CNN on the base category
as well. Particularly in 3-shot setting, the margin for the
novel category and the base category is 19.5%, 4.8% and
11.2%, 4.8% with FSRW and Meta R-CNN, respectively. As a
result, our FSOD-KT shows higher mAP across all categories
than existing methods. In Fig. 3, we also visualize qualitative
comparisons with Meta R-CNN and our FSOD-KT.
C. Ablation studies
We conduct ablation studies to clarify how components in
our method affect the ﬁnal performance. The experiments are
on PASCAL VOC base/novel split 1 with K = 3, 10.
1) Skip connection in prototypical knowledge transfer: The
proposed method applies skip connection between preliminary
prototypes and meta classiﬁer to make prior knowledge guide
visual reasoning elastically. To ﬁgure out the effect of skip
connection, we evaluate our method without skip connection
and compare it with the proposed model. As Table III shows,
we observe that when the prototypical knowledge is transferred
without skip connection, Novel AP degrade about 1.9% and
4.7% on 3-shot and 10-shot setting, respectively.
2) Knowledge graph as a prior: To guide informative
components to be propagated between categories, we exploit
prior knowledge from a cosine similarity among word vectors
of category names. To ﬁgure out the effect of prior knowledge
to guide prototypical knowledge transfer, we replace the prior
knowledge with randomly generated values from a uniform
3568
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:09:31 UTC from IEEE Xplore. Restrictions apply. 

## [第 6 页]

distribution. The comparison results are presented in Table IV.
As we introduced, when the prior knowledge represents each
correlation between categories, the effect is more remarkable
than the case randomly generated. Meanwhile, we ﬁnd that
the AP of novel categories is degraded but still outperforms
existing methods. One possible reason is that it can still
make a chance to predict more generalized prototypes of
novel categories with additional information even though the
guidance of knowledge is noisy.
VI. CONCLUSION
In this paper, we have presented a novel few-shot object de-
tection network that incorporates prior knowledge of category
correlations to guide exploiting knowledge from base cate-
gories to help learn the prototypes of novel categories. For the
purpose, we propose a prototypical knowledge transfer module
with a meta-graph representing categorical correlations, and
prepare to use a graph convolutional network to aggregate
and reﬁne the prototypes. In this way, the predicted prototypes
facilitate modeling R-CNN predictor heads to detect objects
that are consistent with the prototype represents. We also
ﬁgure out simply exploiting prior knowledge to guide visual
reasoning is not effective as there is a discrepancy between
prior knowledge and given data. We introduce to use skip
connection in a prototypical knowledge transfer module to
solve the problem. Extensive experiments on the widely used
PASCAL VOC dataset demonstrate the effectiveness of our
FSOD-KT over existing methods.
REFERENCES
[1] M.-C. Roh, H.-K. Shin, and S.-W. Lee, “View-independent human action
recognition with volume motion template on single stereo camera,”
Pattern Recognition Letters, vol. 31, no. 7, pp. 639–647, 2010.
[2] H. Maeng, S. Liao, D. Kang, S.-W. Lee, and A. K. Jain, “Nighttime
face recognition at long distance: Cross-distance and cross-spectral
matching,” in Asian Conference on Computer Vision, 2012, pp. 708–
721.
[3] S. Ren, K. He, R. Girshick, and J. Sun, “Faster R-CNN: Towards real-
time object detection with region proposal networks,” in Advances in
Neural Information Processing Systems, 2015, pp. 91–99.
[4] K. He, G. Gkioxari, P. Doll´ar, and R. Girshick, “Mask R-CNN,” in
Proceedings of the IEEE International Conference on Computer Vision,
2017, pp. 2961–2969.
[5] J. Redmon, S. Divvala, R. Girshick, and A. Farhadi, “You only look
once: Uniﬁed, real-time object detection,” in Proceedings of the IEEE
Conference on Computer Vision and Pattern Recognition, 2016, pp. 779–
788.
[6] W. Liu, D. Anguelov, D. Erhan, C. Szegedy, S. Reed, C.-Y. Fu, and A. C.
Berg, “SSD: Single shot multibox detector,” in European Conference on
Computer Vision.
Springer, 2016, pp. 21–37.
[7] B. Kang, Z. Liu, X. Wang, F. Yu, J. Feng, and T. Darrell, “Few-shot
object detection via feature reweighting,” in Proceedings of the IEEE
International Conference on Computer Vision, 2019, pp. 8420–8429.
[8] X. Yan, Z. Chen, A. Xu, X. Wang, X. Liang, and L. Lin, “Meta r-
cnn: Towards general solver for instance-level low-shot learning,” in
Proceedings of the IEEE International Conference on Computer Vision,
2019, pp. 9577–9586.
[9] H. H. Bulthoff, S.-W. Lee, T. Poggio, and C. Wallraven, Biologically
motivated computer vision.
Springer-Verlag, 2003.
[10] Y. Peng and J. Qi, “CM-GANs: Cross-modal generative adversarial
networks for common representation learning,” ACM Transactions on
Multimedia Computing, Communications, and Applications. Vol. 15, No.
1, pp. 1–24, 2019.
[11] M.-C. Roh, T.-Y. Kim, J. Park, and S.-W. Lee, “Accurate object con-
tour tracking based on boundary edge selection,” Pattern Recognition,
vol. 40, no. 3, pp. 931–943, 2007.
[12] U. Park, H.-C. Choi, A. K. Jain, and S.-W. Lee, “Face tracking and
recognition at a distance: A coaxial and concentric ptz camera system,”
IEEE Transactions on Information Forensics and Security, vol. 8, no. 10,
pp. 1665–1677, 2013.
[13] H.-D. Yang and S.-W. Lee, “Reconstruction of 3d human body pose
from stereo image sequences based on top-down learning,” Pattern
Recognition, vol. 40, no. 11, pp. 3120–3131, 2007.
[14] D. Xi, I. T. Podolak, and S.-W. Lee, “Facial component extraction and
face recognition with support vector machines,” in Proceedings of Fifth
IEEE International Conference on Automatic Face Gesture Recognition.
IEEE, 2002, pp. 83–88.
[15] G. Koch, R. Zemel, and R. Salakhutdinov, “Siamese neural networks for
one-shot image recognition,” in ICML deep learning workshop, vol. 2,
2015.
[16] F. Sung, Y. Yang, L. Zhang, T. Xiang, P. H. Torr, and T. M. Hospedales,
“Learning to compare: Relation network for few-shot learning,” in
Proceedings of the IEEE Conference on Computer Vision and Pattern
Recognition, 2018, pp. 1199–1208.
[17] O. Vinyals, C. Blundell, T. Lillicrap, and D. Wierstra, “Matching
networks for one shot learning,” in Advances in Neural Information
Processing Systems, 2016, pp. 3630–3638.
[18] J. Snell, K. Swersky, and R. Zemel, “Prototypical networks for few-shot
learning,” in Advances in Neural Information Processing Systems, 2017,
pp. 4077–4087.
[19] S. Gidaris and N. Komodakis, “Dynamic few-shot visual learning
without forgetting,” in Proceedings of the IEEE Conference on Computer
Vision and Pattern Recognition, 2018, pp. 4367–4375.
[20] C. Finn, P. Abbeel, and S. Levine, “Model-agnostic meta-learning for
fast adaptation of deep networks,” in Proceedings of the International
Conference on Machine Learning, 2017, pp. 1126–1135.
[21] J. Redmon and A. Farhadi, “YOLO9000: better, faster, stronger,” in
Proceedings of the IEEE Conference on Computer Vision and Pattern
Recognition, 2017, pp. 7263–7271.
[22] K. Marino, R. Salakhutdinov, and A. Gupta, “The more you know:
Using knowledge graphs for image classiﬁcation,” arXiv preprint
arXiv:1612.04844, 2016.
[23] X. Wang, Y. Ye, and A. Gupta, “Zero-shot recognition via semantic
embeddings and knowledge graphs,” in Proceedings of the IEEE Con-
ference on Computer Vision and Pattern Recognition, 2018, pp. 6857–
6866.
[24] T. N. Kipf and M. Welling, “Semi-supervised classiﬁcation with graph
convolutional networks,” arXiv preprint arXiv:1609.02907, 2016.
[25] T. Chen, W. Yu, R. Chen, and L. Lin, “Knowledge-embedded routing
network for scene graph generation,” in Proceedings of the IEEE
Conference on Computer Vision and Pattern Recognition, 2019, pp.
6163–6171.
[26] D. Kang, H. Han, A. K. Jain, and S.-W. Lee, “Nighttime face recognition
at large standoff: Cross-distance and cross-spectral matching,” Pattern
Recognition, vol. 47, no. 12, pp. 3750–3766, 2014.
[27] A. Li, T. Luo, Z. Lu, T. Xiang, and L. Wang, “Large-scale few-shot
learning: Knowledge transfer with class hierarchy,” in Proceedings of the
IEEE Conference on Computer Vision and Pattern Recognition, 2019,
pp. 7212–7220.
[28] S. Changpinyo, W.-L. Chao, B. Gong, and F. Sha, “Synthesized classi-
ﬁers for zero-shot learning,” in Proceedings of the IEEE Conference on
Computer Vision and Pattern Recognition, 2016, pp. 5327–5336.
[29] S. Changpinyo, W.-L. Chao, B. Gong, and F. Sha., “Classiﬁer and
exemplar synthesis for zero-shot learning,” International Journal of
Computer Vision, vol. 128, no. 1, 2020, pp. 166–201.
[30] A. Frome, G. S. Corrado, J. Shlens, S. Bengio, J. Dean, M. Ranzato,
and T. Mikolov, “Devise: A deep visual-semantic embedding model,” in
Advances in Neural Information Processing Systems, 2013, pp. 2121–
2129.
[31] Y. Xian, C. H. Lampert, B. Schiele, and Z. Akata, “Zero-shot learninga
comprehensive evaluation of the good, the bad and the ugly,” IEEE
Transactions on Pattern Analysis and Machine Intelligence, vol. 41,
no. 9, pp. 2251–2265, 2018.
[32] J. Pennington, R. Socher, and C. D. Manning, “Glove: Global vectors
for word representation,” in Proceedings of the Conference on Empirical
Methods in Natural Language Processing, 2014, pp. 1532–1543.
3569
Authorized licensed use limited to: Yanshan University. Downloaded on September 09,2026 at 01:09:31 UTC from IEEE Xplore. Restrictions apply.