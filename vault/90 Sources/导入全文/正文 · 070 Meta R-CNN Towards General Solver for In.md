---
type: source
title: "全文：Meta R-CNN : Towards General Solver for Instance-level Few-shot Learning"
paper: "[[070 Meta R-CNN Towards General Solver for In]]"
source_file: "科研/第七周/Meta R-CNN   Towards General Solver for Instance-levelLow-shot Learning [arXiv].pdf"
chars: 60482
created: 2026-11-29
---

# 全文：Meta R-CNN : Towards General Solver for Instance-level Few-shot Learning

> [!warning] 自动抽取
> 由 `tools/ingest_batch.py` 从原件抽取，未校对；公式、表格、图注可能丢失或错位。原件：`科研/第七周/Meta R-CNN   Towards General Solver for Instance-levelLow-shot Learning [arXiv].pdf`

## [第 1 页]

Meta R-CNN : Towards General Solver for Instance-level Few-shot Learning
Xiaopeng Yan1∗, Ziliang Chen1∗, Anni Xu1, Xiaoxi Wang1, Xiaodan Liang1,2, Liang Lin1,2,†
1 Sun Yat-sen University
2DarkMatter AI Research
{yanxp3,wangxx35}@mail2.sysu.edu.cn, c.ziliang@yahoo.com, 466783266@qq.com, xdliang328@gmail.com, linliang@ieee.org
Abstract
Resembling the rapid learningcapability of human, few-
shot learning empowers vision systems to understand new
concepts by trainingwith few samples. Leading approaches
derived from meta-learning on images with a single visual
object. Obfuscated by a complex background and multiple
objects in one image, they are hard to promote the research
of few-shot object detection/segmentation. In this work, we
present a ﬂexible and general methodology to achieve these
tasks. Our work extends Faster /Mask R-CNN by propos-
ing meta-learning over RoI (Region-of-Interest) features in-
stead of a full image feature. This simple spirit disentan-
gles multi-object information merged with the background,
without bells and whistles, enabling Faster /Mask R-CNN
turn into a meta-learner to achieve the tasks. Speciﬁcally,
we introduce a Predictor-head Remodeling Network (PRN)
that shares its main backbone with Faster /Mask R-CNN.
PRN receives images containing few-shot objects with their
bounding boxes or masks to infer their class attentive vec-
tors. The vectors take channel-wise soft-attention on RoI
features, remodeling those R-CNN predictor heads to detect
or segment the objects that are consistent with the classes
these vectors represent. In our experiments, Meta R-CNN
yields the stateof theart infew-shot object detection and im-
proves few-shot object segmentation by Mask R-CNN.Code:
https://yanxp.github.io/metarcnn.html.
1. Introduction
Deep learning frameworks dominate the vision commu-
nity to date, due to their human-level achievements in su-
pervised training regimes with a large amount of data. But
distinguished with human that excel in rapidly understand-
ing visual characteristics with few demonstrations, deep
neural networks signiﬁcantlysufferperformance drop when
training data are scarce in a class. The exposed bottleneck
triggers many researches that rethink the generalization of
deep learning [47, 11], among which few(low)-shot learn-
∗indicate equal contribution (Xiaopeng Yan and Ziliang Chen). † indi-
cates corresponding author: Liang Lin.
Figure 1. The illustration of labeled training images in few-shot se-
tups for visual object recognition and class-aware object structure
(bounding-boxs or masks) prediction. Compared with recognition,
novel-class few objects in few-shot object detection/ segmentation
blend with other objects in diverse backgrounds, yet requiring a
few-shot learner to predict their classes and structure labels.
ing [26] is a popular and very promising direction. Provided
with very few labeled data (1∼10 shots) in novel classes,
few-shot learners are trained to recognize the data-starve-
class objects by the aid of base classes with sufﬁcient la-
beled data (See Fig 1.a). Its industrial potential increas-
ingly drives the emergence of solution, falling under the
umbrellas of Bayesian approaches [10, 26], similarity learn-
ing [25, 37] and meta-learning [41, 43, 42, 38].
However,recognizinga single objectinanimage is solely
a tip of the iceberg in real-world visual understanding. In
terms of instance-level learning tasks, e.g., object detection
[36, 34]/ segmentation [2], prior works in few-shot learning
contexts remain rarely explored (See Fig 1.b). Since learn-
ing the instance-level tasks requires bounding-box or masks
(structure labels) consuming more labors than image-level
annotations, it would be practically impactful if the novel
classes, object bounding boxes and segmentation masks can
be synchronously predicted by a few-shot learner. Unfortu-
nately, these tasks in object-starve conditions become much
tougher, as a learner needs to locate or segment the novel-
class number-rare objects beside of classifying them. More-
over, due to multiple objects in one image, novel-class ob-
1
arXiv:1909.13032v2 [cs.CV] 14 Mar 2020

## [第 2 页]

jects might blend with the objects in other classes, further
obfuscating the information to predict their structure labels.
Given this, researchers might expect a complicated solution,
as what were done to solve few-shot recognition [10, 26].
Beyond their expectation, we present a intuitive and gen-
eral methodology to achieve few-shot object detection and
segmentation : we propose a novel meta-learning paradigm
based on the RoI (Region-of-Interest) features produced by
Faster/Mask R-CNN [36, 17]. Faster /Mask R-CNN should
be trained with considerable labeled objects and unsuited
in few-shot object detection. Existing meta-learning tech-
niques are powerful in few-shot recognition, whereas their
successes are mostly based on recognizing a single object.
Given an image with multi-object information merged in
background, they almost fail as the meta-optimization could
not disentangle this complex information. But interestingly,
we found that the blended undiscovered objects could be
“pre-processed” via the RoI features produced by the ﬁrst-
stage inference in Faster /Mask R-CNNs. Each RoI feature
refers to a single object or background, so Faster /Mask R-
CNN may disentangle the complex information that most
meta-learners suffer from.
Our observation motivates the marriage between Faster
/Mask R-CNN and meta-learning. Concretely, we extend
Faster /Mask R-CNN by introducing a Predictor-head Re-
modeling Network (PRN). PRN is fully-convoluted and
shares the main backbone’s parameters with Faster /Mask
R-CNN. Distinct from the R-CNN counterpart, PRN re-
ceives few-shot objects drawn from base and novel classes
with their bboxes or masks, inferring class-attentive vectors,
corresponding to the classes that few-shot input objects be-
long to. Each vector takes channel-wise attention to all RoI
features, inducing the detection or segmentation prediction
for the classes. To this end, a Faster /Mask R-CNN predictor
head has been remodeled to detect or segment the objects
that refer to the PRN’s inputs, including the category, po-
sition, and structure information of few-shot objects. Our
framework exactly boils down to a typical meta-learning
paradigm, encouraging the name Meta R-CNN.
Meta R-CNN is general (available in diverse backbones
in Faster/Mask R-CNN), simple (a lightweight PRN) yet
effective (a huge performance gain in few-shot object de-
tection/ segmentation) and remains fast inference (class-
attentive vectors could be pre-processed before testing). We
conduct the experiments across 3 benchmarks, 3 backbones
for few-shot object detection/ segmentation. Meta R-CNN
has achieved the new state of the art in few-shot novel-class
object detection/ segmentation, and more importantly, kept
competitive performance to detect base-class objects. It ver-
iﬁes Meta R-CNN signiﬁcantly improve the generalization
capability of Faster/ Mask R-CNN.
2. Related Work
Few-shot object recognition aims to recognize novel
visual objects given very few corresponding labeled train-
ing examples. Recent studies in vision are mainly classed
into three streams based on Bayesian approaches, met-
ric learning and meta-learning, respectively. Bayesian ap-
proaches [10, 26] presume a mutual organization rule be-
hind the objects, and design probabilistic model to discover
the information among latent variables. Similarity learn-
ing [25, 37, 39] tend to consider the same-category exam-
ples’s features should be more similar than those between
different classes. Distinct from them, meta-learning [41,
38, 12, 33, 3, 16, 44, 11] designs to learn a meta-learner
to parametrize the optimization algorithm or predict the pa-
rameters of a classiﬁer, so-called “learning-to-learn”. Re-
cent theories [1, 23] show that meta-learner achieves a gen-
eralization guarantee, attracting tremendous studies to solve
few-shot problems by meta-learning techniques. However,
most existing methods focus on single-object recognition.
Object detection based on neural network is mainly re-
solved by two solver branches: one-stage / two-stage detec-
tors. One-stage detectors attempt to predict bounding boxes
and detection conﬁdences of object categories directly, in-
cluding YOLO [34], SSD [28] and the variants. R-CNN
[14] series [18, 13, 36, 8] fall into the second stream. The
methods apply covnets to classify and regress the location
by the region proposals generated by different algorithms
[40, 36]. More recently, few-shot object detection has been
extended from recognition [4, 22, 21].
[21] follows full-
image meta-learning principle to address this problem. In-
stead, we discuss the similarity and difference between few-
shot object recognition and detection in Sec 3, to reasonably
motivate our RoI meta-learning approach.
Object segmentation is expected to pixel-wise segment
the objects of interest in an image. Leading methods are cat-
egorized into image-based and proposal-based. Proposal-
based methods [31, 32, 7, 6] predict object masks based
on the generated region proposals while image-based meth-
ods [48, 49, 45, 2] produce a pixel-level segmentation map
over the image to identify object instance. The relevant re-
searches in few-shot setup remain absent.
3. Tasks and Motivation
Before introducing Meta R-CNN, we consider few-shot
object detection /segmentation tasks it aims to achieve. The
tasks could be derived from few-shot object recognition in
terms of meta-learning methods that motivate our method.
3.1. Preliminary: few-shot visual object recognition
by meta-learning
In few-shot object recognition, a learner h(; θ) receives
training data from base classes Cbase and novel classes
Cnovel. So the data can be divided into two groups: Dbase =
2

## [第 3 页]

Figure 2. Our Meta R-CNN consists of 1)
Faster/ Mask R-CNN; 2) Predictor-head Re-
modeling Network (PRN). Faster/ Mask R-
CNN (module) receives an image to produce
RoI features, by taking RoIAlign on the im-
age region proposals extracted by RPN. In
parallel, our PRN receives K-shot-m-class
resized images with their structure labels
(bounding boxes/segmentaion masks) to infer
m class-attentive vectors. Given a class at-
tentive vector representing class c, it takes a
channel-wise soft-attention on each RoI fea-
ture, encouraging the Faster/ Mask R-CNN
predictor heads to detect or segment class-c
objects based on the RoI features in the im-
age. As the class c is dynamically determined
by the inputs of PRN, Meta R-CNN is a meta-
learner.
{(xbase
i
, ybase
i
)}n1
i=1 ∼Pbase contains sufﬁcient samples in
each base class; Dnovel = {(xnovel
i
, ynovel
i
)}n2
i=1 ∼Pnovel
contains very few samples in each novel class. h(; θ) aims
to classify test samples drawn from Pnovel. Notably, train-
ing h(; θ) with small dataset Dnovel to identify Cnovel suf-
fers model overﬁtting, whereas training h(; θ) with Dbase ∪
Dnovel still fails, due to the extreme data quantity imbalance
between Dbase and Dnovel (n2 << n1).
Recent wisdoms tend to address this problem by recast-
ing it into a meta-learning paradigm [41, 42], thus, encour-
aging a fast model adaptation to novel tasks (task general-
ization), e.g., classifying objects in Cnovel. In each iter, the
meta-learning paradigm draws a subset of classes Cmeta ∼
Cbase ∪Cnovel and thus, use the images belonging to Cmeta
to construct two batches: a training mini-batch Dtrain and a
small-size meta(reference)-set Dmeta (few-shot samples in
each class). Given this, a meta-learner h(xi, Dmeta; θ) si-
multaneously receives an image xi ∼Dtrain and the entire
Dmeta and then, is trained to classify Dtrain into Cmeta1.
By replacing Dmeta with Dnovel, recent theories [1, 23]
present generalization bounds to the meta-learner, enabling
h(, Dnovel; θ) to correctly recognize the objects ∼Pnovel.
3.2. Few-shot object detection / segmentation
From visual recognition to detection /segmentation, few-
shot learning on objects becomes more complex: An image
xi might contain ni objects {zi,j}ni
j=1 in diverse classes, po-
sitions and shapes. Therefore the few-shot learners need to
identify novel-class objects znovel
i,j
from other objects and
background, and then, predict their classes ynovel
i,j
and struc-
ture labels snovel
i,j
(bounding-boxes or masks). Most exist-
ing detection/ segmentation baselines address the problems
by modeling h(xi; θ), performing poorly in a few-shot sce-
1In a normal setup, meta-learning includes two phases, meta-train and
meta-test. The ﬁrst phase only use a subset of Cbase to train a meta-learner.
nario. However, meta-predictor h(xi, Dmeta; θ) is also un-
suitable, since xi contains multi-object complex informa-
tion merged in diverse backgrounds.
Motivation. The real goal of meta-learning for few-shot
object detection/ segmentation is to model h(zi,j, Dmeta; θ)
rather than h(xi, Dmeta; θ). Since visual objects {zi,j}ni
j=1
are blended with each other and merge with the background
in xi, meta-learning with {zi,j}ni
j=1 is intractable. Howbeit
in two-stage detection models, e.g., Faster/ Mask R-CNNs,
multi-object and their background information can be dis-
entangled into RoI (Region-of-Interest) features {ˆzi,j}ˆni
j=1,
which are produced by taking RoIAlign on the image region
proposals extracted by the region proposal network (RPN).
These RoI features are fed into the second-stage predic-
tor head to achieve RoI-based object classiﬁcation, position
location and silhouette segmentation for {zi,j}ni
j=1. Given
this, it is preferable to remodel the R-CNN predictor head
into h(ˆzi,j, Dmeta; θ) to classify, locate and segment the ob-
ject zi,j behind each region of interest (RoI) feature ˆzi,j.
4. Meta R-CNN
Aiming at meta-learning over regions of interest (RoIs),
Meta R-CNN is conceptually simple: its pipeline consists of
1). Faster/ Mask R-CNN; 2). Predictor-head Remodeling
Network (PRN). Faster/ Mask R-CNN produces object pro-
posals {ˆzi,j}ni
j=1 by their region proposal networks (RPN).
Then each ˆzi,j combines with class-attentive vectors in-
ferred by our PRN, which plays the role of h(, Dmeta; θ)
to detect or segment the novel-class objects. The Meta R-
CNN framework is illustrated in Fig 2 and we elaborate it
by starting from Faster/ Mask R-CNN.
4.1. Review the R-CNN family
Faster R-CNN system is known as a two-stage pipeline.
The ﬁrst stage is a region proposal network (RPN), receiv-
ing an image xi to produce the candidate object bounding-
3

## [第 4 页]

boxes (so-called object region proposals) in this image. The
second stage, i.e., Fast R-CNN [13], shares the RPN back-
bone to extract RoI (Region-of-Interest) features {ˆzi,j}ˆni
j=1
from ˆni object region proposals after RoIAlign 2 , enabling
its predictor head h(ˆzi,j, θ) to classify and locate the object
zi,j behind the RoI feature ˆzi,j of xi. Mask R-CNN acti-
vates the segmentation ability in Faster R-CNN by adding
a parallel mask branch in the predictor head h(·, θ). Due to
our identical technique applied in Faster/ Mask R-CNN, we
unify their predictor heads by h(·, θ).
As previously discussed, predictor head h(·, θ) in Faster/
Mask R-CNN is inappropriate to make few-shot object de-
tection/ segmentation. To this we propose PRN that remod-
els h(·, θ) into a meta-predictor head h(·, Dmeta; θ).
4.2. Predictor-head Remodeling Network (PRN)
A straightforward approach to design h(·, Dmeta; θ) is
to learn θ to predict the optimal parameter w.r.t. an arbi-
trary meta-set Dmeta like [43]. Such explicit “learning-to-
learn” manner is sensitive to the architectures and h(·, θ) in
Faster/ Mask R-CNN is abandoned. Instead, our work is in-
spired by the concise spirit of SNAIL [30], thus, incorporat-
ing class-speciﬁc soft-attention vectors to achieve channel-
wise feature selection on each RoI feature in {zi,j}ˆni
j=1 [5].
This soft-attention mechanism is implemented by the class-
attentive vectors vmeta inferred from the objects in a meta-
set Dmeta via PRN. In particular, suppose that PRN denotes
as vmeta = f(Dmeta; φ), given each RoI feature ˆzi,j that
belongs to image xi, it holds
h(ˆzi,j, Dmeta; θ′) = h(ˆzi,j ⊗vmeta, θ)
= h(ˆzi,j ⊗f(Dmeta; φ), θ)
(1)
where θ, φ denote the parameters of Faster/Mask R-CNN
and our PRN (most of them are shared, θ′ = {θ, φ}); ⊗in-
dicates the channel-wise multiplication operator. Eq 1 im-
plies that PRN remodels h(·, θ) into h(·, Dmeta; θ) in prin-
ciples. It is intuitive, ﬂexibly-applied and allows end-to-end
joint training with its Faster/ Mask R-CNN counterpart.
Suppose xi as the image Meta R-CNN aiming to detect.
After RoIAlign in its R-CNN module, it turns to a set of RoI
features {ˆz}ˆni
i,j. Here we explain how PRN acts on them.
Infer class-attentive vectors. As can be observed, PRN
f(Dmeta; φ) receives all objects in meta-set Dmeta as input.
In the context of object detection/ segmentation, Dmeta de-
notes a series of objects distributed across images, whose
classes belong to Cmeta and there exist K objects per class
(K-shot setup). Each object in Dmeta presents a 4-channel
input, i.e., an RGB image x with the same-spatial-size fore-
ground structure label s that are combined to represent this
object (s is a binary mask derived from the object bounding-
box or segmentation mask). Hence given m as the size of
2RoIAlign operation is ﬁrst introduced by Mask R-CNN yet can be
used by Faster R-CNN. Faster R-CNNs in our work are based on RoIAlign.
Cmeta, PRN receives mK 4-channel object inputs in each
inference process. To ease the computation burden, we stan-
dardize the spatial size of object inputs into 224×224. Dur-
ing inference, after passing the ﬁrst convolution layer of our
PRN, each object feature would be fed into the second layer
of its R-CNN counterpart, undergoing the shared backbone
before RoIAlign. Instead of accepting RoIAlign, the fea-
ture passes a channel-wise soft-attention layer to produce
its object attentive vector v. To this end, PRN encodes mK
objects in Dmeta into mK object attentive vectors and then,
applies average pooling to obtain the class-attentive vectors
vmeta
c
, i.e., vmeta
c
=
1
K
PK
j=1 v(c)
k , (∀c ∈Cmeta, v(c)
k
rep-
resents an object attentive vector inferred from a class-c ob-
ject and there are K-shot objects per class).
Remodel R-CNN predictor heads. After obtaining the
class-attentive vectors vmeta
c
(∀c ∈Cmeta), PRN applies
them to take channel-wise soft-attention on each RoI fea-
ture zi,j. Suppose that ˆZi = [ˆzi,1; · · · ;ˆzi,128] ∈R2048×128
denotes the RoI feature matrix generated from xi (128 de-
notes the number of RoI). PRN replaces ˆZi by ˆZi⊗vmeta
c
=
[ˆzi,1 ⊗vmeta
c
; · · · ;ˆzi,128 ⊗vmeta
c
] to feed the primitive pre-
dictor heads in Faster /Mask R-CNNs. The reﬁnement leads
to detecting or segmenting all class-c objects in the image
xi. In this spirit, each RoI feature ˆzi,j produces m binary
detection outcomes that refers to the classes in Cmeta. To
this Meta R-CNN categorizes ˆzi,j into the class c∗with the
highest conﬁdence score and use the branch ˆzi,j ⊗vmeta
c∗
to
locate or segment the object. But if the highest conﬁdence
score is lower than the objectness threshold, this RoI would
be treated as background and discarded.
5. Implementation
Meta R-CNN is trained under a meta-learning paradigm.
Our implementation based on Faster/ Mask R-CNN, whose
hyper-parameters follow their original report.
Mini-batch construction. Simulating the meta-learning
paradigm we have discussed, a training mini-batch in Meta
R-CNN is comprised of m classes Cmeta ∼Cbase ∪Cnovel,
a K-shot m-class meta-set Dmeta and m-class training set
Dtrain (classes in Dmeta, Dtrain consistent with Cmeta). In
our implementation, Dtrain represent the objects in the in-
put x of Faster/ Mask R-CNNs. To keep the class consis-
tency, we choose Cmeta as the object classes image x refers
to, and only uses the attentive vectors inferred from the ob-
jects belonging to the classes in Cmeta. Therefore, if the
R-CNN module receives an image input x that contains ob-
jects in m classes, a mini-batch consists of x (Dtrain) and
mK resized images with their structure label masks.
Channel-wise soft-attention layer. This layer receives
the features induced from the main backbone of the R-CNN
counterpart. It performs a spatial pooling to align the object
features maintaining the identical size of RoI features. Then
these features undergo an element-wise sigmoid to produce
4

## [第 5 页]

attentive vectors (the size is 2048×1 in our experiment).
Meta-loss. Given an RoI feature ˆzi,j, to avoid the pre-
diction ambiguity after soft-attention, attentive vectors from
different-class objects should lead to diverse feature selec-
tion effectson ˆzi,j. To achievethis we propose a simple meta-
loss L(φ)meta to diversify the inferred object attentive vec-
tors in meta-learning. It is implemented by a cross-entropy
loss encouraging the object attentive vectors to fall in the
class each object belongs to. This auxiliary loss powerfully
boosts Meta R-CNN performance (see Table 6 Ablation 2).
RoI meta-learning. Following the typical optimization
routines in [41, 38, 42], meta-learning Meta R-CNN is di-
vided into two learning phases. In the ﬁrst phase (so-called
meta-train), we solely consider base-class objects to con-
struct Dmeta and Dtrain per iter. In the case that an image
simultaneously includes base-class and novel-class objects,
we ignore the novel-class objects in meta-train. In the sec-
ond phase (so-called meta-test), objects in base and novel
classes are both considered. The objective is formulated as
min
θ, φ L(θ, φ)cls + L(θ, φ)reg + λL(θ, φ)mask
|
{z
}
Losses derived from Faster/Mask R−CNN
+L(φ)meta
(2)
where λ = {0, 1} indicates the activator of mask branch.
The illustration of meta-learning for Meta R-CNN is below:
Figure 3. The illustrative instance of meta-optimization process in
Meta R-CNN. Suppose the image Faster/ Mask R-CNN receiving
contains objects in “person”, “horse”. Then Cmeta = ( “person”,
“horse” ) and Dmeta includes K-shot “person” and ”horse” im-
ages with their structure labels, respectively. As the training image
iteratively changes, Cmeta and Dmeta would adaptively change.
Inference. Meta R-CNN entails two inference processes
based on Faster/Mask R-CNN module and PRN. In training,
the object attentive vectors inferred from Dmeta would re-
place the class-attentive vectors to take soft-attention effects
on ˆZi and produce the object detection/ segmentation losses
in Eq 2. In testing, we choose Cmeta = Cbase ∪Cnovel. It is
because that unknown objects in a test image may cover all
possible categories. PRN receives K-shot visual objects in
all classes to produce class-attentive vectors to achieve few-
shot object detection/ segmentation. Note that, no matter of
object or class attentive vectors, they can be pre-processed
before testing, and parallelly take soft-attention on RoI fea-
ture matrices. It promises the fast inference of Faster/ Mask
R-CNN will not be decelerated: In our experiment (using a
single GTX TITAN XP), if shot is 3, the inference speed of
Faster R-CNN is 83.0 ms/im; Meta R-CNN is 84.2ms/im;
if shot is 10, the speed of Meta R-CNN is 85.4ms/im.
6. Experiments
In this section, we propose thorough experiments to eval-
uate Meta R-CNN on few-shot object detection, the related
ablation, and few-shot object segmentation.
6.1. Few-shot object detection
In few-shot object detection, we employ a Faster R-CNN
[36] with ResNet-101 [17] backbone as the R-CNN module
in our Meta R-CNN framework.
Benchmarks and setups. Our few-shot object detection
experiment follows the setup [21]. Concretely, we evaluate
all baselines on the generic object detection tracks of PAS-
CAL VOC 2007 [9], 2012 [9], and MS-COCO [27] bench-
marks. We adopt the PASCAL Challenge protocol that a
correct prediction should have more than 0.5 IoU with the
ground truth and set the evaluation metric to the mean Aver-
age Precision (mAP). Among these benchmarks, VOC 2007
and 2012 consists of images covering 20 object categories
for training, validation and testing sets. To create a few-
shot learning setup, we consider three different novel/base-
class split settings, i.e., (“bird”, “bus”, “cow”, “mbike”,
“sofa”/ rest); (“aero”, “bottle”,“cow”,“horse”,“sofa” / rest)
and (“boat”, “cat”, “mbike”,“sheep”, “sofa”/ rest). During
the ﬁrst phase of meta-learning, only base-class objects are
considered. In the second phase, there are K-shot annotated
bounding boxes for objects in each novel class and 3K an-
notated bounding boxes for objects in each base class for
training, where K is set 1, 2, 3, 5 and 10. We also evaluate
our method on COCO benchmark with 80 object categories
including the 20 categories in PASCAL VOC. In this ex-
periment, we set the 20 classes included in PASCAL VOC
as the novel classes, then the rest 60 classes in COCO as
base classes. The union of 80k train images and a 35k sub-
set of validation images (trainval35k) are used for training,
and our evaluation is based on the remaining 5k val images
(minival). Finally, we consider the cross-benchmark trans-
fer setup of few-shot object detection from COCO to PAS-
CAL [21], which leverages 60 base classes of COCO to
learn knowledge representations and the evaluation is based
on 20 novel classes of PASCAL VOC.
Baselines. In methodology, Meta R-CNN can be treated
as the meta-learning extension of Faster R-CNN (FRCN)
[36] in the background of few-shot object detection. To this
a question about detector generalization is probably raised:
Does Meta R-CNN help to improve the generalization
capability of Faster R-CNN?
To answer this question, we compare our Meta R-CNN
with its base FRCN. This detector is derived into three base-
5

## [第 6 页]

Table 1. Few-shot detection mAP on VOC2007 test set in novel classes. We evaluate the baselines
under three different splits of novel classes. RED and BLUE indicate state-of-the-art (SOTA) and
the second best. (Best viewd in color)
Novel-class Setup 1
Novel-class Setup 2
Novel-class Setup 3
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
YOLO-Few-shot [21] 14.8 15.5 26.7 33.9 47.2 15.7 15.3 22.7 30.1 39.2 19.2 21.7 25.7 40.6 41.3
FRCN+joint
2.7
3.1
4.3 11.8 29.0 1.9
2.6
8.1
9.9 12.6 5.2
7.5
6.4
6.4
6.4
FRCN+ft
11.9 16.4 29.0 36.9 36.9 5.9
8.5 23.4 29.1 28.8 5.0
9.6 18.1 30.8 43.4
FRCN+ft-full
13.8 19.6 32.8 41.5 45.6 7.9 15.3 26.2 31.6 39.1 9.8 11.3 19.1 35.0 45.1
Meta R-CNN (ours)
19.9 25.5 35.0 45.7 51.5 10.4 19.4 29.6 34.8 45.4 14.3 18.2 27.5 41.2 48.1
Table 2. The ablation study of back-
bones (mAP on VOC2007 testset in
novel classes and base classes of the
ﬁrst base/novel split based on FRCN).
Shot
Baselines
Base Novel
3
ResNet-34+ft-full
57.9
19.6
ResNet-34+Ours
57.6
25.3
ResNet-101+ft-full 63.6
32.8
ResNet-101+Ours 64.8
35.0
10
ResNet-34+ft-full
61.1
40.2
ResNet-34+Ours
61.3
44.5
ResNet-101+ft-full 61.3
45.6
ResNet-101+Ours 67.9
51.5
Table 3. AP and mAP on VOC2007 test set for novel classes and base classes of the ﬁrst base/novel split. We evaluate the performance for
3/10-shot novel-class examples with FRCN under ResNet-101. RED/BLUE indicate the SOTA/the second best. (Best viewd in color)
Novel classes
Base classes
mAP
Shot
Baselines
bird bus cow mbike sofa mean aero bike boat bottle car
cat chair table dog horse person plant sheep train
tv
mean
3
YOLO-Few-shot [21] 26.1 19.1 40.7 20.4 27.1 26.7 73.6 73.1 56.7 41.6 76.1 78.7 42.6 66.8 72.0 77.7
68.5
42.0 57.1 74.7 70.7 64.8 55.2
FRCN+joint
13.7 0.4
6.4
0.8
0.2
4.3 75.9 80.0 65.9 61.3 85.5 86.1 54.1 68.4 83.3 79.1
78.8
43.7 72.8 80.8 74.7 72.7 55.6
FRCN+ft
31.1 24.9 51.7 23.5 13.6 29.0 65.4 56.4 46.5 41.5 73.3 84.0 40.2 55.9 72.1 75.6
74.8
32.7 60.4 71.2 71.2 61.4 53.3
FRCN+ft-full
29.1 34.1 55.9 28.6 16.1 32.8 67.4 62.0 54.3 48.5 74.0 85.8 42.2 58.1 72.0 77.8
75.8
32.3 61.0 73.7 68.6 63.6 55.9
Meta R-CNN (ours) 30.1 44.6 50.8 38.8 10.7 35.0 67.6 70.5 59.8 50.0 75.7 81.4 44.9 57.7 76.3 74.9
76.9
34.7 58.7 74.7 67.8 64.8 57.3
10
YOLO-Few-shot [21] 30.0 62.7 43.2 60.6 39.6 47.2 65.3 73.5 54.7 39.5 75.7 81.1 35.3 62.5 72.8 78.8
68.6
41.5 59.2 76.2 69.2 63.6 59.5
FRCN+joint
14.6 20.3 19.2 24.3
2.2 16.1 78.1 80.0 65.9 64.1 86.0 87.1 56.9 69.7 84.1 80.0
78.4
44.8 74.6 82.7 74.1 73.8 59.4
FRCN+ft
31.3 36.5 54.1 26.5 36.2 36.9 68.4 75.2 59.2 54.8 74.1 80.8 42.8 56.0 68.9 77.8
75.5
34.7 66.1 71.2 66.2 64.8 57.8
FRCN+ft-full
40.1 47.8 45.5 47.5 47.0 45.6 65.7 69.2 52.6 46.5 74.6 73.6 40.7 55.0 69.3 73.5
73.2
33.8 56.5 69.8 65.1 61.3 57.4
Meta R-CNN (ours) 52.5 55.9 52.7 54.6 41.6 51.5 68.1 73.9 59.8 54.2 80.1 82.9 48.8 62.8 80.1 81.4
77.2
37.2 65.7 75.8 70.6 67.9 63.8
lines according to the different training strategies they use.
Speciﬁcally, FRCN+joint is to jointly train the FRCN de-
tector with base-class and novel-class objects. The iden-
tical number of iteration is used for training this baseline
and our Meta R-CNN. FRCN+ft takes a similar two-phase
training strategy in Meta R-CNN: it only uses base-class
objects (with bounding boxes) to train FRCN in the ﬁrst
phase, then use the combination of base-class and novel-
class objects to ﬁne-tune the network. For a fair compari-
son, the objects in images used to train FRCN+ft is identical
to Meta R-CNN, and FRCN+ft also takes the same number
of iteration (in both training phases) of Meta R-CNN. Fi-
nally, FRCN+ft-full employ the same training strategy of
FRCN+ft in the ﬁrst phase, yet train the detector to fully
converge in the second phase. Beyond these baselines, Meta
R-CNN is also compared with the state-of-the-art few-shot
object detector [21] modiﬁed from YOLOv2 [35] (YOLO-
Few-shot). Note that, YOLO-Few-shot also employs meta-
learning, whereas distinct from Meta R-CNN based on RoI
features, it is based on a full image. Their comparison re-
veals whether the motivation of Meta R-CNN is reasonable.
PASCAL VOC. The experimental evaluation are shown
in Table 1. The K-shot object detection is performed based
on K = (1, 2, 3, 5, 10) across three novel/base class splits.
As can be observed, Meta R-CNN consistently outperforms
the three FRCN baselines by a large margin across splits.
It uncovers the generalization weakness of FRCN: without
adequate number of bounding-box annotations, FRCN per-
forms poorly to detect novel-class objects, and this weak-
ness could not be overcome by changing the training strate-
gies. In a comparison, by simply deploying a lightweight
PRN, FRCN turns into Meta R-CNN and signiﬁcantly im-
prove the performance on novel-class object detection. It
implies that our approach endows FRCN with the general-
ization ability in few-shot learning.
Besides, Meta R-CNN outperforms YOLO-Few-shot in
the majority of the cases (except for 1/2-shot in the third
split). Since the YOLO-Few-shot results are borrowed from
their report, the 1/2-shot objects are probably different from
what we use. Extremely-few-shot setups are sensitive to
the change of the few-shot object selection and thus, hard
to reveal the superiority of few-shot learning algorithms.
In the more robust 5/10-shot setups, Meta R-CNN signif-
icantly exceeds YOLO-Few-shot (+11.8% in the 5-shot of
the ﬁrst split; +6.8 in the 10-shot of the third split.)
Let’s consider detailed evaluation in Table 3 based on the
ﬁrst base/novel-class split. Note that, FRCN+joint achieved
SOTA in base classes, however, at the price of the perfor-
mance disaster in novel classes (72.7 in base classes yet 4.3
in novel classes given K=3). This sharp contrast caused by
the extreme object quantity imbalance in the few-shot setup,
further reveal the fragility of FRCN in the generalization
problem. On the other hand, we ﬁnd that Meta R-CNN out-
performs YOLO-Few-shot both in base classes and novel
6

## [第 7 页]

Figure 4. The visualization of novel-class objects detected by FRCN+ft-full and Meta R-CNN. Compared with Meta R-CNN, FRCN+ft-full
is inferior: bboxes in the ﬁrst two columns are missed; in the middle column is duplicate and the classes are wrong in the last two columns.
Table 4. Few-shot detection performance on COCO minival set for novel classes. We evaluate the performance for different shot examples
of novel classes under FRCN pipeline with ResNet-50. RED/BLUE indicate the SOTA/the second best. (Best viewd in color)
Shot
Baselines
AP
AP50
AP75
APS
APM
APL
AR1
AR10
AR100
ARS
ARM
ARL
10
YOLO-Few-shot [21]
5.6
12.3
4.6
0.9
3.5
10.5
10.1
14.3
14.4
1.5
8.4
28.2
FRCN+ft
1.3
4.2
0.4
0.4
0.9
2.1
5.5
8.0
8.0
2.4
6.4
13.0
FRCN+ft-full
6.5
13.4
5.9
1.8
5.3
11.3
12.6
17.7
17.8
6.5
14.4
28.6
Meta R-CNN (ours)
8.7+2.2
19.1+5.7
6.6+0.7
2.3+0.5
7.7+2.4
14.0+2.7 12.6+0 17.8+0.1 17.9+0.1 7.8+1.3 15.6+1.2 27.2−1.4
30
YOLO-Few-shot [21]
9.1
19.0
7.6
0.8
4.9
16.8
13.2
17.7
17.8
1.5
10.4
33.5
FRCN+ft
1.5
4.8
0.5
0.3
1.8
2.0
7.0
10.1
10.1
5.8
8.3
13.5
FRCN+ft-full
11.1
21.6
10.3
2.9
8.8
18.9
15.0
21.1
21.3
10.1
17.9
33.2
Meta R-CNN (ours)
12.4+1.3 25.3+4.3 10.8+0.5 2.8−0.1 11.6+2.8 19.0+1.0 15.0+0 21.4+0.3 21.7+0.4 8.6−1.5 20.0+2.1 32.1−1.4
Table 5. The ablation of image-level and RoI-level meta-learning
shot
Method
Base Novel
3
full-image meta-learning 43.4
8.1
RoI meta-learning
64.8
35.0
10
full-image meta-learning 61.2
32.0
RoI meta-learning
67.9
51.5
Table 6. Ablation studies of (1) meta-learning and (2) meta-loss
(mAP on VOC2007 test set for novel classes and base classes of
the ﬁrst base/novel split under FRCN pipeline with ResNet-101) .
shot
Ablation (1)
Base Novel
Ablation (2)
Base Novel
3
meta-learning (w/o) 38.5
9.0
meta-loss (w/o) 24.2
57.7
meta-learning (w)
64.8
35.0
meta-loss (w)
35.0
64.8
10
meta-learning (w/o) 56.9
40.5
meta-loss (w/o) 46.6
64.3
meta-learning (w)
67.9
51.5
meta-loss (w)
51.5
67.9
classes, which means that Meta R-CNN is the SOTA few-
shot detector. Finally, Meta R-CNN outperforms all other
baselines in mAP. This observation is signiﬁcant: Meta
R-CNN would not sacriﬁce the overall performance to
make few-shot learning. In Fig 4, we visualize some com-
parison between FRCN+ft+full and Meta R-CNN on detect-
ing novel-class objects.
MS COCO. We evaluate 10-shot /30-shot setups on MS
COCO [27] benchmark and report the standard COCO met-
rics. The results on novel classes are presented in Table 4.
It shows that Meta R-CNN signiﬁcantly outperforms other
baselines and YOLO-Few-shot. Note that, the performance
gain is obtained by our method compared to YOLO-Few-
shot (12.4% vs. 11.1%). The improvement is lower than
those on PASCAL VOC, since MS COCO is more challeng-
ing with more complex scenarios such as occlusion, ambi-
guities and small objects.
MS COCO to PASCAL. In this cross-dataset few-shot
object detection setup, all the baselines are trained with 10-
shot objects in novel classes on MS COCO while they are
evaluated on PASCAL VOC2007 test set. Distinct from
the previous experiments that focus on evaluating cross-
category model generalization, this setup further to re-
veal the cross-domain generalization ability. FRCN+ft and
FRCN+ft-full get the detection performances of 19.2% and
31.2% respectively. The few-shot object detector YOLO-
Few-shot obtains 32.3%. Instead, Meta R-CNN achieves
37.4%, reaping a signiﬁcant performance gain (approxi-
mately 5% mAP) against the second best.
6.2. Ablation
Here we conduct comprehensive ablation studies to un-
cover Meta R-CNN. These ablations are based on 3/10-shot
object detection performances on PASCAL VOC in the ﬁrst
base/novel split setup.
Backbone. We ablate the backbone (i.e. ResNet-34 [17]
and ResNet-101 [17]) of Meta R-CNN to observe the ob-
ject detection performances in base and novel classes (Ta-
ble 2). It’s observed that our framework signiﬁcantly out-
performs the FRCN-ft-full on base and novel classes across
7

## [第 8 页]

Table 7. Few-shot detection and instance segmentation performance on COCO minival set for novel classes under Mask R-CNN with
ResNet-50. The evaluation based on 5/10/20-shot-object in novel classes (More comprehensive results see our supplementary material).
Box
Mask
shot
method
AP
AP50
AP75
APS
APM
APL
AP
AP50
AP75
APS
APM
APL
5
MRCN+ft-full
1.3
3.0
1.1
0.3
1.1
2.4
1.3
2.7
1.1
0.3
0.6
2.2
Meta R-CNN (ours) 3.5+2.2
9.9+6.9
1.2+0.1 1.2+0.9 3.9+2.8 5.8+3.4 2.8+1.5
6.9+4.2
1.7+0.6 0.3+0.0 2.3+1.7 4.7+2.5
10
MRCN+ft-full
2.5
5.7
1.9
2.0
2.7
3.9
1.9
4.7
1.3
0.2
1.4
3.2
Meta R-CNN (ours) 5.6+3.1 14.2+8.5 3.0+1.1 2.0+0.0 6.6+3.9 8.8+4.9 4.4+2.5 10.6+5.9 3.3+2.0 0.5+0.3 3.6+2.2 7.2+4.0
20
MRCN+ft-full
4.5
9.8
3.4
2.0
4.6
6.2
3.7
8.5
2.9
0.3
2.5
5.8
Meta R-CNN (ours) 6.2+1.7 16.6+6.8 2.5−0.9 1.7−0.3 6.7+2.1 9.6+3.4 6.4+2.7 14.8+6.3 4.4+1.5 0.7+0.4 4.9+2.4 9.3+3.5
different backbones (large margins of 35.0% vs. 32.8% with
ResNet-34 and 51.5% vs. 45.6% with ResNet-101 on novel
classes). These verify the potential of Meta R-CNN that can
be ﬂexibly-deployed across different backbones and consis-
tently outperforms the baseline methods.
RoI meta-learning. Since Meta R-CNN is formally de-
vised as a meta-learner, it would be important to observe
whether it is truly improved by RoI meta-learning. To ver-
ify our claim, we ablate Meta R-CNN from two aspects:
1). using meta-learning or not (Ablation 1 in Table 6); 2).
meta-learning on full-image or RoI features (Table 5). As
illustrated in Table 6 (Ablation 1), meta-learning signiﬁ-
cantly boosts Meta R-CNN performance by clear large mar-
gins both in novel classes (35.0% vs.9.0% in 3-shot; 51.5%
vs.40.5% in 10-shot) and in base classes (38.5% vs.64.8%
in 3-shot; 67.9% vs.56.9% in 10-shot). As K decreases, the
improvement will be more signiﬁcant. In Table 5, we have
observed that full-image meta-learning suffers heavy per-
formance drop compared with RoI meta-learning and more-
over, it even performs worse than the Faster R-CNN trained
without meta-strategy. It shows that RoI meta-learning in-
deed encourages the generalization of the R-CNN family.
Meta-loss Lmeta(φ). Meta R-CNN takes the control of
Faster R-CNN by way of class attentive vectors. Their rea-
sonable diversity would lead to the performance improve-
ment when detecting the objects in different classes. To
verify our claim, we ablate the meta-loss Lmeta(φ) used
to increase the diversity of class-attentive vectors. The ab-
lation is shown in Table 6 Ablation 2. Obviously, the Meta
R-CNN performances in base and novel classes are signiﬁ-
cantly improved by adding the meta-loss.
6.3. Few-shot object segmentation
As we demonstrated in our methodology, Meta R-CNN
is a versatile meta-learning framework to achieve few-shot
object structure prediction, especially, not just limited in the
object detection task. To verify our claim, we deploy PRN
to change a Mask R-CNN [17] (MRCN) into its Meta R-
CNN version. This Meta R-CNN using ResNet-50 [19] as
its backbone, would be evaluated on the instance-level ob-
ject segmentation track on MS COCO benchmark. We re-
port the standard COCO metrics based on object detection
and segmentation. Noted that, AP in object segmentation
is evaluated by using mask IoU. We use the trainval35k im-
ages for training and val5k for testing where the 20 classes
in PASCAL VOC [9] as novel classes and the remaining 60
categories in COCO [27] as base classes. Base classes have
abundant labeled samples with instance segmentation while
novel classes only have K-shot annotated bounding boxes
and instance segmentation masks. K is set to 5,10 and 20 in
our object segmentation experiments.
Results. Due to the relatively competitive performances
of FRCN+ft+full shown in few-shot object detection, we
adopt the same-style training strategy for MRCN, leading
to MRCN+ft+full on object detection and instance-level
object segmentation results in Table. 7.
It could be ob-
served that our proposed Meta R-CNN is consistently su-
perior to MRCN+ft+full across 5,10,20-shot settings with
signiﬁcant margins in few-shot object segmentation tasks.
For instance, Meta R-CNN achieves a 1.7% performance
improvement (6.2% vs.4.5%) on object detection and 2.7%
performance improvement (6.4% vs.3.7%) on instance seg-
mentation. These evidences further demonstrate the superi-
ority and universality of our Meta R-CNN presenting. Com-
prehensive results are found in our supplementary material.
7. Discussion and Future Work
Few-shot object detection/ segmentation are very valu-
able as their successes would lead to an extensive variety of
visual tasks generalizing to newly-emerged concepts with-
out heavily consuming labor annotation. Our work takes an
insightful step towards the successes by proposing a ﬂexi-
ble and simple yet effective framework, e.g., Meta R-CNN.
Standing on the shoulders of Faster/ Mask R-CNN, Meta
R-CNN overcomes the shared weakness of existing meta-
learning algorithms that almost disable to recognize the se-
mantic information entangled with multiple objects. Simul-
taneously, it endows traditional Faster/ Mask R-CNN with
the generalization capability in front of few-shot objects in
novel classes. It is lightweight, plug-and-play, and performs
impressively in few-shot object detection/ segmentation. It
is worth noting that, as Meta R-CNN solely remodels the
predictor branches into a meta-learner, it potentially can be
extended to a broad range of models [15, 20, 24, 46] in the
entire R-CNN family. To this Meta R-CNN might enable
visual structure prediction in the more challenging few-shot
8

## [第 9 页]

conditions, e.g., few-shot relationship detection and others.
8. Appendix
8.1. Accelerated task adaptation
Meta-learning facilitates Faster R-CNN to detect novel-
class few-shot objects. Through the lens of stochastic opti-
mization, it gives the credits to the task adaptation acceler-
ation. More speciﬁcally, we observe the performance com-
parison between Faster R-CNN (trained by two-phase strat-
egy, i.e., FRCN+ft-full) and Meta R-CNN over iterations.
As shown in Fig 8.1, Meta R-CNN presents as an envelope
that upper bounds Faster R-CNN. It indicates meta-learning
encouraging faster performance improvement to novel-class
object detection.
Figure 5. Normalized mAP w.r.t. novel-class object detection over
iterations. The mean and variance values of Normalized mAP are
computed by class-speciﬁc Normalized AP, which is normarlized
by the converged value of AP against number of training iterations.
8.2. Attentive vector analysis
As we mentioned in the paper, Meta R-CNN takes class
attentive vectors to remodel Faster R-CNN, while class at-
tentive vectors are inferred by averaging the object attentive
vectors in each class. It implies that learning good repre-
sentation of object attentive vectors would lead to the suc-
cess of Meta R-CNN. To this end, we visualize the object
attentive vectors used for testing by t-SNE [29], and com-
pare the same visualization when Meta R-CNN is trained
without meta-loss
 Lmeta(φ)

. All are illustrated in Fig
8.2. First, we ﬁnd that object attentive vectors tend to clus-
ter together when they belong to the same class and repulse
those from the other classes (See Fig 8.2 (a)). These object
attentive vectors produce more deterministic class attentive
vector (less inter-class variance when choosing different ob-
jects to induce class attentive vectors). To this Meta R-CNN
is endowed with more stable performance, since class at-
tentive vectors would not signiﬁcant change when objects
change. Distinct from this, when Meta R-CNN is trained
without meta-loss
 Fig 8.2 (b)

, object attentive vectors be-
come more diverse and the inter-class variance is very large.
These object attentive vectors bring about two negative ef-
fects to Meta R-CNN: 1). Due to the large inter-class vari-
ance, the trained model suffers unstable performances: if
we change the objects, the according class attentive vectors
will signiﬁcantly change. 2). The inferred class attentive
vectors are probably close, resulting ambiguous object de-
tection produced by the corresponding class-speciﬁc predic-
tor heads.
In Fig 8.2 (a), it is also observed that the classes with
similar semantics would be closer to those with different
semantics. For instance, ‘Car’, ‘Bus’, ‘Train’ are close to-
gether, as they all belong to vehicle. The observation un-
veils that Meta R-CNN may achieve novel-class object de-
tection by the aid of the base-class objects that share similar
semantic information.
Figure 6. The t-SNE visualization of object attentive vectors with
respect to Meta R-CNN trained w/wo meta-loss. For each class,
10 objects are taken to produce the object attentive vectors for vi-
sualization. Color indicates class (Best viewed in color).
8.3. Few-shot object detection
In Table 8, we conduct the PASCAL VOC experimental
results based on few-shot object detection in details. These
experiments are based on three different novel / base-class
split settings: Novel-class Split-1 (“bird”, “bus”, “cow”,
“mbike”, “sofa”/ rest); Novel-class Split-2 (“aero”, “bot-
tle”,“cow”,“horse”,“sofa” / rest) and Novel-class Split-3
(“boat”, “cat”, “mbike”,“sheep”, “sofa”/ rest).
8.4. Few-shot object segmentation
In Table 9 10, we conduct the COCO experiments
based on few-shot object segmentation in two differ-
ent novel/base-class split settings.
In novel-class split-
1, the novel class selection follows the classes in PAS-
CAL VOC. In novel-class split-2, we randomly choose
(’person’,’car’, ’motorcycle’, ’airplane’, ’bus’, ’train’,
’cow’,’elephant’,’zebra’,’tennis
racket’,’bed’,
’refrigera-
tor’,’pizza’, ’toilet’,’microwave’,’truck’,’umbrella’, ’hand-
bag’, ’parking meter’, ’teddy bear’) as novel classes. In
the 5-/10-shot experiment in Split-1, we develop two vari-
ants from our Meta R-CNN, i.e., (224x224) and (600x600).
They indicate different resolution of the input in meta
9

## [第 10 页]

Table 8. AP and mAP on VOC2007 test set for novel classes and base classes of the ﬁrst base/novel split. We evaluate the performance for
different shots novel-class examples with FRCN under ResNet-101. RED/BLUE indicate the SOTA/the second best. (Best viewd in color)
Novel-class Split-1
Novel-class Split-2
Novel-class Split-3
Shot
Baselines
bird bus cow mbike sofa mean aero bottle cow horse sofa mean boat cat mbike sheep sofa mean
1
YOLO-Few-shot[21] 13.5 10.6 31.5 13.8
4.3 14.8 11.8
9.1
15.6 23.7 18.2 15.7 10.8 44.0 17.8
18.1
5.3 19.2
FRCN+joint
9.7
0.0
1.5
0.5
1.8
2.7
1.6
0.3
3.2
3.6
0.8
1.9
0.2 21.9
0.0
1.1
3.0
5.2
FRCN+ft
13.4 14.8 4.9
25.6
0.7 11.9 0.5
0.2
15.9 12.2 0.6
5.9 10.4 7.3
13.1
3.5
0.6
5.0
FRCN+ft-full
14.3 16.6 16.4 18.7
2.9 13.8 0.5
0.4
22.7 15.0 0.7
7.9
0.8 26.4 12.3
9.3
0.1
9.8
Meta R-CNN (ours)
6.1 32.8 15.0 35.4
0.2 19.9 23.9
0.8
23.6 3.1
0.7 10.4 0.6 31.1 28.9
11.0
0.1 14.3
2
YOLO-Few-shot[21] 21.2 12.0 16.8 17.9
9.6 15.5 28.6
0.9
27.6 0.0 19.5 15.3 5.3 46.4 18.4
26.1 12.4 21.7
FRCN+joint
12.4 0.1
2.2
0.3
0.5
3.1
2.3
0.2
3.9
5.4
1.0
2.6
1.3 25.0
0.2
9.7
1.5
7.5
FRCN+ft
5.4 19.0 39.8 16.6
1.2 16.4 3.6
1.3
13.1 23.3 1.4
8.5
5.3 16.9 10.2
14.3
1.1
9.6
FRCN+ft-full
8.1 25.9 49.3 13.0
1.5 19.6 3.5
0.1
36.1 35.7 1.1 15.3 2.2 25.6 13.9
13.9
0.9 11.3
Meta R-CNN (ours) 17.2 34.4 43.8 31.8
0.4 25.5 12.4
0.1
44.4 50.1 0.1 19.4 10.6 24.0 36.2
19.2
0.8 18.2
3
YOLO-Few-shot [21] 26.1 19.1 40.7 20.4 27.1 26.7 29.4
4.6
34.9 6.8 37.9 22.7 11.2 39.8 20.9
23.7 33.0 25.7
FRCN+joint
13.7 0.4
6.4
0.8
0.2
4.3 16.7
0.2
7.4 15.7 0.5
8.1
0.2 37.2
0.6
17.2
0.1 11.1
FRCN+ft
31.1 24.9 51.7 23.5 13.6 29.0 29.8
0.1
40.3 43.8 2.9 23.4 3.7 32.8 18.2
30.7
5.0 18.1
FRCN+ft-full
29.1 34.1 55.9 28.6 16.1 32.8 31.9
0.3
45.2 50.4 3.4 26.2 10.6 27.2 16.5
31.7
9.5 19.1
Meta R-CNN (ours) 30.1 44.6 50.8 38.8 10.7 35.0 25.2
0.1
50.7 53.2 18.8 29.6 16.3 39.7 32.6
38.8 10.3 27.5
5
YOLO-Few-shot[21] 31.5 21.1 39.8 40.0 37.0 33.9 33.1
9.4
38.4 25.4 44.0 30.1 14.2 57.3 50.8
38.9 41.6 40.6
FRCN+joint
17.4 7.9
9.6
14.0
9.1 11.8 3.2
4.5
16.1 24.8 0.6
9.9
1.6 39.7
3.2
16.4
3.4 12.9
FRCN+ft
31.3 36.5 54.1 26.5 36.2 36.9 17.5
2.3
39.6 55.0 31.2 29.1 5.1 41.7 33.1
36.2 37.9 30.8
FRCN+ft-full
36.1 44.6 56.0 33.5 37.2 41.5 23.1
3.9
44.7 54.0 32.2 31.6 11.0 51.8 36.0
41.3 34.6 35.0
Meta R-CNN (ours) 35.8 47.9 54.9 55.8 34.0 45.7 28.5
0.3
50.4 56.7 38.0 34.8 16.6 45.8 53.9
41.5 48.1 41.2
10
YOLO-Few-shot [21] 30.0 62.7 43.2 60.6 39.6 47.2 43.2 13.9 41.5 58.1 39.2 39.2 20.1 51.8 55.6
42.4 36.6 41.3
FRCN+joint
14.6 20.3 19.2 24.3
2.2 16.1 17.6
9.1
13.8 21.6 0.8 12.6 2.3 43.0 17.4
12.6
1.0 15.3
FRCN+ft
31.3 36.5 54.1 26.5 36.2 36.9 46.5
4.5
34.0 57.9 1.1 28.8 15.5 65.2 53.6
40.9 41.9 43.4
FRCN+ft-full
40.1 47.8 45.5 47.5 47.0 45.6 44.3
3.0
42.9 59.4 46.2 39.1 19.4 64.3 57.3
40.9 43.4 45.1
Meta R-CNN (ours) 52.5 55.9 52.7 54.6 41.6 51.5 52.8
3.0
52.1 70.0 49.2 45.4 13.9 72.6 58.3
47.8 47.6 48.1
Table 9. Few-shot detection and instance segmentation performance on COCO minival set for novel classes under Mask R-CNN with
ResNet-50. The evaluation based on 5/10/20-shot-object in novel classes.
COCO Novel-class Split-1
Box
Mask
shot
method
AP
AP50
AP75
APS
APM
APL
AP
AP50
AP75
APS
APM
APL
5
MRCN+ft-full
1.3
3.0
1.1
0.3
1.1
2.4
1.3
2.7
1.1
0.3
0.6
2.2
Meta R-CNN (224x224) 2.4+1.1
5.8+2.8
1.5+0.4 0.8+0.5 2.5+1.4 3.7+1.3 2.2+0.9
4.9+2.2
1.7+0.6 0.2−0.1 1.7+1.1 3.6+1.4
Meta R-CNN (600x600) 3.5+2.2
9.9+6.9
1.2+0.1 1.2+0.9 3.9+2.8 5.8+3.4 2.8+1.5
6.9+4.2
1.7+0.6 0.3+0.0 2.3+1.7 4.7+2.5
10
MRCN+ft-full
2.5
5.7
1.9
2.0
2.7
3.9
1.9
4.7
1.3
0.2
1.4
3.2
Meta R-CNN (224x224) 4.3+1.8
9.4+3.7
3.3+1.4 1.3−0.7 0.4−2.3 6.4+2.5 3.7+1.8
8.4+3.7
2.9+1.6 0.3+0.1 0.2−1.2 5.6+2.4
Meta R-CNN (600x600) 5.6+3.1 14.2+8.5 3.0+1.1 2.0+0.0 6.6+3.9 8.8+4.9 4.4+2.5 10.6+5.9 3.3+2.0 0.5+0.3 3.6+2.2 7.2+4.0
20
MRCN+ft-full
4.5
9.8
3.4
2.0
4.6
6.2
3.7
8.5
2.9
0.3
2.5
5.8
Meta R-CNN (224x224) 6.2+1.7 16.6+6.8 2.5−0.9 1.7−0.3 6.7+2.1 9.6+3.4 6.4+2.7 14.8+6.3 4.4+1.5 0.7+0.4 4.9+2.4 9.3+3.5
(reference)-set Dmeta. Since object segmentation concerns
more detailed semantic than object detection, increasing
the resolution of reference image can signiﬁcantly improve
the segmentation performance on those objects in the data-
starve categories. For a fair comparison with other base-
lines, the images used for training (Dtrain) and evaluation
(Dtest) are consistent in 224x224 across all baselines.
8.5. Construction Ablation of PRN
We additionally test four designs to model a predictor
head in different manners: concate (Concatenate the class
attentive vector and RoI feature for the class-speciﬁc predic-
tion), plus (elementwise-plus of class attentive feature and
RoI feature for the class-speciﬁc prediction), unshare (The
parameters of PRN and R-CNN counterpart are not shared),
limited meta set (Only use the image-related classes to
generate Dmeta).
Results are shown in Table.11.
con-
cate shows superior in “Base” object detection while ours
(channel-wise attention) performs better in ”Novel” object
detection.
10

## [第 11 页]

Table 10. Few-shot detection and instance segmentation performance on COCO minival set for novel classes under Mask R-CNN with
ResNet-50. The evaluation based on 5/10/20-shot-object in novel classes.
COCO Novel-class Split-2
Box
Mask
shot
method
AP
AP50
AP75
APS
APM
APL
AP
AP50
AP75
APS
APM
APL
5
MRCN+ft-full
2.3
4.4
2.3
0.6
2.3
3.2
2.1
3.9
2.0
0.3
1.8
3.1
Meta R-CNN (224x224) 3.3+1.0
9.4+5.0
1.1−1.2
1.7+1.1
3.9+1.6
4.4+1.2
2.3+0.2 5.1 +1.2 1.8−0.2 0.4+0.1 2.2+0.4 3.8+0.7
Meta R-CNN (600x600) 3.1+0.8
8.9+4.5
1.1−1.2
1.1+0.6
3.0+0.7
5.1+1.9
2.2+0.1
4.7+0.8
1.9−0.1 0.4+0.1 1.7−0.1 3.2+0.1
10
MRCN+ft-full
2.6
6.0
1.8
1.2
2.7
3.6
2.8
5.7
2.3
0.5
2.6
4.1
Meta R-CNN (224x224) 3.9+1.3 11.2+5.2 1.4−0.4
1.9+0.7
4.0+1.3 5.9 +2.3
2.9+0.1
6.3+0.6
2.1−0.2 0.5+0.0 2.8+0.2 5.0+0.9
Meta R-CNN (600x600) 3.9+1.3 11.0+5.0 1.7−0.1
1.7+0.5
3.9+1.2
6.2+2.6
2.8+0.0
6.4+0.7
2.1−0.2 0.5+0.0 2.7+0.1 4.5+0.4
20
MRCN+ft-full
3.4
8.1
2.3
2.2
3.7
4.9
3.3
7.4
2.3
0.8
3.2
5.5
Meta R-CNN (ours)
4.7+1.3 10.2+2.1 3.8+1.5 2.8 +0.6 5.4+1.7
7.2+2.3
4.5+1.2
9.4+2.0
3.8+1.5 1.1+0.3 4.5+1,3 7.8+2.3
Table 11. The ablation of different variations on PRN
shot
Variations
Base Novel shot
Variations
Base Novel
3
concate
67.0
33.6
10
concate
68.4
50.5
plus
64.1
32.9
plus
67.9
48.7
unshare
59.8
21.2
unshare
67.3
40.5
limited meta set 55.8
33.4
limited meta set 61.4
49.9
ours
64.8
35.0
ours
67.9
51.5
References
[1] R. Amit and R. Meir.
Meta-learning by adjusting pri-
ors based on extended pac-bayes theory.
arXiv preprint
arXiv:1711.01244, 2017. 2, 3
[2] A. Arnab and P. H. Torr.
Bottom-up instance seg-
mentation using deep higher-order crfs.
arXiv preprint
arXiv:1609.02583, 2016. 1, 2
[3] L. Bertinetto, J. F. Henriques, J. Valmadre, P. Torr, and
A. Vedaldi.
Learning feed-forward one-shot learners.
In
Advances in Neural Information Processing Systems, pages
523–531, 2016. 2
[4] H. Chen, Y. Wang, G. Wang, and Y. Qiao. Lstd: A low-shot
transfer detector for object detection. In Thirty-Second AAAI
Conference on Artiﬁcial Intelligence, 2018. 2
[5] L. Chen, H. Zhang, J. Xiao, L. Nie, J. Shao, W. Liu, and
T. S. Chua. Sca-cnn: Spatial and channel-wise attention in
convolutional networks for image captioning. 2016. 4
[6] L.-C. Chen, A. Hermans, G. Papandreou, F. Schroff,
P. Wang, and H. Adam.
Masklab: Instance segmentation
by reﬁning object detection with semantic and direction fea-
tures. In Proceedings of the IEEE Conference on Computer
Vision and Pattern Recognition, pages 4013–4022, 2018. 2
[7] J. Dai, K. He, Y. Li, S. Ren, and J. Sun. Instance-sensitive
fully convolutional networks. In European Conference on
Computer Vision, pages 534–549. Springer, 2016. 2
[8] J. Dai, Y. Li, K. He, and J. Sun. R-fcn: Object detection
via region-based fully convolutional networks. In Advances
in neural information processing systems, pages 379–387,
2016. 2
[9] M. Everingham, L. Van Gool, C. K. Williams, J. Winn, and
A. Zisserman. The pascal visual object classes (voc) chal-
lenge. International journal of computer vision, 88(2):303–
338, 2010. 5, 8
[10] L. Fei-Fei, R. Fergus, and P. Perona. A bayesian approach to
unsupervised one-shot learning of object categories. In IEEE
International Conference on Computer Vision, 2008. 1, 2
[11] C. Finn, P. Abbeel, and S. Levine. Model-agnostic meta-
learning for fast adaptation of deep networks. In Proceedings
of the 34th International Conference on Machine Learning-
Volume 70, pages 1126–1135. JMLR. org, 2017. 1, 2
[12] S. Gidaris and N. Komodakis.
Dynamic few-shot visual
learning without forgetting. In Proceedings of the IEEE Con-
ference on Computer Vision and Pattern Recognition, pages
4367–4375, 2018. 2
[13] R. Girshick. Fast r-cnn. In Proceedings of the IEEE inter-
national conference on computer vision, pages 1440–1448,
2015. 2, 4
[14] R. Girshick, J. Donahue, T. Darrell, and J. Malik. Rich fea-
ture hierarchies for accurate object detection and semantic
segmentation.
In Proceedings of the IEEE conference on
computer vision and pattern recognition, pages 580–587,
2014. 2
[15] G. Gkioxari, R. Girshick, P. Dollr, and K. He. Detecting and
recognizing human-object interactions. 2017. 8
[16] D. Ha, A. Dai, and Q. V. Le. Hypernetworks. arXiv preprint
arXiv:1609.09106, 2016. 2
[17] K. He, G. Gkioxari, P. Dollr, and R. Girshick. Mask r-cnn.
In 2017 IEEE International Conference on Computer Vision
(ICCV), 2017. 2, 5, 7, 8
[18] K. He, X. Zhang, S. Ren, and J. Sun. Spatial pyramid pooling
in deep convolutional networks for visual recognition. IEEE
transactions on pattern analysis and machine intelligence,
37(9):1904–1916, 2015. 2
[19] K. He, X. Zhang, S. Ren, and J. Sun. Deep residual learn-
ing for image recognition. In Proceedings of the IEEE con-
ference on computer vision and pattern recognition, pages
770–778, 2016. 8
[20] R. Hu, P. Dollr, K. He, T. Darrell, and R. Girshick. Learning
to segment every thing. 2017. 8
[21] B. Kang, Z. Liu, X. Wang, F. Yu, J. Feng, and T. Darrell.
Few-shot object detection via feature reweighting.
arXiv
preprint arXiv:1812.01866, 2018. 2, 5, 6, 7, 10
[22] L. Karlinsky, J. Shtok, S. Harary, E. Schwartz, A. Aides,
R. Feris, R. Giryes, and A. M. Bronstein.
Repmet:
Representative-based metric learning for classiﬁcation and
11

## [第 12 页]

few-shot object detection. In Proceedings of the IEEE Con-
ference on Computer Vision and Pattern Recognition, pages
5197–5206, 2019. 2
[23] M. Khodak, M.-F. Balcan, and A. Talwalkar.
Provable
guarantees for gradient-based meta-learning. arXiv preprint
arXiv:1902.10644, 2019. 2, 3
[24] A. Kirillov, R. Girshick, K. He, and P. Dollr. Panoptic feature
pyramid networks. 2019. 8
[25] G. Koch, R. Zemel, and R. Salakhutdinov.
Siamese neu-
ral networks for one-shot image recognition. In ICML Deep
Learning Workshop, volume 2, 2015. 1, 2
[26] B. M. Lake, R. Salakhutdinov, and J. B. Tenenbaum. Human-
level concept learning through probabilistic program induc-
tion. Science, 350(6266):1332–1338, 2015. 1, 2
[27] T.-Y. Lin, M. Maire, S. Belongie, J. Hays, P. Perona, D. Ra-
manan, P. Doll´ar, and C. L. Zitnick. Microsoft coco: Com-
mon objects in context. In European conference on computer
vision, pages 740–755. Springer, 2014. 5, 7, 8
[28] W. Liu, D. Anguelov, D. Erhan, C. Szegedy, S. Reed, C.-
Y. Fu, and A. C. Berg. Ssd: Single shot multibox detector.
In European conference on computer vision, pages 21–37.
Springer, 2016. 2
[29] L. v. d. Maaten and G. Hinton. Visualizing data using t-sne.
Journal of machine learning research, 9(Nov):2579–2605,
2008. 9
[30] N. Mishra, M. Rohaninejad, X. Chen, and P. Abbeel. A sim-
ple neural attentive meta-learner. 2017. 4
[31] P. O. Pinheiro, R. Collobert, and P. Doll´ar. Learning to seg-
ment object candidates. In Advances in Neural Information
Processing Systems, pages 1990–1998, 2015. 2
[32] P. O. Pinheiro, T.-Y. Lin, R. Collobert, and P. Doll´ar. Learn-
ing to reﬁne object segments. In European Conference on
Computer Vision, pages 75–91. Springer, 2016. 2
[33] S. Qiao, C. Liu, W. Shen, and A. L. Yuille. Few-shot im-
age recognition by predicting parameters from activations.
In Proceedings of the IEEE Conference on Computer Vision
and Pattern Recognition, pages 7229–7238, 2018. 2
[34] J. Redmon, S. Divvala, R. Girshick, and A. Farhadi. You
only look once: Uniﬁed, real-time object detection. In Pro-
ceedings of the IEEE conference on computer vision and pat-
tern recognition, pages 779–788, 2016. 1, 2
[35] J. Redmon and A. Farhadi. Yolo9000: better, faster, stronger.
In Proceedings of the IEEE conference on computer vision
and pattern recognition, pages 7263–7271, 2017. 6
[36] S. Ren, K. He, R. Girshick, and J. Sun. Faster r-cnn: to-
wards real-time object detection with region proposal net-
works. 2015. 1, 2, 5
[37] P. Shyam, S. Gupta, and A. Dukkipati. Attentive recurrent
comparators. 2017. 1, 2
[38] J. Snell, K. Swersky, and R. S. Zemel. Prototypical networks
for few-shot learning. 2017. 1, 2, 5
[39] F. Sung, Y. Yang, L. Zhang, T. Xiang, P. H. Torr, and T. M.
Hospedales.
Learning to compare: Relation network for
few-shot learning. In Proceedings of the IEEE Conference
on Computer Vision and Pattern Recognition, pages 1199–
1208, 2018. 2
[40] J. R. Uijlings, K. E. Van De Sande, T. Gevers, and A. W.
Smeulders. Selective search for object recognition. Inter-
national journal of computer vision, 104(2):154–171, 2013.
2
[41] O. Vinyals, C. Blundell, T. Lillicrap, K. Kavukcuoglu, and
D. Wierstra. Matching networks for one shot learning. 2016.
1, 2, 3, 5
[42] Y. X. Wang, R. Girshick, M. Hebert, and B. Hariharan. Low-
shot learning from imaginary data. 2018. 1, 3, 5
[43] Y. X. Wang and M. Hebert. Learning to Learn: Model Re-
gression Networks for Easy Small Sample Learning. 2016.
1, 4
[44] Y.-X. Wang, D. Ramanan, and M. Hebert. Learning to model
the tail. In Advances in Neural Information Processing Sys-
tems, pages 7029–7039, 2017. 2
[45] Z. Wu, C. Shen, and A. v. d. Hengel. Bridging category-
level and instance-level semantic image segmentation. arXiv
preprint arXiv:1605.06885, 2016. 2
[46] J. Yang, J. Lu, S. Lee, D. Batra, and D. Parikh. Graph r-
cnn for scene graph generation. In European Conference on
Computer Vision, 2018. 8
[47] C. Zhang, S. Bengio, M. Hardt, B. Recht, and O. Vinyals.
Understanding deep learning requires rethinking generaliza-
tion. 2017. 1
[48] Z. Zhang, S. Fidler, and R. Urtasun. Instance-level segmen-
tation for autonomous driving with deep densely connected
mrfs. In Proceedings of the IEEE Conference on Computer
Vision and Pattern Recognition, pages 669–677, 2016. 2
[49] Z. Zhang, A. G. Schwing, S. Fidler, and R. Urtasun. Monoc-
ular object instance segmentation and depth ordering with
cnns. In Proceedings of the IEEE International Conference
on Computer Vision, pages 2614–2622, 2015. 2
12