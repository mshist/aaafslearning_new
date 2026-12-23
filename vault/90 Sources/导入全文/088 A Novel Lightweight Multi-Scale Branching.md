---
type: source
title: "全文：A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification"
paper: "[[088 A Novel Lightweight Multi-Scale Branching]]"
source_file: "2611.00099.pdf"
chars: 122807
created: 2026-12-17
---

# 全文：A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification

> [!warning] 自动抽取
> 由收件箱导入自动抽取，未校对；公式、表格、图注可能丢失或错位。原件：`收件箱/2611.00099.pdf`

## [第 1 页]

Date of publication xxxx 00, 0000, date of current version xxxx 00, 0000.
Digital Object Identifier 10.1109/ACCESS.2026.0000000
A Novel Lightweight Multi-Scale Branching
Encoder for Few-Shot Image Classification
ORIOD MALO1, ALEXANDRE XAVIER FALCÃO2, and LAURENT NAJMAN3,4
1AI Laboratory, Faculty of Computer Science and Information Technology, University Metropolitan Tirana, Tirana, Albania (e-mail: omalo@umt.edu.al)
2Institute of Computing (IC), University of Campinas (UNICAMP), Campinas, Brazil (e-mail: afalcao@ic.unicamp.br)
3Math. Department, Khalifa University, Abu Dhabi, UAE
4LIGM, Université Gustave Eiffel, CNRS, Marne-la-Vallée, France (e-mail: laurent.najman@esiee.fr)
Corresponding author: Laurent Najman (e-mail: laurent.najman@esiee.fr).
ABSTRACT Few-Shot Learning (FSL) addresses classification scenarios in which only a small number of
labeled examples are available for each class. This paper presents the Sum12 Multi-Scale branching encoder,
a lightweight convolutional architecture designed to improve the embedding stage of Prototypical Networks
without substantially increasing computational cost. The encoder uses seven parallel convolutional branches
whose kernel-size combinations sum to 12, allowing local and broader spatial structures to be represented
within a unified Multi-Scale feature space. The proposed architecture was evaluated on Omniglot, CIFAR-
FS, FC100, and miniImageNet under controlled few-shot learning protocols and compared with the original
Prototypical Network encoder and Inception-inspired branch variants. Additional ablation studies have
investigated fusion strategies, dilated convolutions, branch compositions, and receptive field budget. Beyond
few-shot learning, the encoder was also tested on the MedMNIST 2D benchmark to assess its behavior in
conventional supervised medical image classification. Across these experiments, Sum12 generally improved
the low-shot classification performance with respect to the basic ProtoNet encoder while preserving a
compact model size. These properties suggest that the proposed encoder may be suitable for low-data
visual recognition and resource-constrained intelligent imaging applications. However, complete end-to-
end validation on the target embedded platform, including resolution of the observed implementation
discrepancies, remains future work.
INDEX TERMS Few-shot learning, Lightweight neural networks, Low-shot image classification, Multi-
Scale convolutional encoder, Prototypical networks, Resource-constrained medical imaging
I. INTRODUCTION
T
EXTBOOK Machine Learning and Deep Learning solu-
tions are typically developed under the assumption that
sufficient data is available for the network to effectively learn
the target concept. However, many real-life scenarios vio-
late this assumption, particularly in medical imaging, where
data heterogeneity, annotation costs, and variability across
acquisition settings limit the availability of labeled samples.
The branch of Machine Learning that specializes in training
models with few data points is known as Few-Shot Learn-
ing (FSL), which provides a natural framework for studying
learning under severe data constraints.
Despite extensive progress in Few-Shot Learning, most
studies have focused on meta-learning strategies, metric
learning formulations, and training paradigms. Simultane-
ously, the design of the encoder, which is the fundamental
feature extractor that forms the base of these systems, has
remained comparatively simple. In particular, Prototypical
Networks, one of the most influential and broadly adopted
FSL methods, rely on a basic convolutional encoder, which
limits their ability to extract diverse, scale-invariant represen-
tations. This limitation is particularly evident in image anal-
ysis problems in which relevant structures occur at multiple
spatial scales, which is a common characteristic of medical
images. This design limitation motivates the search for a more
expressive encoder that enhances the feature diversity without
impairing the computational efficiency.
To address this limitation, the Sum12 Multi-Scale encoder
is introduced as a novel, lightweight convolutional archi-
tecture designed to enhance representation learning in data-
limited and scale-heterogeneous environments. This encoder
was evaluated in the Few-Shot Learning framework using a
controlled and established testing protocol. The architecture
employs a branching multi-scale configuration that combines
convolutional paths with varying kernel-size sequences, each
constrained to a cumulative kernel-size sum of 12. This ap-
VOLUME 11, 2023
1
arXiv:2611.00099v1 [cs.CV] 26 Oct 2026

## [第 2 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
proach enables the network to capture both local and global
patterns within a single feature-extraction stage, resulting in
a more robust and semantically rich embedding space.
We extensively evaluated the proposed encoder on multiple
standard Few-Shot benchmarks such as Omniglot, CIFAR-
FS, FC100, and miniImageNet, and compared it with the
baseline Prototypical Networks. Furthermore, we bench-
marked its behavior against the Inception module [10], which
similarly employs branching convolutions with varying ker-
nel sizes, to better contextualize the proposed architecture
within existing Multi-Scale designs.
Following the preliminary evaluation of the encoder, a
series of ablation studies was conducted to investigate the ef-
fects of Multi-Scale branching, fusion strategies, kernel dila-
tion, and branch composition under various training and eval-
uation conditions. These studies aimed to provide a deeper
understanding of the behavior of the architecture in different
contexts.
To assess generalization beyond Few-Shot Learning and
evaluate the relevance of the proposed encoder for medical
image analysis, the Sum12 Multi-Scale encoder was also
tested on the MedMNIST 2D benchmark. This benchmark
comprises 12 heterogeneous medical imaging datasets span-
ning multiple modalities and anatomical regions.
The results in MedMNIST 2D demonstrate the eligi-
bility of the encoder as a possible lightweight and high-
performance model for conventional image classification
tasks. In addition, the trained encoders remained relatively
lightweight in size and relied exclusively on convolutional
building blocks, making the architecture a suitable candidate
for deployment studies in resource-constrained environments.
Because this size exceeded the internal memory available on
the microcontroller boards at our disposal, we deployed a
quantized variant with dilated convolutions, which fit within
the memory budget of the target board. However, the val-
idation of the generated on-target implementation showed
low agreement with the reference Python implementation,
with approximately 35.2% cosine similarity and 28.2% mean
absolute error. Therefore, the on-target implementation has
not yet been functionally validated for few-shot classification.
The remainder of this paper is organized as follows. Sec-
tion II reviews the related work and outlines the theoretical
background that supports this proposal. Section III details the
architectural design of the encoder, and Section IV presents
the experimental setup used to obtain the results reported
in Section V. Section VI concludes the paper and discusses
potential directions to further improve the Sum12 Multi-Scale
branching encoder.
The first known FSL methodology used two identical
convolutional neural networks (CNNs) with shared weights,
trained in pairs labeled "same" or "different", thereby relying
on the similarity between the input and the query [17]. Im-
mediately thereafter, [15] incorporated attention mechanisms,
an episodic training paradigm, and full-context embeddings
into the Few-Shot Learning framework. The episodic training
procedure enabled the model to train under conditions iden-
tical to those at test time, thereby supporting the classifica-
tion with a dynamically varying support set. The full-context
embedding is formulated such that a function conditioned
on the entire set, excluding the sample itself, produces each
sample’s representation and allows the network to capture
inter-sample dependencies within each episode. In parallel,
[22] augmented neural networks with an external memory
module in which a recurrent controller, such as an LSTM,
interacts with a differentiable memory matrix that stores
representations of previously encountered examples. In this
manner, the controller merges slow gradient-based learning
with a fast memory-based adaptation. Other advancements
include finding a model initialization that can be quickly
fine-tuned to new tasks with only a few gradient steps and
examples [19], using meta-learners to generate fast-adapting
parameters for few-shot tasks [16], extending variational au-
toencoder architectures to operate on entire datasets instead
of individual data points [20], and replacing fixed distance
functions with a learnable comparison module [23].
In addition to the methods mentioned above, Prototypical
Networks (ProtoNets) are extremely efficient and conceptu-
ally simple. The core idea behind ProtoNets is to compute the
mean feature representation for each class, called the class
prototype, and classify each new image by assigning it to a
class whose prototype has the smallest Euclidean distance to
the image [1]. Subsequent research has extended ProtoNets
beyond the classification problem in the domain of Few-
Shot Semantic Segmentation, where prototypes formed from
annotated support masks guide pixel-level decisions in query
images [2], [3], [4], as well as integrate task guidance [5], [6]
and iterative attention mechanisms and refinement [7], [8].
Research on ProtoNets and other FSL methods has made
significant progress, leading to the development and explo-
ration of new, advanced techniques for Few-Shot Classifica-
tion. A notable detail that can be noticed in the aforemen-
tioned studies is that the encoder architecture often corre-
sponds to the overall functionality of the system, thereby
exhibiting a form of structural parallelism. For example, [17],
which aims to determine whether two images are "same" or
"different", employs an encoder composed of two identical
CNNs sharing the same weights. Although precisely identi-
fying the best encoder for a given methodology or problem
remains nearly impossible owing to the black-box nature
of Deep Neural Networks (DNNs), the observed parallelism
between architecture and functionality offers an encouraging
path for exploring new encoder designs. Given that Prototypi-
cal Networks use a simple convolutional block as the encoder,
ProtoNets are ideal candidates for investigating improved
encoder architectures [1].
Despite the rapid evolution of Few-Shot Learning method-
ologies, little attention has been devoted to the architectural
expressiveness of encoders. Existing approaches typically
employ shallow, monolithic, or very deep, heavy encoder
backbones, whose limited receptive diversity constrains the
richness of the resulting feature space. This gap suggests that
improvements in encoder design could yield substantial gains
2
VOLUME 11, 2023

## [第 3 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 1. Effective receptive field (RF) of each branch stack. Stride = 1,
no dilation. For a stack of kernels {ki }, RF = 1 + P
i (ki −1).
Branch
Kernel stack
P(ki −1)
RF
B1
3 + 3 + 3 + 3
2 + 2 + 2 + 2 = 8
1 + 8 = 9
B2
6 + 3 + 3
5 + 2 + 2 = 9
1 + 9 = 10
B3
3 + 6 + 3
2 + 5 + 2 = 9
1 + 9 = 10
B4
3 + 3 + 6
2 + 2 + 5 = 9
1 + 9 = 10
B5
9 + 3
8 + 2 = 10
1 + 10 = 11
B6
3 + 9
2 + 8 = 10
1 + 10 = 11
B7
6 + 6
5 + 5 = 10
1 + 10 = 11
in representational capacity without altering the overarch-
ing meta-learning framework. Motivated by this observation,
the next section introduces the Sum12 Multi-Scale encoder.
This architecture leverages Multi-Scale feature extraction and
integrates it into Prototypical Networks while maintaining
simplicity and efficiency, yielding a lightweight CNN.
II. THEORETICAL BACKGROUND
Neural networks and artificial intelligence applications often
seek to approximate biological information processing. For
example, humans can recognize the same object across vastly
different viewing distances and distinguish it from other ob-
jects by relying on several distinctive features that are already
stored in memory. Consequently, representing visual informa-
tion across multiple spatial scales is a fundamental property
of natural intelligent vision systems. This was formalized
scientifically in 1994 with Tony Lindeberg’s Scale-Space
Theory [25], which established that any image representation
consistent with the principles of linearity, shift invariance, and
semigroup properties must be generated through convolution
with a Gaussian kernel:
L(x, y; σ) = G(x, y; σ) ∗f (x, y)
(1)
where f (x, y) is the original image, G(x, y; σ) is the Gaussian
kernel with variance σ2, and ∗denotes convolution. Increas-
ing σ corresponds to observing structures at progressively
coarser scales while avoiding spurious artifacts [25], [26].
The proposed Sum12 encoder is only loosely inspired by
this general idea of representing visual information at multi-
ple spatial extents. It should not be interpreted as a discrete ap-
proximation of Gaussian scale-space. Sum12 branches are fi-
nite, learned, nonlinear transformations rather than Gaussian
smoothing operators, and they are not constrained to satisfy
the semigroup or non-creation-of-new-extrema properties of
Gaussian scale-space. Likewise, the branch identifier does not
correspond to the Gaussian scale parameter σ or to a variance
σ2. The relationship between the two frameworks is therefore
limited to this broad conceptual motivation.
With respect to CNNs, stacking spatial convolutional layers
progressively enlarges the theoretical receptive field of units
in deeper layers [14], [24]. In such networks, this receptive-
field expansion is an indirect consequence of layer stack-
ing rather than an explicitly defined Gaussian scale parame-
ter. Table 1 reports the theoretical receptive field associated
with each Sum12 branch stack. These values describe the
spatial extent of the corresponding convolutional paths, but
they should not be interpreted as discrete Gaussian scales.
Branches with the same theoretical receptive-field size but
different kernel orderings remain distinct learned nonlinear
transformations.
One way to gain more control over a CNN is to introduce
a Multi-Scale design that expands convolutional kernel sizes
laterally, rather than increasing depth, through multiple par-
allel branches operating over different spatial extents. This
approach provides a structured mechanism for extracting and
aggregating information from multiple receptive-field con-
figurations, which is particularly relevant to the low-data
regimes considered in Few-Shot Learning (FSL).
The lateral expansion of convolutional encoders has previ-
ously been explored in the Inception family of architectures,
starting with the Inception module [10], as well as in mixed-
kernel and adaptive-kernel convolutional designs [11], [12],
and in MSENet [35], a lightweight network proposed for fry
counting in aquaculture.
The Inception module consists of three convolutional
branches with kernel sizes of 1×1, 3×3, and 5×5, along
with a max-pooling branch of size 3×3. Pointwise (1×1)
convolutions precede the 3×3 and 5×5 convolutions and
follow the max-pooling operation to reduce dimensionality
and improve computational efficiency [13].
MSENet is a three-column convolutional network designed
to transform a grayscale fry image into a single-channel
density map. In MSENet, the first column starts with a 9 × 9
convolution and continues with several 7 × 7 blocks, the
second starts with a 7 × 7 convolution and continues with
5×5 blocks, and the third starts with a 5×5 convolution and
continues with 3 × 3 blocks. Pooling layers are inserted after
the first two blocks [35].
MixConv [11] implements branching differently. Instead
of constructing parallel branches in the classical way, it
partitions the input channels into groups and applies depth-
wise convolutions with different kernel sizes to the different
groups. The processed channel groups are then recombined
along the channel dimension.
Adaptive-kernel convolutional designs provide an alterna-
tive way of implementing multi-scale processing within a
single layer. Tek et al. [12] introduced filter-wise adaptive
receptive fields within a convolutional layer by modulating
each filter with a trainable Gaussian envelope function. The
Gaussian-envelope formulation in [12] builds on Lindeberg’s
generalized Gaussian scale-space framework [38]. This al-
lows different filters in the same layer to learn different ef-
fective spatial extents, providing an implicit intra-layer form
of multi-scale processing rather than an explicit multi-branch
lateral expansion within the same filter.
Motivated by these observations, we propose a Multi-Scale
branching encoder whose central design constraint is that the
kernel sizes within each branch sum to 12.
VOLUME 11, 2023
3

## [第 4 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
III. SUM12 MULTI-SCALE BRANCHING ENCODER
ARCHITECTURE
The Sum12 Multi-Scale encoder begins with a base block
consisting of two consecutive convolutional layers with 3×3
kernels, each followed by batch normalization and ReLU acti-
vation. This base block produces a shared feature map, which
is then distributed to seven parallel convolutional branches.
Each branch is composed of filters with kernel sizes of 3×3,
6×6, or 9×9. The depth of each branch, which can include
two, three, or four convolutional layers, is chosen such that
the sum of the kernel sizes within a branch equals 12. Specif-
ically, one branch contains four 3×3 convolutions, one branch
contains two 6×6 convolutions, two branches each combine
one 3×3 and one 9×9 convolution, and the remaining three
branches each combine two 3×3 convolutions and one 6×6
convolution. Together, these configurations exhaust the or-
dered additive arrangements of 3, 6, and 9 that sum to 12.
We impose the rule that the sum of the kernel sizes within
each branch must equal 12, using kernels drawn from the set
{3, 6, 9}. This constraint provides a compact and controlled
receptive-field budget while allowing several ordered branch
configurations. Other target sums are possible, such as 6, 9,
15, and 18; however, as shown in Section V-B3, increasing
the target sum also increases the model weight.
There is also a distinction between the two types of con-
volutional blocks used in the network: those applied to the
input image and those employed within the branches. The
former consists of a convolution n×n, batch normalization, a
ReLU activation, and a 2D max pooling layer. In contrast, the
convolutional blocks used in the branches omit the pooling
operation. This structural difference is illustrated in Figure 1.
FIGURE 1. Convolution blocks used in the Sum12 Multi-Scale encoder.
Convolution Block A is used for the double convolution before branching;
Convolution Block B is used in the branches.
Because larger kernels reduce the spatial extent of the
output feature map, the results of the seven branches are
center-cropped to a common spatial size ( ˆH, ˆW), denoted
˜Fk = Ck(Fk). After alignment, the final feature representa-
tion is obtained through an element-wise arithmetic mean as
follows:
Fsum = 1
B
B
X
k=1
˜Fk
(2)
where B denotes the number of branches, which in our
case equals 7. In FSL experiments following the Prototypical
Network methodology, the resulting embedding Φ(x) = Fsum
is then passed to the metric stage, where the class prototypes
are calculated as the mean of the support embeddings. The
query samples are classified according to their Euclidean
distance from each prototype.
The proposed Sum12 encoder is shown in Figure 2. The
differences between the Sum12 Multi-Scale branching en-
coder and the other multi-scale architectures are as follows.
Inception and MSENet construct explicit parallel convo-
lutional paths that process the same input using different
receptive-field configurations, and concatenate the outputs of
these paths. The Inception Module employs relatively shallow
branches containing different kernel sizes, pointwise con-
volutions, and a separate pooling branch, whereas MSENet
employs deeper convolutional columns. MixConv partitions
the input channels into groups and applies depthwise convolu-
tions with different kernel sizes to the different groups, which
are subsequently recombined along the channel dimension.
In contrast, the Sum12 design is based on the idea that
each ordered sequence of heterogeneous-kernel convolutions
defines a distinct transformation. Sum12 therefore represents
different kernel orderings as separate deep convolutional
branches, distinguishing it from the other architectures con-
sidered here.
The final fusion operation is also different. Inception,
MixConv, and MSENet all combine their respective outputs
through channel-wise concatenation. By contrast, Sum12
computes an element-wise arithmetic mean of its spatially
aligned branch outputs. This operation represents fixed uni-
form weighting, unlike the adaptive weighted combination
used by Adaptive Kernel Convolution.
Among the architectures discussed above, MSENet may
appear to be the most structurally similar to Sum12 because
its columns are deep and contain several convolutional op-
erations. Adaptive Kernel Convolution, on the other hand,
shares the closest conceptual motivation with Sum12, as it
also draws on Lindeberg’s theory.
Unlike Sum12, which was designed as a FSL encoder,
MSENet was developed for fish-fry counting and there-
fore designed to generate a spatial density map in which
each location represents an estimated fry density. Fur-
thermore, MSENet incorporates residual channel attention.
Each MSENet column ends with a pre-activation residual
block containing two 3×3 convolutions and a Squeeze-and-
Excitation (SE) mechanism.
The conceptual difference between Sum12 and Adaptive
Kernel Convolution lies in how the two architectures incor-
porate ideas from Lindeberg’s theory. In [12], Gaussian func-
tions are introduced explicitly as envelope functions. Sum12
does not directly implement Gaussian functions or the for-
mal properties of Gaussian scale-space. It should instead be
understood as being inspired only to a degree by multi-scale
and scale-space principles rather than as a direct application
of Lindeberg’s theory in CNNs.
To summarize, the features that distinguish Sum12 from
the above-mentioned architectures are the joint use of order-
4
VOLUME 11, 2023

## [第 5 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
FIGURE 2. Proposed Sum12 encoder: seven parallel convolutional branches (3×3, 6×6, 9×9); outputs are averaged to form the embedding.
sensitive heterogeneous-kernel convolutional branches, a
fixed cumulative kernel-size sum of 12 within each branch,
and parameter-free element-wise mean fusion in a lightweight
encoder designed for few-shot classification.
A comparative analysis between the Inception module and
the Sum12 Multi-Scale branching encoder, including the ef-
fect of the max-pooling branch on accuracy, is presented in
Section V-B5. Another difference is the use of concatena-
tion in the Inception module. Concatenation combines fea-
tures from different branches, preserving individual identities
while increasing the number of channels because each branch
contributes its own set of features. This is useful for Inception,
a building block of larger networks, because it allows subse-
quent layers to learn combinations of features through later
convolutions.
On the other hand, summation and averaging, as described
in (2), keep the number of channels constant, so the output
has the same depth as the single-branch output. With respect
to FSL, summation and averaging also serve as a form of
regularization, reducing inter-branch variance and stabiliz-
ing learned features while encouraging the network to learn
shared patterns across scales rather than treating them as
separate.
IV. EXPERIMENTAL SETUP
This section presents the experimental setup used to eval-
uate the Sum12 Multi-Scale branching encoder. In the first
subsection, we describe the four Few-Shot Learning datasets
used to test the encoder within the Prototypical Network
classification framework. In the second subsection, we intro-
duce the MedMNIST 2D dataset and outline the experiments
conducted in a conventional machine learning setting.
For all the experiments, we performed three independent
training runs and reported their averages. For all datasets
except BreastMNIST, the accuracy values exhibited low vari-
ance across the trained models. The high variance observed
in the BreastMNIST dataset is explained in Section V-C.
A. FEW-SHOT LEARNING BENCHMARKS
We evaluated the effectiveness of the proposed Sum12 Multi-
Scale encoder by conducting few-shot classification exper-
iments using Omniglot, CIFAR-FS, FC100, and miniIma-
geNet. We trained both the baseline Prototypical Network
encoder and the Sum12 Multi-Scale encoder under identical
episodic meta-learning conditions, using the same episode
sampling strategy, optimizer, learning rate, and number of
training episodes. This training regime ensures that we can
attribute any performance differences solely to the encoder
architecture rather than to training variations.
The encoder was trained for 10,000 episodic iterations
following the protocol introduced in [1]. Below, we report
the average classification accuracy obtained in 1,000 test
episodes. The experiments were conducted in 5-Way and 20-
Way settings, with 1-Shot and 5-Shot support configurations.
For Omniglot, we also studied the evolution of accuracy
across training episodes and reported the relative performance
gains across training setups. Classification was performed
using the standard prototype-based inference of Prototypical
Networks [1], which averages the support embeddings for
each class to form a class prototype. Each query example
VOLUME 11, 2023
5

## [第 6 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
was then classified based on the closest prototype in the
embedding space.
B. MEDMNIST 2D
Given that the Inception module is a conventional non-FSL
methodology [10], we also aimed to evaluate whether the pro-
posed encoder can be effectively adapted to non-FSL bench-
marks. A benchmark of particular interest is the MedMNIST
2D collection introduced in [27]. MedMNIST 2D comprises
12 datasets of various 2D medical images, each of which is
resized to 28 × 28 pixels. The corresponding classification
tasks include eight multi-class classification problems, two
binary classification tasks, one multi-label binary classifica-
tion task, and one regression task. Regarding dataset sizes,
the smallest subsets are BreastMNIST (780 samples), Reti-
naMNIST (1,600 samples), and PneumoniaMNIST (5,856
samples). All remaining datasets contain more than 10,000
samples, with four exceeding 100,000 samples. The largest
dataset, TissueMNIST, consists of 236,386 microscopic im-
ages of kidney cortex tissue. Lastly, of the 12 MedMNIST
datasets, three are based on abdominal CT scans. These are
named OrganAMNIST, OrganCMNIST, and OrganSMNIST,
where the letters A, C, and S stand for Axial, Coronal, and
Sagittal views of the abdominal CT scan.
The authors of [27] also provide benchmark perfor-
mance figures for several existing architectures and Au-
toML methodologies. Specifically, they trained and evalu-
ated ResNet-18 and ResNet-50, as well as three automated
learning systems: Auto-sklearn, AutoKeras, and Google Au-
toML Vision. Among these methods, AutoKeras and Google
AutoML Vision employ Neural Architecture Search (NAS),
whereas Auto-sklearn relies on ensemble methods and hy-
perparameter optimization. By training and evaluating the
Sum12 Encoder on these datasets, we enable a direct compari-
son with widely adopted baselines, test its ability to generalize
beyond the Few-Shot Learning domain, and demonstrate its
applicability in a broader biomedical context.
For MedMNIST 2D, we trained the Sum12 Multi-Scale
encoder in a standard supervised classification setting rather
than in a few-shot episodic regime. For each dataset, we used
the official training/validation/test splits provided in [27]. We
trained the model from scratch using the cross-entropy loss
and the Adam optimizer with a learning rate of (1 × 10−3).
This training was conducted for 100 epochs with full-batch
shuffling and without early stopping, using StepLR learning-
rate decay with a decay factor γ = 0.1 at epochs 50 and
75. During testing, we passed model outputs through softmax
(or sigmoid for binary and multi-label tasks) and evaluated
predictions using the official MedMNIST Evaluator utility,
which reports both accuracy (ACC) and area under the ROC
curve (AUC). In compiling results, the obtained metrics were
averaged over three independent training runs.
We tested the ResNet-18 and ResNet-50 architectures at
input resolutions of 28 × 28 and 224 × 224, with the latter
obtained by upscaling the original 28 × 28 images.
V. RESULTS AND DISCUSSION
A. FEW-SHOT LEARNING BASELINE DATASETS
1) Omniglot
The first dataset we used was Omniglot, which is used very
often in FSL experiments [1], [15], [19], [22], [23]. This
dataset consists of 1,623 handwritten character classes col-
lected from 50 distinct letters, ranging from real scripts such
as Latin and Cyrillic to fictional scripts. Each class contains
only 20 examples, yielding a total of approximately 32,460
grayscale images. This structure makes Omniglot a dataset
characterized by very few samples per class but a large num-
ber of classes overall. Each grayscale character image has a
small resolution of 28×28 pixels.
For the evaluation of Sum12 on Omniglot, we trained
both the original Prototypical Network encoder and the pro-
posed Sum12 Multi-Scale branching encoder at a 28×28-
pixel resolution. To ensure a perfectly controlled and re-
peatable comparison, the Prototypical Network was retrained
using the same random seed, optimization settings, and con-
volutional kernel configuration of the Sum12 encoder. Mod-
els were trained for 2000 to 10000 episodic iterations, with
performance evaluated every 2000 episodes using 1000 test
episodes. This evaluation protocol allows us to analyze not
only the final performance but also the convergence behavior,
highlighting the differences in how quickly each architecture
saturates its maximum accuracy.
The training results confirm that both encoders achieve
very high accuracies, reflecting the relative simplicity of
Omniglot compared to natural image datasets. As presented
in Table 16, the Sum12 Multi-Scale Branching Encoder con-
sistently outperforms the original encoder. This improved
performance is also confirmed by the gain heatmap in Fig-
ure 7. Among the four test configurations, the 20-Way 1-Shot
scenario shows the largest gain for the Sum12 Multi-Scale
Branching Encoder compared with the basic encoder used in
Prototypical Networks. These results lead us to hypothesize
that, in the Omniglot dataset, the performance gain increases
with the difficulty of the n-Way k-Shot setting as n increases.
To verify this hypothesis, we conducted an additional exper-
iment in which both encoders were trained in 5-Way and 30-
Way configurations with 1-shot and 5-shot support sets and
then tested in 30-Way and 60-Way configurations with 1-shot
and 5-shot support sets. The results are presented in Table 2.
The gain ranges from +0.88% to +2.56% in various 5-Shot
setups and from +2.34% to +5.72% in 1-Shot learning setups.
The most recent methodologies reporting exact Omniglot
accuracies, namely Relation Networks [23] from 2018 and
Multilevel Second-Order (MlSo) Few-Shot Learning [31]
from 2022, surpass the accuracy of the Sum12 Multi-Scale
Branching Encoder. For 5-Way 1-Shot, 5-Way 5-Shot, 20-
Way 1-Shot, and 20-Way 5-Shot, Relation Networks report
99.6±0.2%, 99.8±0.1%, 97.6±0.2%, and 99.1±0.1%, re-
spectively, whereas MlSo FSL reports 99.9%, 99.9%, 98.7%,
and 99.7%. Referring to Table 16 in Appendix A, the Sum12
Multi-Scale Branching Encoder achieves its maximal accura-
cies when trained at 60-Way and evaluated in 5-Way or 20-
6
VOLUME 11, 2023

## [第 7 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
Way scenarios. Taking into account MlSo, which is the better
performer of the two comparison methods, the differences
between MlSo and the best average accuracies of Sum12 are
0.7%, 0.1%, 1.8%, and 0.5%.
The advantage of our encoder is that, with respect to [23],
the performance difference remains below 1% in all four stan-
dard N-Way K-Shot setups. With respect to [31], it remains
below 1% in all cases except the 20-Way 1-Shot setting, while
maintaining a significantly lower computational cost and a
much smaller model size. More recent studies, such as [32]
and [33], consider such small differences to be relatively mi-
nor because they indicate that the data set has been saturated
and suggest that other aspects should be considered when
comparing the models.
MlSo constructs second-order feature representations by
computing covariance matrices from convolutional feature
maps at multiple network stages, thereby capturing pairwise
co-activation relationships beyond first-order averaging. The
construction of these covariance descriptors requires matrix
multiplications between feature activations, which can scale
from O(d2) to O(d3) depending on the feature dimensional-
ity and normalization step. These matrices are subsequently
power-normalized to suppress activation burstiness and sta-
bilize statistical magnitude before being used in metric com-
parison. Although these second-order descriptors improve
discrimination, they introduce substantial computational and
memory overhead, increasing both training and inference
costs.
In contrast, our encoder avoids covariance computation
entirely, relying instead on a purely first-order, Multi-Scale
feature representation that preserves efficiency and compact-
ness while still yielding competitive class separability in the
prototype space. This keeps the model size low and supports
its role as a lightweight encoder.
In [44], the supplementary material accompanying [43],
Liu et al. report classification results for Cosine-Similarity-
Based Prototypical Networks (CSPN) and Bias-Diminishing
CSPN (BD-CSPN) under 5-Way 1-Shot and 5-Way 5-Shot
evaluation. The two methods are evaluated using ConvNet-
64, ConvNet-128, ConvNet-256, ResNet-12, and WRN-28-
10 backbones. With ResNet-12, CSPN obtains accuracies of
98.70% and 99.72% in the 1-Shot and 5-Shot settings, respec-
tively, while BD-CSPN obtains 99.80% and 99.77%. With
WRN-28-10, CSPN achieves 99.02% and 99.82%, whereas
BD-CSPN achieves 99.08% and 99.85% in the corresponding
settings. These results also show that increasing backbone
capacity does not uniformly improve every configuration, as
ResNet-12 obtains the highest 1-Shot BD-CSPN accuracy.
Because CSPN and BD-CSPN employ different training and
inference procedures from those used for Sum12, and because
BD-CSPN additionally uses transductive query-set informa-
tion, the following comparisons are intended to contextualize
accuracy rather than constitute strictly controlled compar-
isons with the more contemporary methods.
As shown in Table 16, when Sum12 is trained and evaluated
under the same 5-Way configurations, it obtains accuracies
of 97.53% and 99.31% in the 1-Shot and 5-Shot settings,
respectively. In the 1-Shot setting, Sum12 exceeds CSPN with
the ConvNet-64 and ConvNet-128 backbones but remains
below the other CSPN configurations and all reported BD-
CSPN configurations. Its 5-Shot accuracy is below all the
values reported by Liu et al. The highest Sum12 accuracies
are obtained after training for 10,000 episodes using higher-
way tasks. Specifically, training with 60-Way 1-Shot episodes
yields an accuracy of 99.19% under 5-Way 1-Shot evaluation,
while training with 60-Way 5-Shot episodes yields 99.80%
under 5-Way 5-Shot evaluation. The latter result exceeds all
the reported ConvNet and ResNet-12 results and is lower only
than the WRN-28-10 CSPN and BD-CSPN results of 99.82%
and 99.85%, respectively.
Lastly, Yoon et al. [42] report accuracies of 98.07% and
99.49% for TapNet under 20-Way 1-Shot and 20-Way 5-
Shot evaluation, respectively, after meta-training with 60-
Way episodes. By comparison, Sum12 achieves 96.46% and
99.04% when trained and evaluated under the correspond-
ing 20-Way configurations, and 96.82% and 99.20% when
trained using 60-Way 1-Shot and 60-Way 5-Shot episodes
and subsequently evaluated under the corresponding 20-Way
settings. Consequently, the Sum12 results obtained after 60-
Way training provide the closest protocol comparison with
TapNet, although the methods, backbone architectures, and
numbers of training episodes still differ. In particular, TapNet
was trained for 100,000 episodes, whereas the Sum12 exper-
iments used 10,000 episodes.
2) FC100
The second benchmark is FC100, a dataset derived from
CIFAR-100 and designed as a challenging few-shot learning
dataset. Oreshkin et al. [18] designed FC100 to reduce the
information overlap between classes by splitting CIFAR-100
according to superclasses rather than individual classes. The
dataset partitions 100 categories into 60 for training, 20 for
validation, and 20 for testing, ensuring that evaluation occurs
exclusively on novel classes. The images were resized to
84×84 pixels, and the models were trained and evaluated
under the episodic meta-learning paradigm. In this way, the
experimental setup promotes generalization to unseen tasks
and discourages overfitting to low-level visual similarities.
Table 3 reports the results obtained by ProtoNet and the
proposed Sum12 Multi-Scale Branching Encoder across the
different training and evaluation configurations, together with
the corresponding accuracy differences between Sum12 and
ProtoNet. Across the 16 comparisons, Sum12 outperforms
ProtoNet in nine cases and underperforms it in seven. The
differences range from a decrease of 1.24 percentage points,
observed when the models are trained using 5-Way 1-Shot
episodes and evaluated in the 5-Way 5-Shot setting, to an
improvement of 3.22 percentage points, observed when they
are trained using 20-Way 1-Shot episodes and evaluated in the
5-Way 5-Shot setting.
When trained using the 5-Way 1-Shot configuration,
Sum12 performs below ProtoNet in all four evaluation set-
VOLUME 11, 2023
7

## [第 8 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 2. Omniglot stress-test: ProtoNet vs. Sum12. Gains are (Sum12 −ProtoNet).
Testing Config
Training A
Training B
Proto
Sum12
Gain
Proto
Sum12
Gain
30-Way 1-Shot
88.19%
91.94%
+3.75
86.17%
90.09%
+3.92
30-Way 5-Shot
95.98%
97.12%
+1.14
96.01%
97.71%
+1.70
60-Way 1-Shot
82.93%
87.75%
+4.82
79.77%
85.49%
+5.72
60-Way 5-Shot
93.76%
95.53%
+1.77
93.57%
96.13%
+2.56
tings, with differences of −0.81, −1.24, −0.60, and −0.61
percentage points, respectively. Conversely, when trained us-
ing the 20-Way 1-Shot configuration, Sum12 outperforms
ProtoNet in all four evaluation settings, with gains of +1.41,
+3.22, +1.06, and +2.79 percentage points, respectively.
The remaining 5-Way 5-Shot and 20-Way 5-Shot training
configurations produce mixed results, thus the advantage of
Sum12 on FC100 is not uniform across all experimental
conditions and appears to depend on the episodic training
configuration.
For comparison with deeper residual backbones, Lee et al.
[39] report accuracies of 37.5% and 52.5% on FC100 under
5-Way 1-Shot and 5-Way 5-Shot evaluation, respectively,
using Prototypical Networks with a ResNet-12 backbone. In
comparison, when Sum12 is trained and evaluated under the
corresponding 5-Way configurations, it obtains accuracies of
27.10% and 42.89% in the 1-Shot and 5-Shot settings, respec-
tively. Furthermore, training using 20-Way 1-Shot episodes
yields 29.17% under 5-Way 1-Shot evaluation, while training
using 20-Way 5-Shot episodes yields 46.09% under 5-Way
5-Shot evaluation. Relative to Prototypical Networks with
ResNet-12, these highest Sum12 results are lower by 8.33
and 6.41 percentage points in the 1-Shot and 5-Shot settings,
respectively.
Other methods using ResNet-12 report even higher ab-
solute accuracies. Lee et al. [39] obtain 41.1% and 55.5%
with MetaOptNet-SVM, while Tian et al. [45] report 42.6%
and 59.1% with RFS-simple and 44.6% and 60.9% with
RFS-distill. For WRN-based models, Dhillon et al.
[41]
report accuracies of 38.25% and 57.19% using inductive fine-
tuning with a WRN-28-10 backbone. Their transductive fine-
tuning method obtains 43.16% and 57.57%, although this
configuration additionally uses information from the unla-
beled query set during adaptation. These methods employ
deeper backbones and different training, adaptation, and in-
ference procedures from those used for Sum12; therefore, the
above-mentioned comparisons are intended to contextualize
the accuracy range in the dataset.
Although the improvements observed on FC100 are less
consistent than those obtained on the other datasets, they
can be contextualized within the broader range of results
reported for early metric-based FSL methods. In the context
of miniImageNet, the Matching Networks method with fine-
tuning improves accuracy from a base range of 23.0%–38.4%
to 41.2%–46.6% [15]. Likewise, under 5-Way 5-Shot evalu-
ation, the Sum12 encoder achieves 42.89% ± 0.48% when
trained using 5-Way 5-Shot episodes, or 46.09% ± 0.48%
when trained using 20-Way 5-Shot episodes. These values
are not intended as direct comparisons with FC100, since the
datasets differ in their class structure and difficulty, but rather
as contextual examples of the performance ranges reported
for foundational metric-based FSL methods.
Based on the FC100 results, although Sum12 does not
consistently outperform the original ProtoNet encoder under
every training configuration, it achieves higher accuracy in
the majority of the reported comparisons and provides its
most consistent improvements when trained using 20-Way 1-
Shot episodes.
3) CIFAR-FS
The third dataset used for FSL testing was CIFAR-FS, another
dataset derived from CIFAR-100, introduced by Bertinetto
et al. [9]. CIFAR-FS uses a 64/16/20 class split for training,
validation, and testing. Unlike FC100, it preserves the original
class-level partitioning, thereby maintaining a higher visual
overlap between classes. Each image is 32×32 pixels, making
the dataset computationally lightweight yet visually complex
owing to its natural image variability. Consequently, this
dataset serves as an intermediate benchmark as it is harder
than Omniglot due to its natural textures and colors, yet less
abstract than FC100 in terms of hierarchical dissimilarity.
As an intermediate-complexity dataset, CIFAR-FS is used to
compare the performance of the Sum12 Multi-Scale Branch-
ing Encoder with that of the Inception module.
The CIFAR-FS pipeline begins by loading the base CIFAR-
100 dataset and splitting the classes using either the official
JSON file or a deterministic fallback split, consisting of 64
training, 16 validation, and 20 test classes. The transforms
consist of ToTensor() followed by normalization using
the CIFAR-100 mean values (0.5071, 0.4865, 0.4409) and
standard deviation values (0.2673, 0.2564, 0.2762). During
training, RandomHorizontalFlip with p = 0.5 is ap-
plied to support examples; no augmentation is applied to
query examples or during validation and testing.
Table 4 reports results on CIFAR-FS across multiple cross-
way generalization settings. Both encoders were trained un-
der conventional 5-Way or 20-Way protocols and subse-
quently evaluated in 5-Way and 20-Way classification set-
tings with 1-shot and 5-shot support sets. The baseline Pro-
toNet achieves competitive accuracy; however, its perfor-
mance remains consistently below that of the Sum12 Multi-
Scale Branching Encoder, particularly in the more demanding
20-Way evaluations. For example, when trained on 20-Way
1-Shot episodes, Sum12 improved upon ProtoNet by nearly
8
VOLUME 11, 2023

## [第 9 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 3. FC100 (84×84): ProtoNet vs. Sum12. Best in each pair in bold. Gains are reported as Sum12 −ProtoNet in percentage points.
Trained at
Encoder
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
ProtoNet
27.91% ± 0.42
37.49% ± 0.45
9.23% ± 0.13
14.94% ± 0.14
5W-1S
Sum12
27.10% ± 0.39
36.25% ± 0.44
8.63% ± 0.11
14.33% ± 0.13
Gain
−0.81
−1.24
−0.60
−0.61
5W-5S
ProtoNet
28.30% ± 0.39
41.33% ± 0.45
9.70% ± 0.13
17.89% ± 0.15
5W-5S
Sum12
28.35% ± 0.39
42.89% ± 0.48
9.23% ± 0.13
19.36% ± 0.15
Gain
+0.05
+1.56
−0.47
+1.47
20W-1S
ProtoNet
27.76% ± 0.41
36.67% ± 0.44
9.23% ± 0.12
14.64% ± 0.14
20W-1S
Sum12
29.17% ± 0.39
39.89% ± 0.46
10.29% ± 0.13
17.43% ± 0.15
Gain
+1.41
+3.22
+1.06
+2.79
20W-5S
ProtoNet
29.23% ± 0.40
45.27% ± 0.48
10.23% ± 0.13
20.74% ± 0.17
20W-5S
Sum12
28.86% ± 0.39
46.09% ± 0.48
9.68% ± 0.14
21.48% ± 0.16
Gain
−0.37
+0.82
−0.55
+0.74
TABLE 4. CIFAR-FS (32×32): ProtoNet vs. Sum12 across training/evaluation settings. Best in each pair in bold.
Trained at
Encoder
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
ProtoNet
56.69% ± 0.73
72.02% ± 0.60
29.06% ± 0.29
45.47% ± 0.30
5W-1S
Sum12
62.82% ± 0.75
77.46% ± 0.57
35.42% ± 0.34
53.18% ± 0.30
5W-5S
ProtoNet
56.47% ± 0.76
75.03% ± 0.58
30.02% ± 0.32
49.61% ± 0.29
5W-5S
Sum12
62.25% ± 0.70
80.20% ± 0.53
35.20% ± 0.31
57.47% ± 0.29
20W-1S
ProtoNet
64.16% ± 0.79
78.39% ± 0.57
36.21% ± 0.33
54.37% ± 0.32
20W-1S
Sum12
71.93% ± 0.77
84.36% ± 0.47
45.81% ± 0.38
63.41% ± 0.32
20W-5S
ProtoNet
58.84% ± 0.76
80.42% ± 0.52
32.63% ± 0.34
57.82% ± 0.31
20W-5S
Sum12
64.43% ± 0.74
84.05% ± 0.45
39.59% ± 0.38
64.73% ± 0.31
8 percentage points (71.9% vs. 64.2%) in the 5-Way 1-Shot
test and by more than 9 percentage points (45.8% vs. 36.2%)
in the 20-Way 1-Shot test. Similar gains are observed across
other conditions, with the advantage of Multi-Scale feature
extraction being most visible in high-way, low-shot regimes
where finer discrimination is required. These findings show
that the Sum12 Multi-Scale Branching Encoder consistently
improves upon the ProtoNet baseline across the CIFAR-FS
training and evaluation configurations considered here. An
independently executed CIFAR-FS training-trajectory exper-
iment, in which performance was evaluated at intermediate
training episode counts, is reported in Table 17. Because this
training-trajectory experiment was executed separately from
the experiments reported in Table 4, its final 10k results are
not expected to reproduce exactly the values reported in Ta-
ble 4. The corresponding gain heatmap is shown in Figure 8.
Lee et al. [39] report accuracies of 72.2% and 83.5% on
CIFAR-FS under 5-Way 1-Shot and 5-Way 5-Shot evaluation,
respectively, using Prototypical Networks with a ResNet-
12 backbone. In comparison, when Sum12 is trained and
evaluated under matching 5-Way configurations, it achieves
62.82% in the 1-Shot setting and 80.20% in the 5-Shot setting.
However, higher-way training improves the Sum12 results
substantially. Training under the 20-Way 1-Shot configura-
tion yields 71.93% under 5-Way 1-Shot evaluation and also
produces the highest 5-Way 5-Shot result of 84.36%. Relative
to Prototypical Networks with ResNet-12, this Sum12 config-
uration is 0.27 percentage points lower in the 1-Shot setting
but 0.86 percentage points higher in the 5-Shot setting.
Tian et al. [45] report accuracies of 71.5% and 86.0%
with RFS-simple and 73.9% and 86.9% with RFS-distill
in the 1-Shot and 5-Shot settings, respectively. The RFS-
trainval and RFS-distill-trainval variants achieve even higher
results. For WRN-based models, Gidaris et al. [40] report
that Prototypical Networks with a WRN-28-10 backbone
achieve 68.35% and 81.79% on CIFAR-FS. The best Sum12
results exceed these ProtoNet–WRN values numerically by
3.58 and 2.57 percentage points in the 1-Shot and 5-Shot
settings, respectively. Still, they remain below state-of-the-
art methods such as the cosine-classifier model with auxiliary
rotation prediction, which achieves 73.62% under 5-Way 1-
Shot evaluation and 86.05% under 5-Way 5-Shot evaluation.
4) miniImageNet
The fourth and final baseline benchmark used in the few-
shot learning (FSL) experiments was miniImageNet. The
miniImageNet dataset is a subset of the ImageNet dataset and
consists of 100 classes, each containing 600 RGB images with
a resolution of 84×84×3. The dataset is split into 64 training
classes, 16 validation classes, and 20 test classes, ensuring
that evaluation is performed exclusively on previously unseen
categories.
What distinguishes miniImageNet from the other baseline
datasets is its pronounced sensitivity to small architectural
and optimization changes. This sensitivity makes the repro-
ducibility of previously reported results on miniImageNet
particularly challenging, as minor variations in implementa-
tion details can lead to noticeable performance differences.
Because the goal of this study is to introduce a new compact
encoder and compare it against established approaches, and
because the original Prototypical Networks paper [1] does not
provide exhaustive reproducibility details, we aimed to obtain
results as close as possible to those reported in the original
work under controlled and well-documented conditions.
VOLUME 11, 2023
9

## [第 10 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 5. Few-shot classification accuracies on miniImageNet. All accuracy results are averaged over 600 test episodes and are reported with 95%
confidence intervals.
Model
Dist.
Fine Tune
5W-1S
5W-5S
Baseline Nearest Neighbors [1]
Cosine
N
28.86% ± 0.54
49.79% ± 0.79
Matching Networks [15]
Cosine
N
43.40% ± 0.78
51.09% ± 0.71
Matching Networks FCE [15]
Cosine
N
43.56% ± 0.84
55.31% ± 0.73
Meta-Learner LSTM [21]
–
N
43.44% ± 0.77
60.60% ± 0.71
Prototypical Networks [1]
Euclid.
N
49.42% ± 0.78
68.20% ± 0.66
Relation Network [23]
–
N
50.44% ± 0.82
65.32% ± 0.70
Prototypical Networks (ours, reproduced)
Euclid.
N
48.28% ± 0.81
66.12% ± 0.64
Sum12 Multi-Scale with adaptive pooling and SE-like
gating (ours)
Euclid.
N
52.81% ± 0.85
69.45% ± 0.68
We achieved comparable performance using the com-
monly adopted PKL-cached version of the miniImageNet
dataset. To this end, we implemented a custom dataset class
that loads images directly from pickle files and converts
them using Image.fromarray(img). The preprocessing
pipeline consisted only of ToTensor(), and no normaliza-
tion was applied in the referenced notebook. Consequently,
the backbone received RGB images scaled to the [0, 1] range
by ToTensor(), with all images stored at a resolution of
84 × 84 × 3. All experiments were conducted with CUDA,
and the random seed was fixed at 42 to ensure reproducibility.
Furthermore, we used the crop and fusion methods in the
miniImageNet experiments, which differed from those used
for the other three datasets. Because cropping and averaging
discard border information from branches with smaller ker-
nels, we instead applied adaptive pooling combined with SE-
like gating. Thus, the Sum12 Multi-Scale encoder used here
specifically combines adaptive pooling and SE-like gating.
This approach was adopted as the first step towards exploring
various crop and fusion strategies. A complete ablation study
of crop and fusion strategies is presented in Subsection V-B1.
We trained the model for up to 200 meta-epochs, each
consisting of 400 episodes, although early stopping was trig-
gered before reaching the maximum number of epochs in
all cases. Following the evaluation protocol of [1], we used
two configurations: for the 1-shot scenario, we trained on
30-Way 1-Shot tasks and evaluated 5-Way 1-Shot tasks; for
the 5-shot scenario, we trained on 20-Way 5-Shot tasks and
evaluated 5-Way 5-Shot tasks. Under these settings, training
the Prototypical Network encoder required 148 and 163 meta-
epochs for the 1-shot and 5-shot cases, respectively, whereas
training the proposed Sum12 Multi-Scale Branching Encoder
required only 78 and 88 meta-epochs. In all experiments, we
evaluated the model over 600 test episodes.
Using this setup, we obtained the accuracies of 48.28 ±
0.81% for the 1-shot case and 66.12 ± 0.64% for the 5-shot
case when training the Prototypical Network, compared to the
reported 49.42 ± 0.78% and 68.20 ± 0.66% in [1]. Under the
same conditions, replacing the Prototypical Network encoder
with the proposed Sum12 Multi-Scale Branching Encoder
yielded accuracies of 52.81 ± 0.85% in the 1-shot scenario
and 69.45 ± 0.68% in the 5-shot scenario. These results
are higher than those reported for both Relation Networks
and Prototypical Networks in the same 5-way miniImageNet
settings. A quantitative comparison is presented in Table 5.
Since the original random seeds and the exact determinism
settings used in [1] are not available, our reproduced ProtoNet
results are lower than the originally reported values by 1.14
percentage points in the 5-Way 1-Shot setting and by 2.08
percentage points in the 5-Way 5-Shot setting. However, the
reproduced ProtoNet and Sum12 models were trained and
evaluated using the same random seed and controlled deter-
ministic settings. Therefore, Table 5 emphasizes the relative
improvement obtained by replacing the reproduced ProtoNet
encoder with Sum12. Under these controlled conditions,
Sum12 improves upon the reproduced ProtoNet baseline by
52.81% −48.28% = 4.53 percentage points in the 5-Way
1-Shot setting and by 69.45% −66.12% = 3.33 percentage
points in the 5-Way 5-Shot setting.
To place these controlled improvements within the broader
deep-backbone literature, Lee et al. [39] report accuracies of
59.25% and 75.60% on miniImageNet under 5-Way 1-Shot
and 5-Way 5-Shot evaluation, respectively, using Prototypical
Networks with a ResNet-12 backbone. Relative to these re-
sults, Sum12 is lower by 6.44 percentage points in the 1-Shot
setting and by 6.15 percentage points in the 5-Shot setting. Al-
though both methods are based on the Prototypical Networks
framework, the comparison is not strictly controlled because
the backbone architectures, regularization methods, training
procedures, and episodic configurations differ. In particular,
Lee et al. use 5-Way meta-training and evaluation for their
ResNet-12 ProtoNet experiments, whereas the Sum12 exper-
iments follow the higher-way training protocol used in the
original Prototypical Networks study.
Stronger results are reported when ResNet-12 is com-
bined with alternative representation-learning and classi-
fication procedures. Tian et al. [45] obtain 62.02% and
79.64% with RFS-simple and 64.82% and 82.14% with RFS-
distill in the 1-Shot and 5-Shot settings, respectively. For
WRN-based models, Gidaris et al. [40] report accuracies
of 55.85% and 68.72% using Prototypical Networks with
a WRN-28-10 backbone. Sum12 is numerically 3.04 per-
centage points lower in the 1-Shot setting and 0.73 percent-
age points higher in the 5-Shot setting than this particu-
lar ProtoNet–WRN implementation. However, the stronger
cosine-classifier model with auxiliary rotation prediction
achieves 62.93% and 79.87%, remaining above Sum12 in
both settings.
10
VOLUME 11, 2023

## [第 11 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
B. FEW-SHOT LEARNING ABLATIONS
Having established the performance of the Sum12 Multi-
Scale Branching Encoder on the four baseline datasets de-
scribed above, we now consider several ablations and varia-
tions of the architecture.
1) Crop and Fusion Strategies
First, as mentioned when discussing the complexity of the
miniImageNet dataset, the center-crop, collapse-type, and av-
eraging operations used in the initial Sum12 implementation
discard border information from branches with smaller ker-
nels. To determine whether alternative crop or fusion methods
were more effective than the initial approach, we conducted
several experiments. These experiments were divided into
two categories: testing several crop strategies with a fixed
fusion method, namely averaging, and testing several fusion
strategies with a fixed crop method.
Although [1] already established the advantage of Eu-
clidean distance, we also performed a cross-verification
between Euclidean and cosine distances during the crop-
strategy tests, as shown in Table 18 in Appendix C. This
verification was conducted on the Omniglot data set because
the crop strategy had changed. The results indicated that
the Euclidean distance consistently outperformed the cosine
distance, regardless of the crop strategy, by a large margin,
sometimes around 20%. Given these results, we did not con-
tinue testing with cosine distance in the remaining ablations.
We tested the fusion strategies on Omniglot and CIFAR-
FS, and the results are reported in Table 20 and Table 21 in
Appendix C, respectively. We compared the original uniform
averaging across branches with scalar per-branch weights,
SE-like gating, weighted averaging, concatenation followed
by a 1×1 convolution, an attention mechanism, and a simple
1 × 1 convolution.
A cross-verification of these two tables indicates that SE-
like gating is the strongest fusion strategy in most cases. It
ranks first or tied on seven of the 16 total Omniglot configu-
rations, as shown in Table 20, and in all one-shot and five-shot
scenarios on CIFAR-FS, as shown in Table 21.
2) Dilated Convolution Analysis
Another possible modification is to replace the 6 × 6 and 9 ×
9 convolutions with dilated convolutions and to compare the
two approaches in terms of classification accuracy, FLOPs,
and model size.
Table 7 and Table 8 present the accuracy comparison be-
tween the standard Sum12 encoder, which uses 6 × 6 and
9 × 9 convolutions, and the Sum12 variant based on dilated
convolutions. The relative accuracy of the two variants is
configuration-dependent rather than uniformly favoring ei-
ther architecture. On Omniglot, the standard Sum12 encoder
achieves higher accuracy in 13 of the 16 reported training–
evaluation combinations, with a mean accuracy of approx-
imately 97.59% across all configurations compared with
97.41% for the dilated variant. On CIFAR-FS, the standard
encoder achieves higher accuracy in 12 of the 16 training–
evaluation combinations and attains a mean accuracy of ap-
proximately 61.39%, compared with 60.97% for the dilated
variant. Under the 5-Way 5-Shot training configuration, the
dilated variant performs better in three of the four evaluation
settings, whereas the standard Sum12 encoder performs better
under 20-Way 1-Shot evaluation, achieving 35.20% com-
pared with 34.85%. In this training regime, the largest gains
of the dilated model are 1.14 and 1.22 percentage points under
5-Way 5-Shot and 20-Way 5-Shot evaluation, respectively.
However, the dilated version is substantially lighter in
terms of model size, requiring approximately a disk size of
38.5% of the original Sum12 encoder. The corresponding
FLOPs and parameter counts are shown in Table 6. As ex-
pected, these architecture-level values are invariant to the
episodic configuration, namely the N-way and K-shot set-
tings. Therefore, using dilated convolutions substantially re-
duces the computational and parameter requirements, while
producing configuration-dependent changes in classification
accuracy rather than a consistent loss in performance.
3) Varying Sum of Encoder Branches
The initial concept of branching the encoder after the first two
convolutions into parallel paths, with kernel sizes summing to
a fixed constant, was motivated by the hypothesis that the total
receptive-field budget significantly influences representation
quality. To test this hypothesis, the target sum was varied from
3 to 18, and the resulting architectures were evaluated under
identical few-shot learning settings. The results are listed in
Table 22.
The reason why Sum12 remains the main architecture
proposed in this paper, although Sum15 and Sum18 yield
better results in the majority of cases, is explained as follows.
Consider Figure 3 and Figure 4, which show the relationship
between accuracy and GFLOPs, and between serialized en-
coder size and accuracy, respectively, for all the architectures
from Sum3 to Sum18 included in this ablation.
It can be seen from the graphs that the amount by which
accuracy increases generally becomes smaller as we move
from one encoder to the next. Thus, the accuracy increase
from Sum3 to Sum6 is greater than the increase from Sum6
to Sum9, and so on. At the same time, the resources against
which accuracy is compared, namely GFLOPs and the serial-
ized size of the saved model, continue to increase with each
successive architecture. This behavior is particularly visible
in the transitions from Sum12 to Sum15 and from Sum15 to
Sum18.
In order to quantify the trade-off between the accuracy
results reported in Table 22 and architectural complexity, we
selected the two resources considered above, GFLOPs and
serialized encoder size, and calculated the marginal increase
in resource consumption per percentage-point increase in
accuracy between each pair of consecutive architectures. Let
s1 = 3, s2 = 6, s3 = 9, s4 = 12, s5 = 15, and s6 = 18
denote the ordered target sums. Let Asj denote the accuracy of
architecture Sumsj, and let Rsj denote its resource consump-
VOLUME 11, 2023
11

## [第 12 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 6. Encoder FLOPs and parameter counts for the standard and dilated Sum12 variants, computed using the actual experimental input
dimensions.
Encoder Variant
FLOPs
Parameters
Sum12 Encoder (Omniglot)
113,480,704
1,884,672
Sum12 Encoder (CIFAR-FS)
146,726,272
1,885,824
Sum12 Dilated (Omniglot)
42,241,920
740,544
Sum12 Dilated (CIFAR-FS)
56,352,768
741,696
TABLE 7. Omniglot average classification accuracy (%) of the standard Sum12 encoder versus Sum12 with dilated convolutions.
Trained at
Encoder
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
Sum12
97.53
99.31
93.01
97.94
5W-1S
Sum12 Dilated
97.25
99.26
92.75
97.56
5W-5S
Sum12
97.14
99.53
92.13
98.14
5W-5S
Sum12 Dilated
96.91
99.29
91.55
98.00
20W-1S
Sum12
98.83
99.67
96.46
99.07
20W-1S
Sum12 Dilated
98.61
99.72
96.15
98.95
20W-5S
Sum12
98.36
99.73
95.56
99.04
20W-5S
Sum12 Dilated
98.45
99.72
95.36
99.08
TABLE 8. CIFAR-FS classification accuracy (%) of the standard Sum12 encoder versus Sum12 with dilated convolutions.
Trained at
Encoder
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
Sum12
62.82 ± 0.75
77.46 ± 0.57
35.42 ± 0.34
53.18 ± 0.30
5W-1S
Sum12 Dilated
62.52 ± 0.76
76.84 ± 0.56
34.28 ± 0.32
51.68 ± 0.30
5W-5S
Sum12
62.25 ± 0.70
80.20 ± 0.53
35.20 ± 0.31
57.47 ± 0.29
5W-5S
Sum12 Dilated
62.49 ± 0.74
81.34 ± 0.50
34.85 ± 0.33
58.69 ± 0.30
20W-1S
Sum12
71.93 ± 0.77
84.36 ± 0.47
45.81 ± 0.38
63.41 ± 0.32
20W-1S
Sum12 Dilated
71.28 ± 0.78
83.16 ± 0.50
44.74 ± 0.38
62.39 ± 0.33
20W-5S
Sum12
64.43 ± 0.74
84.05 ± 0.45
39.59 ± 0.38
64.73 ± 0.31
20W-5S
Sum12 Dilated
64.19 ± 0.76
84.34 ± 0.48
38.10 ± 0.35
64.61 ± 0.29
TABLE 9. Normalized marginal file-size and GFLOPs cost ratios for the Sum variations, expressed as multiples of the Sum3-to-Sum6 transition
baseline.
Architecture
5W-1S
File size
5W-1S
GFLOPs
5W-5S
File size
5W-5S
GFLOPs
20W-1S
File size
20W-1S
GFLOPs
20W-5S
File size
20W-5S
GFLOPs
Sum6
1.0×
1.0×
1.0×
1.0×
1.0×
1.0×
1.0×
1.0×
Sum9
6.2×
5.5×
7.1×
6.3×
6.7×
6.0×
19.4×
17.3×
Sum12
22.2×
21.5×
22.6×
21.9×
15.8×
15.3×
50.2×
48.7×
Sum15
-372.4×
-368.9×
-1077.4×
-1067.2×
115.9×
114.8×
102.3×
101.3×
Sum18
-2598.2×
-2593.5×
307.9×
307.4×
204.3×
204.0×
391.6×
390.9×
tion, where R represents either GFLOPs or serialized encoder
size. Being the transition of the first pair in the considered
architectures, the Sum3-to-Sum6 transition was used as the
reference marginal cost:
C(R)
ref = Rs2 −Rs1
As2 −As1
= R6 −R3
A6 −A3
(3)
We then used this reference value to normalize the same
relationship for each pair of consecutive architectures, ac-
cording to:
eC(R)
j
=
Rsj −Rsj−1
Asj −Asj−1
C(R)
ref
,
j ∈{3, 4, 5, 6}
(4)
This choice does not imply that the Sum3-to-Sum6 step
has any privileged theoretical status, but it does provide a
fixed baseline for comparing later transitions. The normal-
ized marginal cost ratios are defined only when the accuracy
differences in both the reference transition and the evaluated
transition are nonzero.
In both resource measures, the magnitudes of the normal-
ized marginal cost ratios generally become larger for the
Sum15 and Sum18 architectures, indicating diminishing or
occasionally negative accuracy gains despite increased re-
source consumption. When the accuracy difference between
consecutive architectures approaches zero, this ratio can be-
come very large; therefore, the normalized values should
be interpreted as a descriptive indicator of diminishing re-
turns rather than as a standalone criterion for architectural
selection. In cases where the accuracy change is negative,
indicating that the larger architecture achieves lower accuracy
than the preceding one, the absolute value of the ratio reflects
the magnitude of this unfavorable resource-to-accuracy trade-
off. As shown in Table 9, the normalized ratios beyond Sum12
can become substantially larger than the reference transition,
although Sum15 and Sum18 still provide meaningful accu-
racy improvements in some configurations.
Accordingly, Sum12 is selected as the main architecture
based on two practical criteria. First, it is the smallest evalu-
ated variant at which the Accuracy–GFLOPs and Accuracy–
12
VOLUME 11, 2023

## [第 13 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
GFLOPs per 32×32 image
20
30
40
50
60
70
80
Accuracy (%)
Sum3
Sum6
Sum9
Sum12
Sum15
Sum18
Accuracy / GFLOPs
Episodic configuration
5-way 1-shot
5-way 5-shot
20-way 1-shot
20-way 5-shot
FIGURE 3. Accuracy versus GFLOPs for the Sum-variation architectures.
20
30
40
50
60
70
80
Accuracy (%)
0
5
10
15
20
25
30
35
Serialized encoder state_dict size (MiB)
Sum3
Sum6
Sum9
Sum12
Sum15
Sum18
File Size (MiB) / Accuracy
Episodic configuration
5-way 1-shot
5-way 5-shot
20-way 1-shot
20-way 5-shot
FIGURE 4. Serialized encoder size versus accuracy for the Sum-variation
architectures.
Model-Size curves begin to exhibit diminishing returns. Sec-
ond, the embedded study in Section V-D shows that even the
compressed Sum12 variant lies close to the practical resource
limit of the investigated STM32 configuration.
4) Branch Count and Composition Ablation
Because the Sum12 encoder is constructed by combining
all seven possible configurations of kernel sizes drawn from
{3, 6, 9} whose sum equals 12, it is necessary to assess the
contribution of each branch to the overall performance. To
this end, we adopted a two-step evaluation strategy.
First, we evaluated the effectiveness of each branch by
treating it as a standalone encoder and comparing its per-
formance against the average accuracy of the corresponding
configuration. CIFAR-FS was selected for this analysis be-
cause it is a more challenging dataset and therefore exhibits
more pronounced performance differences. The results are
reported in Table 23 in Appendix C, where branches with
contributions below the average are highlighted in italics.
Based on this analysis, we constructed two modified Sum12
variants: Sum12 Reduced, in which the less effective branches
were removed, and Sum12 Duplicated, in which duplicates of
the more effective branches replaced them.
In the second step, both variants were evaluated using
Omniglot and CIFAR-FS. The Omniglot results are reported
in Table 10, whereas the CIFAR-FS results are reported in
Table 11. In Omniglot, the results were mixed, and the per-
formance differences between the standard Sum12 encoder,
Sum12 Reduced, and Sum12 Duplicated remained marginal.
However, on CIFAR-FS, the performance variations across
architectures and training configurations were more pro-
nounced. Overall, the best results were achieved by the stan-
dard Sum12 encoder trained in the 20-Way 1-Shot setting
when evaluated on the 5-Way K-Shot tasks. At the same
time, Sum12 Duplicated yielded the highest accuracy for both
20-Way 1-Shot and 20-Way 5-Shot evaluations when trained
under the corresponding configurations.
5) Comparison with the Inception Module
Table 16 and Figure 7 show that, on Omniglot, both encoders
reach saturation quickly, resulting in only small performance
differences. By contrast, Table 3 shows that the 20-way setups
on FC100 remain far from saturation. Based on these observa-
tions, we selected CIFAR-FS as the most suitable dataset for
evaluating architectural variants and comparing them with the
Inception module.
As mentioned in Section III, one of the distinctions be-
tween the Inception Module and the Sum12 Multi-Scale
Branching encoder is the inclusion of pooling operations. The
Inception Module dedicates an entire branch to max pooling,
whose output is later concatenated with the outputs of the con-
volutional branches. By contrast, the Sum12 Encoder relies
exclusively on the representational power of its convolutional
blocks.
To rigorously assess the effectiveness of both architectures,
we evaluated not only their standard forms but also two addi-
tional variants: an Inception Module without a pooling branch
and a modified Sum12 Encoder that integrates pooling. This
way the effect of an added pooling branch over the base
encoder can be observed more clearly. To align max pooling
with the design philosophy of the Sum12 architecture, we
defined a Pooling Block as a sequence comprising a max-
pooling layer followed by an n×n convolution, batch normal-
ization, and ReLU activation, as illustrated in Figure 5. This
Pooling Block was then incorporated as an additional parallel
branch along the existing convolutional paths, as shown in
Figure 6.
The results of these comparisons are listed in Table 19.
As in the previous experiments, the models were trained
on both 5-Way and 20-Way setups with 1-Shot and 5-Shot
configurations, and each trained model was subsequently
evaluated across all these scenarios. In all cases, using either
the Inception Module or the Sum12 Encoder yielded a clear
improvement in accuracy over the baseline Prototypical Net-
works.
VOLUME 11, 2023
13

## [第 14 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 10. Comparison of Sum12 variants on Omniglot. Classification accuracy (%).
Trained at
Encoder
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
Sum12
97.72 ± 0.26
99.26 ± 0.13
93.38 ± 0.22
97.77 ± 0.13
5W-1S
Sum12 Reduced
97.72 ± 0.26
99.43 ± 0.11
93.32 ± 0.22
98.15 ± 0.10
5W-1S
Sum12 Duplicated
97.67 ± 0.27
99.34 ± 0.14
93.79 ± 0.22
98.09 ± 0.12
5W-5S
Sum12
97.34 ± 0.27
99.44 ± 0.10
92.29 ± 0.23
98.27 ± 0.09
5W-5S
Sum12 Reduced
96.51 ± 0.30
99.21 ± 0.12
91.15 ± 0.24
97.53 ± 0.12
5W-5S
Sum12 Duplicated
96.94 ± 0.30
99.37 ± 0.11
91.84 ± 0.23
97.98 ± 0.10
20W-1S
Sum12
98.94 ± 0.19
99.78 ± 0.07
96.48 ± 0.17
99.14 ± 0.07
20W-1S
Sum12 Reduced
98.90 ± 0.20
99.70 ± 0.08
96.02 ± 0.18
98.95 ± 0.09
20W-1S
Sum12 Duplicated
98.94 ± 0.19
99.79 ± 0.05
96.45 ± 0.17
99.07 ± 0.08
20W-5S
Sum12
98.37 ± 0.23
99.69 ± 0.09
95.11 ± 0.20
98.94 ± 0.08
20W-5S
Sum12 Reduced
98.56 ± 0.19
99.71 ± 0.09
95.31 ± 0.19
98.86 ± 0.08
20W-5S
Sum12 Duplicated
98.46 ± 0.21
99.74 ± 0.08
95.25 ± 0.19
99.07 ± 0.07
TABLE 11. Comparison of Sum12 variants on CIFAR-FS. Classification accuracy (%).
Trained at
Encoder
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
Sum12
62.82 ± 0.75
77.46 ± 0.57
35.42 ± 0.34
53.18 ± 0.30
5W-1S
Sum12 Reduced
61.59 ± 0.78
76.32 ± 0.57
33.75 ± 0.31
51.39 ± 0.30
5W-1S
Sum12 Duplicated
63.22 ± 0.75
77.72 ± 0.57
35.76 ± 0.34
53.64 ± 0.30
5W-5S
Sum12
62.25 ± 0.70
80.20 ± 0.53
35.20 ± 0.31
57.47 ± 0.29
5W-5S
Sum12 Reduced
63.25 ± 0.74
81.50 ± 0.50
35.81 ± 0.33
58.91 ± 0.29
5W-5S
Sum12 Duplicated
65.13 ± 0.72
82.38 ± 0.49
37.99 ± 0.33
61.01 ± 0.29
20W-1S
Sum12
71.93 ± 0.77
84.36 ± 0.47
45.81 ± 0.38
63.41 ± 0.32
20W-1S
Sum12 Reduced
70.07 ± 0.78
82.28 ± 0.51
43.47 ± 0.38
61.18 ± 0.32
20W-1S
Sum12 Duplicated
71.89 ± 0.72
84.11 ± 0.48
46.16 ± 0.38
64.21 ± 0.33
20W-5S
Sum12
64.43 ± 0.74
84.05 ± 0.45
39.59 ± 0.38
64.73 ± 0.31
20W-5S
Sum12 Reduced
61.99 ± 0.73
83.10 ± 0.48
36.53 ± 0.36
62.95 ± 0.30
20W-5S
Sum12 Duplicated
63.99 ± 0.74
83.65 ± 0.46
38.63 ± 0.36
64.75 ± 0.29
FIGURE 5. Pooling branch used in the Sum12 variant with pooling.
According to the reported results, the Sum12 Encoder with
added pooling ranks first in classification accuracy in 7 out of
16 configurations, followed by the Inception Module, which
ranks first in 4 out of 16 configurations, and Inception without
pooling, which ranks first in 3 out of 16 configurations. The
basic Sum12 Encoder ranks first in the remaining 2 config-
urations. When the models are trained and evaluated under
the same n-Way k-Shot configuration, the Sum12 Multi-Scale
Encoder with added pooling slightly outperforms the other
variants, except in the 5-Way 1-Shot case when the opposite
happens.
We do not claim that the Sum12 architecture is absolutely
better than the Inception module. The standard Inception
Module outperforms the basic Sum12 Multi-Scale Encoder in
14 of 16 cells, with two exceptions. The difference between
Sum12 with pooling and the Inception module is narrow in
almost all cases except for when the networks are trained
on the 20-Way 5-Shot configuration and evaluated at the
two 1-Shot scenarios, where the Inception module shows
an advantage of 3.73% and 3.70% for 5-Way and 20-Way,
respectively, over the Sum12 encoder with pooling branch.
C. MEDMNIST 2D
In this section, we report the results achieved by the Sum12
Multi-Scale Branching encoder on the MedMNIST 2D
benchmark and compare them with those of the original
MedMNIST benchmark.
First, BreastMNIST is discussed separately because it ex-
hibited a behavioral pattern during training that was not ob-
served in the other MedMNIST 2D datasets. As shown in
Table 12, BreastMNIST exhibited high variance in the test re-
sults. Across the experiments conducted in this study, includ-
ing the FSL experiments on Omniglot, FC100, and CIFAR-
FS, as well as the non-FSL experiments on MedMNIST
2D, this phenomenon was observed only for BreastMNIST.
One possible explanation is the limited number of examples
available in the dataset.
Another factor that may contribute to this high variance
is the class imbalance of BreastMNIST. As reported in [27],
BreastMNIST is derived from the BUSI dataset introduced in
[36] and consists of 780 breast ultrasound images. According
to the corrected class counts reported in [37], the dataset
contains 133 normal, 437 benign, and 210 malignant images.
In BreastMNIST, the normal and benign categories are com-
bined into a single non-malignant class, resulting in 570 non-
malignant images and 210 malignant images. The resulting
14
VOLUME 11, 2023

## [第 15 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
FIGURE 6. Sum12 encoder with an additional pooling branch.
binary classification dataset is divided into 546 training, 78
validation, and 156 test samples [27].
The combination of the limited dataset size and the under-
representation of the malignant class may increase sensitivity
to initialization and sampling, thereby contributing to the
observed variation across runs.
For BreastMNIST, training was performed only at a reso-
lution of 28×28, and the reported results were obtained from
50 independent runs. The mean AUC was 0.8955 ± 0.0209,
with an observed range of 0.8746–0.9164, whereas the mean
ACC was
0.8199 ± 0.0882, with an observed range of
0.7317–0.9081.
We now discuss the performance of the Sum12 Branch-
ing Encoder on the remaining datasets of the MedMNIST
2D benchmark. Because encoder performance is evaluated
here in non-FSL scenarios, and because the authors of [27]
reported ResNet-18 and ResNet-50 performance separately
for 28×28 and 224×224 resolutions, we follow the same
convention. The full numerical values of the experiments are
listed in Table 24 of Appendix D.
The results show that the Sum12 Multi-Scale encoder per-
forms competitively relative to benchmark methods. In terms
of classification accuracy (ACC), the encoder ranked first
on three datasets and second on three datasets when trained
with 28×28 images, and first on four datasets and second
on three datasets when trained with 224×224 images. The
first- and second-place rankings for both AUC and ACC are
summarized in Table 13. With respect to ACC, the Sum12
Multi-Scale Encoder at 224×224 performs better than any
of the benchmark methods, ranking first on four datasets.
Even at 28×28, it compares favorably with Google AutoML
Vision: both rank first on three datasets, and both rank second
on three datasets.
In terms of the area under the curve (AUC), Google Au-
toML Vision achieved the strongest overall performance,
ranking first on four datasets, as summarized in Table 13. The
two Sum12 Multi-Scale variants closely follow this trend: the
224×224 configuration ranks first on three datasets, while the
28×28 configuration ranks first on two datasets. Both config-
urations outperform all the remaining benchmark methods,
which rank first on at most one dataset or none. Table 14 fur-
ther reflects this competitive behavior in the average perfor-
mance results, where the Sum12 Multi-Scale model trained at
224×224 achieved an average AUC of 91.9%, while Google
AutoML Vision achieved the highest average AUC of 92.7%.
These results indicate that, although Google AutoML Vision
attained the highest peak AUC performance across datasets,
the proposed Sum12 Multi-Scale Encoder remained consis-
tently competitive and offered a favorable balance between
top-ranked results and strong average performance.
D. STM32 DEPLOYMENT
Encoders trained under a standard training regime on MedM-
NIST 2D also retain their lightweight nature, with a model
size of approximately 7,660 kB, only slightly larger than the
7,426 kB models trained on Omniglot. The small model size
of these networks, together with the fact that they were built
almost exclusively from convolutional and simple matrix op-
erations, prompted us to test their deployment on microcon-
trollers.
VOLUME 11, 2023
15

## [第 16 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 12. Performance comparison on BreastMNIST in terms of AUC
and accuracy (ACC). Results for the Sum12 Multi-Scale Encoder are
reported as mean ± standard deviation, with the observed range over
50 independent runs in brackets.
Model
AUC
ACC
ResNet-18 (28)
0.901
0.863
ResNet-18 (224)
0.891
0.833
ResNet-50 (28)
0.857
0.812
ResNet-50 (224)
0.866
0.842
Auto-sklearn
0.836
0.803
AutoKeras
0.871
0.831
Google AutoML Vision
0.919
0.861
Sum12 Multi-Scale Encoder
0.8955 ± 0.0209
[0.8746–0.9164]
0.8199 ± 0.0882
[0.7317–0.9081]
TABLE 13. Ranking summary across MedMNIST v2 datasets. Counts
reflect how many times each model ranked first or second across AUC
and ACC. Ties are counted for each corresponding rank. Full per-dataset
results appear in Table 24 in Appendix D.
Model
AUC 1st
AUC 2nd
ACC 1st
ACC 2nd
ResNet-18 (28)
0
3
1
1
ResNet-18 (224)
1
5
1
3
ResNet-50 (28)
1
1
0
3
ResNet-50 (224)
1
2
1
1
Auto-sklearn
0
0
0
0
AutoKeras
1
1
2
0
Google AutoML Vision
4
2
3
3
Sum12 Multi-Scale (28)
2
5
3
3
Sum12 Multi-Scale (224)
3
2
4
3
The model was converted from .pth format to .onnx
format and imported into the STM32 AI Studio and the
STM32CubeIDE with the aim of deploying it on an STM32
microcontroller board. The IDE recognized the trained
model, as shown in Figure 10 in Appendix E, which presents
the graph produced by the STM32CubeIDE during successful
model recognition. The model was still too large for de-
ployment on boards relying only on the internal memory of
the STM32H753ZI MCU, such as the STM32 NUCLEO-
H753ZI, which provides 2 MB of embedded flash memory
and 1 MB of RAM.
Since the dilated Sum12 variant is substantially lighter
and, when trained under the 5-Way 5-Shot configuration,
outperforms the standard Sum12 encoder in three out of
four evaluation settings reported in Table 8, we selected this
variant for deployment on the STM32 NUCLEO-H753ZI
microcontroller board . Although the .onnx model has a size
TABLE 14. Average performance across all MedMNIST v2 datasets in
terms of AUC and ACC. Full per-dataset results are reported in Table 24
in Appendix D.
Method
Average AUC
Average ACC
ResNet-18 (28) [27]
0.922
0.819
ResNet-18 (224) [27]
0.925
0.822
ResNet-50 (28) [27]
0.920
0.816
ResNet-50 (224) [27]
0.923
0.821
Auto-sklearn [27]
0.878
0.722
AutoKeras [27]
0.917
0.813
Google AutoML Vision [27]
0.927
0.809
Sum12 Multi-Scale (28)
0.923
0.832
Sum12 Multi-Scale (224)
0.919
0.834
TABLE 15. Embedding preservation comparison for the partially
quantized and fully INT8-quantized Sum12 Multi-Scale Encoder with
Dilated Convolutions
Metric
Partial INT8
Full INT8
Mean cosine similarity
0.9999795
0.9999188
Minimum cosine similarity
0.9999675
0.9998547
Mean absolute error
0.001894
0.003835
Largest observed error
0.01704
0.03707
of 2,904 kB, the STM32 AI Studio evaluated a flash-memory
usage of 2,892 kB for weights and a RAM usage of 270 kB
for activations.
STM32 AI Studio identified the convolutional weight ar-
rays as the principal memory consumers. Therefore, we ini-
tially applied partial INT8 quantization to these components
while retaining FP32 precision elsewhere. Other quantiza-
tions such as 16-bit Floating Point (FP16) are not supported
by the STM Software.
This quantization reduced the on-disk model size to
1,642 kB, which the STM32 AI Studio estimated as requiring
2,028 kB of flash memory and 278 kB of RAM, as shown in
Figure 11a of Appendix E. Although this variant with partial
quantization was validated successfully on the host computer,
it was not possible to deploy it on the target board. The IDE
log reported the error region ‘FLASH’ overflowed by 143,612
bytes, as the hardware usage did not include the additional
code and data required by the firmware.
Consequently, we applied full INT8 quantization, which
reduced the on-disk size of the .onnx model to 799 kB. The
resulting model was successfully deployed on the NUCLEO-
H753ZI board and validated using 100 CIFAR-FS images
converted to .npy format for compatibility with STM32 AI
Studio. The hardware usage of this deployment on the target
board is shown in Figure 11b of Appendix E.
The original FP32 model, the partially quantized model,
and the fully INT8-quantized .onnx model were also evalu-
ated in the native Python environment. Their accuracies fell
within the range reported in Table 8 when both training and
evaluation used the 5-Way 5-Shot regime. Both the mean
and minimum cosine similarities of the partially and fully
INT8-quantized models were approximately 99.99% relative
to the original FP32 model, with largest observed errors of
1.7% and 3.7%, respectively, as shown in Table 15. The
validation of the C implementation generated by the STM32
AI Studio on the target board produced a substantially lower
cosine similarity of approximately 35.2% and a mean abso-
lute error of approximately 28.2%. Because this validation
was performed automatically by the IDE, it did not report
classification accuracy.
These results show that full INT8 quantization enables the
dilated Sum12 model to fit within the memory budget of the
target microcontroller. However, the low cosine similarity and
high error observed on the target indicate that the generated
embedded implementation has not yet been functionally val-
idated for few-shot classification.
16
VOLUME 11, 2023

## [第 17 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
VI. CONCLUSIONS AND FUTURE WORK
Overall, this paper presents a novel architecture that performs
well relative to other backbone architectures in both standard
supervised learning scenarios and Few-Shot Learning (FSL)
settings, where it serves as an encoder for prototype compu-
tation.
The proposed architecture was evaluated on 16 datasets
across both few-shot and conventional supervised learning
settings. In the controlled FSL comparisons, it generally per-
formed better than the vanilla ProtoNet encoder, making it
well-suited for prototype learning. Furthermore, it achieved
a performance comparable to that of existing methods on
Omniglot and can be extended to compete favorably with
the Inception module in selected FSL configurations. We
also demonstrated that, in 5-way 1-shot and 5-way 5-shot
scenarios, the Sum12 Multi-Scale encoder increases the per-
formance of Prototypical Networks on FC100 into the lower
bound of the accuracy range reported by established FSL
methods. Based on the results obtained on Omniglot, CIFAR-
FS, and FC100, future work may investigate how this encoder,
or derived architectures, can be adapted to unsupervised
learning scenarios or combined with more advanced methods
such as CLIP [34].
Within the MedMNIST 2D collection of 12 medical
datasets, the Sum12 Multi-Scale encoder, evaluated at 224 ×
224 resolution, achieved higher accuracy across more datasets
than the benchmark models. This behavior suggests that the
proposed encoder maintains stable classification performance
across heterogeneous medical imaging tasks with varying
modalities and anatomical targets. Among the phenomena
observed in the MedMNIST 2D investigation, the high vari-
ance and apparent instability of the BreastMNIST dataset,
which is composed of breast ultrasound images, highlight
the limitations of the current training regimes on small and
imbalanced medical datasets, suggesting a promising direc-
tion for future work aimed at improving the applicability of
few-shot learning methods to breast ultrasound and mammog-
raphy imaging. A further research direction emerging from
the MedMNIST 2D results is the exploration of 3D-capable
Multi-Scale branching encoders, particularly for volumetric
medical imaging data.
Although the Sum12 Multi-Scale Branching Encoder per-
forms competitively against methods based on basic Pro-
toNet, Matching Networks, Relation Networks, and Meta-
Learner LSTM, it remains behind deeper architectures such
as ResNet-12 and WRN-28-10, particularly when those back-
bones are combined with state-of-the-art methods.
Furthermore, the network is relatively lightweight com-
pared with many standard convolutional backbones, and its
size was reduced further by replacing standard convolutions
with dilated convolutions and applying partial or full quanti-
zation. Among these variants, the fully INT8-quantized di-
lated model fit within the memory budget of the STM32
NUCLEO-H753ZI board. However, the low cosine similar-
ity and high mean absolute error observed for the gener-
ated on-target implementation indicate that it has not yet
been functionally validated for few-shot classification. Future
work should determine why the embeddings produced by
the STM32-generated C implementation differ from those
produced by the ONNX model in Python and should imple-
ment an embedded few-shot evaluation pipeline tailored to
the Sum12 encoder.
Another direction for future work is the evaluation of the
Sum12 encoder through repeated independent training runs
and formal statistical significance analysis. Formal statistical
significance testing was not performed in the present study
and therefore remains explicitly outside the scope of the cur-
rent experimental evaluation. In future few-shot learning ex-
periments, the competing encoders can be evaluated on iden-
tical sets of sampled episodes to enable paired comparisons
and more reliable uncertainty estimation, as recommended
by [46]. Furthermore, non-parametric procedures can also be
considered [47]. Likewise, t-distributed Stochastic Neighbor
Embedding (t-SNE) [48] and Uniform Manifold Approxima-
tion and Projection (UMAP) [49] were not performed in the
present study and remain directions for future work. These
methods can be used to examine the feature representations
learned by the baseline and proposed encoders and may pro-
vide further qualitative insight into intra-class compactness
and inter-class separation for previously unseen categories.
VOLUME 11, 2023
17

## [第 18 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
APPENDIX A EXTENDED OMNIGLOT RESULTS
TABLE 16. Comparison of ProtoNet and Sum12 Multi-Scale encoders across training episodes on the Omniglot dataset. Each row corresponds to a
specific training configuration, and evaluation results are reported for 5-Way and 20-Way tasks with both 1-Shot and 5-Shot support sets.
N.eps
Trained at
5W-1S
5W-5S
20W-1S
20W-5S
ProtoNet
Sum12
ProtoNet
Sum12
ProtoNet
Sum12
ProtoNet
Sum12
2k
5W-1S
93.14
94.73
97.69
98.51
82.06
85.92
93.11
95.64
2k
20W-1S
96.68
98.31
98.96
99.57
91.54
94.47
97.02
98.44
2k
60W-1S
97.48
98.54
99.31
99.70
93.65
95.35
98.00
98.69
2k
5W-5S
92.73
93.01
98.17
98.26
81.01
83.79
93.74
95.31
2k
20W-5S
96.19
97.35
99.06
99.37
90.14
91.92
97.25
98.02
2k
60W-5S
96.96
97.55
99.37
99.57
92.02
93.67
97.73
98.62
4k
5W-1S
95.32
96.83
98.45
99.21
86.64
90.70
95.51
97.37
4k
20W-1S
97.73
98.49
99.29
99.70
93.44
94.87
97.80
98.66
4k
60W-1S
98.29
98.86
99.52
99.78
94.61
96.15
98.44
99.03
4k
5W-5S
94.75
95.26
98.72
99.09
84.71
87.66
95.76
97.03
4k
20W-5S
97.15
97.87
99.32
99.58
91.58
93.75
97.82
98.72
4k
60W-5S
97.86
98.18
99.64
99.72
93.08
94.71
98.36
98.89
6k
5W-1S
96.00
97.08
98.80
99.24
88.84
91.73
96.15
97.69
6k
20W-1S
98.05
98.24
99.46
99.52
93.92
94.82
98.13
98.36
6k
60W-1S
98.36
99.02
99.69
99.72
94.96
96.70
98.70
99.18
6k
5W-5S
95.39
95.68
98.88
98.95
87.24
89.37
96.50
97.29
6k
20W-5S
97.83
98.20
99.55
99.69
92.94
94.91
98.41
99.03
6k
60W-5S
97.64
98.42
99.48
99.70
93.43
95.30
98.47
99.06
8k
5W-1S
96.58
97.34
98.93
99.23
90.37
92.59
96.75
97.65
8k
20W-1S
98.23
98.91
99.57
99.78
94.51
96.29
98.43
99.03
8k
60W-1S
98.84
99.12
99.66
99.79
95.21
96.95
98.73
99.22
8k
5W-5S
96.29
96.88
98.93
99.32
89.26
91.88
97.01
97.99
8k
20W-5S
97.40
98.25
99.43
99.71
93.24
95.13
98.19
98.98
8k
60W-5S
97.78
98.64
99.56
99.72
93.53
95.69
98.49
99.14
10k
5W-1S
96.99
97.53
99.05
99.31
90.97
93.01
96.79
97.94
10k
20W-1S
98.31
98.83
99.47
99.67
94.74
96.46
98.39
99.07
10k
60W-1S
98.44
99.19
99.61
99.80
95.23
96.82
98.59
99.11
10k
5W-5S
96.29
97.14
99.14
99.53
89.75
92.13
97.01
98.14
10k
20W-5S
97.41
98.36
99.31
99.73
92.93
95.56
98.04
99.04
10k
60W-5S
97.93
98.57
99.59
99.71
93.76
95.68
98.57
99.20
18
VOLUME 11, 2023

## [第 19 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
FIGURE 7. Gain heatmap comparing the proposed Sum12 Multi-Scale encoder against the standard Prototypical Network encoder. Each cell represents
the percentage gain in accuracy across different training configurations (rows) and test configurations (columns). The color scale indicates relative
improvement, with darker red indicating greater gains. The results highlight that Sum12 achieves the largest improvements under high-way, low-shot
regimes, especially in the 20-way 1-shot configuration.
VOLUME 11, 2023
19

## [第 20 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
APPENDIX B EXTENDED CIFAR-FS RESULTS
TABLE 17. Comparison of ProtoNet and Sum12 Multi-Scale encoders across training episodes on the CIFAR-FS dataset. Each row corresponds to a
specific training configuration, and evaluation results are reported for 5-Way and 20-Way tasks with both 1-Shot and 5-Shot support sets.These
results were obtained from an independently executed training-trajectory experiment and therefore do not correspond to the exact training runs
reported in Table 4.
N.eps
Trained at
5W-1S
5W-5S
20W-1S
20W-5S
ProtoNet
Sum12
ProtoNet
Sum12
ProtoNet
Sum12
ProtoNet
Sum12
2k
5W-1S
44.10
45.71
58.55
61.01
19.93
21.42
32.40
34.56
2k
5W-5S
48.94
51.53
67.86
69.25
23.55
25.51
41.17
44.08
2k
20W-1S
53.50
55.93
69.13
71.99
26.82
29.71
42.26
45.96
2k
20W-5S
56.50
60.89
76.23
79.88
30.13
34.82
51.43
57.03
4k
5W-1S
47.20
52.64
62.85
69.03
22.12
26.44
35.81
42.67
4k
5W-5S
52.45
56.10
71.14
74.06
26.33
29.70
45.02
49.47
4k
20W-1S
58.55
63.66
73.26
77.79
31.12
36.65
48.18
53.94
4k
20W-5S
59.31
65.22
79.57
83.00
32.34
38.79
55.85
63.01
6k
5W-1S
52.58
56.59
68.28
71.93
26.33
29.44
41.87
45.61
6k
5W-5S
55.60
59.84
74.73
77.71
29.34
32.93
49.98
54.52
6k
20W-1S
61.72
68.60
75.78
81.10
33.66
41.62
51.75
59.53
6k
20W-5S
59.30
64.75
79.66
83.64
33.06
38.39
57.05
63.33
8k
5W-1S
54.25
60.35
69.31
75.44
26.62
33.07
43.08
50.21
8k
5W-5S
56.49
63.32
76.16
80.96
30.24
36.05
51.51
58.60
8k
20W-1S
62.15
71.46
77.75
83.49
34.89
44.39
53.00
62.17
8k
20W-5S
59.12
64.24
79.19
84.29
32.64
38.65
57.20
64.59
10k
5W-1S
56.91
62.84
72.10
77.52
28.87
34.86
45.87
52.65
10k
5W-5S
57.03
64.07
77.04
81.72
30.58
37.11
52.58
59.90
10k
20W-1S
62.48
72.28
78.09
83.80
35.48
46.10
53.69
63.71
10k
20W-5S
59.21
65.64
80.23
84.34
33.16
39.28
57.75
65.15
20
VOLUME 11, 2023

## [第 21 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
FIGURE 8. Gain heatmap on CIFAR-FS, stacked by training episodes.
VOLUME 11, 2023
21

## [第 22 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
APPENDIX C SUM12 ABLATIONS
TABLE 18. Crop strategy exploration on Omniglot with Euclidean and cosine distances. Results report classification accuracy (%).
Trained at Crop Type
Euclidean
Cosine
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
crop-collapse
97.60
99.16
92.52
97.38
86.95
92.04
69.05
78.50
5W-1S
zero_pad_max
96.88
98.80
90.76
96.29
85.08
90.70
64.95
74.90
5W-1S
same_w_averaging
97.64
99.18
92.79
97.39
85.05
90.79
65.04
75.03
5W-1S
adaptive
97.44
99.12
92.14
97.11
84.74
90.46
64.25
74.10
5W-5S
crop-collapse
97.25
99.09
91.76
97.08
89.60
94.34
75.29
84.00
5W-5S
zero_pad_max
97.06
99.03
90.82
96.68
88.22
93.28
71.97
81.55
5W-5S
same_w_averaging
97.12
99.00
91.47
96.91
88.16
93.22
71.94
81.25
5W-5S
adaptive
97.03
98.95
91.49
96.80
88.27
93.42
72.53
81.96
20W-1S
crop-collapse
98.89
99.69
96.21
98.86
81.85
89.03
63.93
71.87
20W-1S
zero_pad_max
98.86
99.67
95.98
98.78
85.93
91.23
67.25
75.37
20W-1S
same_w_averaging
98.95
99.68
96.29
98.83
84.73
90.64
65.97
74.18
20W-1S
adaptive
98.94
99.68
96.30
98.85
85.28
90.98
66.65
74.69
20W-5S
crop-collapse
98.67
99.66
95.55
98.75
68.56
78.77
51.57
60.74
20W-5S
zero_pad_max
98.60
99.62
95.18
98.55
76.05
85.04
58.30
67.55
20W-5S
same_w_averaging
98.75
99.67
95.65
98.76
68.11
78.25
51.87
61.02
20W-5S
adaptive
98.79
99.69
95.76
98.82
76.87
85.43
58.55
67.62
TABLE 19. Performance comparison between ProtoNet, Inception, and the Sum12 Multi-Scale Encoder across different training and evaluation
settings.
Trained at
Encoder
5-Way
20-Way
1-Shot
5-Shot
1-Shot
5-Shot
5W-1S
ProtoNet
56.69 ± 0.73
72.02 ± 0.60
29.06 ± 0.29
45.47 ± 0.30
5W-1S
Sum12 Multi-Scale
62.82 ± 0.75
77.46 ± 0.57
35.42 ± 0.34
53.18 ± 0.30
5W-1S
Inception without Pooling
61.97 ± 0.79
75.77 ± 0.60
33.32 ± 0.31
49.81 ± 0.30
5W-1S
Inception Module
63.97 ± 0.80
77.57 ± 0.59
35.14 ± 0.33
51.43 ± 0.31
5W-1S
Sum12 Multi-Scale with Pooling
63.33 ± 0.77
77.87 ± 0.55
35.23 ± 0.32
53.07 ± 0.30
5W-5S
ProtoNet
56.47 ± 0.76
75.03 ± 0.58
30.02 ± 0.32
49.61 ± 0.29
5W-5S
Sum12 Multi-Scale
62.25 ± 0.70
80.20 ± 0.53
35.20 ± 0.31
57.47 ± 0.29
5W-5S
Inception without Pooling
64.79 ± 0.75
80.51 ± 0.54
36.80 ± 0.34
56.64 ± 0.31
5W-5S
Inception Module
65.44 ± 0.74
81.49 ± 0.53
37.93 ± 0.36
57.55 ± 0.30
5W-5S
Sum12 Multi-Scale with Pooling
62.37 ± 0.74
81.65 ± 0.50
36.29 ± 0.33
59.41 ± 0.29
20W-1S
ProtoNet
64.16 ± 0.79
78.39 ± 0.57
36.21 ± 0.33
54.37 ± 0.32
20W-1S
Sum12 Multi-Scale
71.93 ± 0.77
84.36 ± 0.47
45.81 ± 0.38
63.41 ± 0.32
20W-1S
Inception without Pooling
73.61 ± 0.79
84.27 ± 0.50
46.63 ± 0.41
63.98 ± 0.33
20W-1S
Inception Module
72.84 ± 0.78
84.65 ± 0.51
47.39 ± 0.39
64.41 ± 0.32
20W-1S
Sum12 Multi-Scale with Pooling
72.05 ± 0.77
84.67 ± 0.50
47.52 ± 0.39
65.46 ± 0.31
20W-5S
ProtoNet
58.84 ± 0.76
80.42 ± 0.52
32.63 ± 0.34
57.82 ± 0.31
20W-5S
Sum12 Multi-Scale
64.43 ± 0.74
84.05 ± 0.45
39.59 ± 0.38
64.73 ± 0.31
20W-5S
Inception without Pooling
70.11 ± 0.76
85.65 ± 0.45
45.14 ± 0.38
66.25 ± 0.30
20W-5S
Inception Module
70.40 ± 0.72
84.95 ± 0.47
44.59 ± 0.37
65.66 ± 0.30
20W-5S
Sum12 Multi-Scale with Pooling
66.67 ± 0.73
84.79 ± 0.44
40.89 ± 0.36
66.35 ± 0.29
22
VOLUME 11, 2023

## [第 23 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 20. Few-shot classification accuracy (%) on Omniglot under different fusion strategies. Best results per training and evaluation configuration
are highlighted in bold.
Trained at
Fusion Type
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
Uniform Avg across branches
97.80 ± 0.25
99.43 ± 0.12
93.72 ± 0.21
98.03 ± 0.11
5W-1S
Scalar per-branch weights
97.55 ± 0.26
99.37 ± 0.11
92.67 ± 0.23
97.68 ± 0.14
5W-1S
SE-like gating
97.86 ± 0.25
99.33 ± 0.12
93.76 ± 0.22
97.99 ± 0.12
5W-1S
Weighted Average
97.85 ± 0.25
99.41 ± 0.10
93.76 ± 0.21
98.10 ± 0.11
5W-1S
Concat + 1 × 1 conv
97.59 ± 0.25
99.28 ± 0.13
92.69 ± 0.23
97.69 ± 0.13
5W-1S
Attention
97.97 ± 0.24
99.46 ± 0.10
93.79 ± 0.20
98.15 ± 0.11
5W-1S
1 × 1 conv
97.63 ± 0.25
99.31 ± 0.12
92.97 ± 0.22
98.00 ± 0.11
5W-5S
Uniform Avg across branches
97.01 ± 0.30
99.42 ± 0.10
92.42 ± 0.21
98.23 ± 0.09
5W-5S
Scalar per-branch weights
97.09 ± 0.28
99.38 ± 0.10
92.43 ± 0.21
98.10 ± 0.10
5W-5S
SE-like gating
97.64 ± 0.25
99.45 ± 0.11
92.86 ± 0.22
98.23 ± 0.10
5W-5S
Weighted Average
96.80 ± 0.29
99.28 ± 0.12
91.99 ± 0.23
97.80 ± 0.11
5W-5S
Concat + 1 × 1 conv
96.32 ± 0.32
99.25 ± 0.12
91.02 ± 0.24
97.61 ± 0.12
5W-5S
Attention
97.07 ± 0.27
99.32 ± 0.10
92.02 ± 0.23
97.89 ± 0.11
5W-5S
1 × 1 conv
96.92 ± 0.26
99.39 ± 0.08
90.32 ± 0.24
97.77 ± 0.10
20W-1S
Uniform Avg across branches
98.90 ± 0.18
99.78 ± 0.05
96.51 ± 0.17
99.04 ± 0.08
20W-1S
Scalar per-branch weights
99.10 ± 0.15
99.68 ± 0.08
96.42 ± 0.17
98.98 ± 0.08
20W-1S
SE-like gating
98.80 ± 0.20
99.72 ± 0.08
96.34 ± 0.18
99.05 ± 0.08
20W-1S
Weighted Average
98.87 ± 0.20
99.78 ± 0.05
96.17 ± 0.18
98.98 ± 0.09
20W-1S
Concat + 1 × 1 conv
98.71 ± 0.21
99.75 ± 0.07
96.22 ± 0.17
98.93 ± 0.09
20W-1S
Attention
98.96 ± 0.19
99.74 ± 0.06
96.39 ± 0.18
99.09 ± 0.08
20W-1S
1 × 1 conv
98.90 ± 0.18
99.76 ± 0.06
96.21 ± 0.17
99.03 ± 0.07
20W-5S
Uniform Avg across branches
98.62 ± 0.20
99.74 ± 0.06
95.34 ± 0.20
98.95 ± 0.08
20W-5S
Scalar per-branch weights
98.65 ± 0.19
99.73 ± 0.08
95.19 ± 0.19
98.98 ± 0.08
20W-5S
SE-like gating
98.69 ± 0.20
99.73 ± 0.10
95.76 ± 0.18
99.17 ± 0.07
20W-5S
Weighted Average
98.50 ± 0.21
99.78 ± 0.06
95.30 ± 0.19
98.99 ± 0.09
20W-5S
Concat + 1 × 1 conv
98.11 ± 0.25
99.69 ± 0.09
94.67 ± 0.20
98.85 ± 0.09
20W-5S
Attention
98.48 ± 0.20
99.68 ± 0.09
95.50 ± 0.18
98.93 ± 0.08
20W-5S
1 × 1 conv
98.26 ± 0.22
99.74 ± 0.07
94.92 ± 0.19
99.03 ± 0.07
TABLE 21. Few-shot classification accuracy (%) on CIFAR-FS under different fusion strategies. Best results per training and evaluation configuration
are highlighted in bold.
Trained at
Fusion Type
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
Uniform Avg across branches
63.61 ± 0.78
77.77 ± 0.56
35.39 ± 0.33
53.07 ± 0.30
5W-1S
Scalar per-branch weights
62.26 ± 0.76
77.04 ± 0.57
35.13 ± 0.34
52.61 ± 0.30
5W-1S
SE-like gating
65.73 ± 0.73
78.99 ± 0.55
37.49 ± 0.33
55.14 ± 0.30
5W-1S
Weighted Average
63.65 ± 0.78
77.85 ± 0.56
35.38 ± 0.32
53.01 ± 0.31
5W-1S
Concat + 1 × 1 conv
61.01 ± 0.77
75.97 ± 0.57
34.01 ± 0.33
51.52 ± 0.30
5W-1S
Attention
64.29 ± 0.75
78.07 ± 0.55
36.15 ± 0.33
53.78 ± 0.30
5W-1S
1 × 1 conv
60.69 ± 0.77
75.37 ± 0.57
32.98 ± 0.31
50.90 ± 0.30
5W-5S
Uniform Avg across branches
63.80 ± 0.76
81.69 ± 0.51
36.08 ± 0.34
59.16 ± 0.30
5W-5S
Scalar per-branch weights
63.35 ± 0.70
81.46 ± 0.50
36.04 ± 0.32
59.35 ± 0.30
5W-5S
SE-like gating
66.32 ± 0.74
82.67 ± 0.50
38.91 ± 0.33
60.83 ± 0.31
5W-5S
Weighted Average
64.91 ± 0.74
82.07 ± 0.50
37.07 ± 0.35
59.97 ± 0.30
5W-5S
Concat + 1 × 1 conv
63.34 ± 0.73
80.85 ± 0.52
35.82 ± 0.33
58.65 ± 0.29
5W-5S
Attention
65.03 ± 0.72
81.87 ± 0.50
37.51 ± 0.32
59.36 ± 0.30
5W-5S
1 × 1 conv
62.60 ± 0.74
80.78 ± 0.51
35.69 ± 0.34
58.74 ± 0.31
20W-1S
Uniform Avg across branches
71.53 ± 0.77
83.44 ± 0.51
45.32 ± 0.39
62.91 ± 0.32
20W-1S
Scalar per-branch weights
71.48 ± 0.75
83.69 ± 0.49
45.79 ± 0.38
63.47 ± 0.32
20W-1S
SE-like gating
73.75 ± 0.74
84.91 ± 0.49
48.40 ± 0.40
66.37 ± 0.31
20W-1S
Weighted Average
71.77 ± 0.78
83.57 ± 0.50
45.72 ± 0.39
63.42 ± 0.33
20W-1S
Concat + 1 × 1 conv
70.30 ± 0.74
82.84 ± 0.50
44.18 ± 0.38
61.82 ± 0.33
20W-1S
Attention
71.20 ± 0.75
83.06 ± 0.51
45.28 ± 0.37
63.51 ± 0.32
20W-1S
1 × 1 conv
70.76 ± 0.77
82.37 ± 0.52
44.01 ± 0.39
61.80 ± 0.32
20W-5S
Uniform Avg across branches
62.73 ± 0.73
83.53 ± 0.48
37.67 ± 0.36
63.83 ± 0.30
20W-5S
Scalar per-branch weights
64.91 ± 0.74
83.99 ± 0.45
39.16 ± 0.37
64.69 ± 0.30
20W-5S
SE-like gating
66.74 ± 0.76
85.05 ± 0.47
41.84 ± 0.37
66.78 ± 0.28
20W-5S
Weighted Average
64.08 ± 0.76
84.06 ± 0.47
38.21 ± 0.36
64.50 ± 0.29
20W-5S
Concat + 1 × 1 conv
62.56 ± 0.73
82.12 ± 0.49
36.39 ± 0.35
61.40 ± 0.30
20W-5S
Attention
64.10 ± 0.75
84.21 ± 0.48
38.90 ± 0.36
64.70 ± 0.29
20W-5S
1 × 1 conv
62.98 ± 0.74
82.13 ± 0.50
37.27 ± 0.33
61.78 ± 0.31
VOLUME 11, 2023
23

## [第 24 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
TABLE 22. Classification accuracy (%) on CIFAR-FS with different encoder types. Best results per training and evaluation configuration are
highlighted in bold.
Trained at
Encoder Type
5W-1S
5W-5S
20W-1S
20W-5S
5W-1S
Sum3
43.03 ± 0.66
58.10 ± 0.64
18.98 ± 0.23
31.65 ± 0.26
5W-1S
Sum6
54.37 ± 0.74
70.42 ± 0.60
27.74 ± 0.30
44.38 ± 0.29
5W-1S
Sum9
60.27 ± 0.75
75.39 ± 0.56
32.76 ± 0.31
50.25 ± 0.30
5W-1S
Sum12
63.13 ± 0.76
77.61 ± 0.57
35.10 ± 0.33
53.09 ± 0.32
5W-1S
Sum15
62.71 ± 0.78
77.56 ± 0.55
35.85 ± 0.34
53.83 ± 0.31
5W-1S
Sum18
62.58 ± 0.77
77.86 ± 0.54
35.62 ± 0.34
53.14 ± 0.31
5W-5S
Sum3
46.97 ± 0.68
70.17 ± 0.57
23.02 ± 0.27
44.05 ± 0.29
5W-5S
Sum6
55.31 ± 0.76
77.20 ± 0.55
29.45 ± 0.32
52.64 ± 0.30
5W-5S
Sum9
62.40 ± 0.72
80.38 ± 0.54
34.87 ± 0.32
58.16 ± 0.30
5W-5S
Sum12
64.49 ± 0.73
82.12 ± 0.50
37.05 ± 0.33
60.10 ± 0.30
5W-5S
Sum15
65.60 ± 0.71
82.03 ± 0.51
38.08 ± 0.34
60.22 ± 0.30
5W-5S
Sum18
66.35 ± 0.74
82.71 ± 0.49
39.35 ± 0.34
61.49 ± 0.29
20W-1S
Sum3
48.43 ± 0.74
63.89 ± 0.67
22.71 ± 0.26
37.31 ± 0.26
20W-1S
Sum6
62.57 ± 0.78
77.51 ± 0.57
35.40 ± 0.35
52.98 ± 0.31
20W-1S
Sum9
68.02 ± 0.78
82.53 ± 0.50
41.50 ± 0.39
60.26 ± 0.33
20W-1S
Sum12
71.66 ± 0.78
83.84 ± 0.51
45.99 ± 0.38
63.59 ± 0.32
20W-1S
Sum15
72.79 ± 0.79
84.66 ± 0.49
47.50 ± 0.40
64.82 ± 0.32
20W-1S
Sum18
73.57 ± 0.74
85.19 ± 0.47
49.35 ± 0.39
66.30 ± 0.32
20W-5S
Sum3
50.88 ± 0.72
73.63 ± 0.61
25.33 ± 0.29
49.37 ± 0.31
20W-5S
Sum6
60.06 ± 0.78
82.18 ± 0.49
33.80 ± 0.35
60.94 ± 0.31
20W-5S
Sum9
61.96 ± 0.75
83.33 ± 0.48
35.78 ± 0.35
62.85 ± 0.30
20W-5S
Sum12
64.32 ± 0.75
83.67 ± 0.47
38.00 ± 0.35
64.14 ± 0.29
20W-5S
Sum15
66.75 ± 0.75
84.55 ± 0.47
42.23 ± 0.38
65.70 ± 0.30
20W-5S
Sum18
68.52 ± 0.73
84.71 ± 0.45
43.65 ± 0.38
66.58 ± 0.30
TABLE 23. Branch-level analysis on CIFAR-FS. Classification accuracy (%) is reported for each individual branch, with the corresponding average
shown for comparison. Italicized entries indicate branches identified as less effective in the corresponding analysis.
Trained at Branch
5W-1S
AVG
5W-5S
AVG
20W-1S
AVG
20W-5S
AVG
5W-1S
3333
54.29 ± 0.76
53.6
68.56 ± 0.62
69.4
26.79 ± 0.28
26.8
42.25 ± 0.28
43.1
5W-1S
336
54.57 ± 0.76
53.6
70.17 ± 0.59
69.4
27.22 ± 0.28
26.8
43.73 ± 0.28
43.1
5W-1S
363
54.25 ± 0.74
53.6
70.66 ± 0.60
69.4
27.25 ± 0.29
26.8
43.82 ± 0.28
43.1
5W-1S
633
52.52 ± 0.73
53.6
68.10 ± 0.63
69.4
25.69 ± 0.28
26.8
42.01 ± 0.29
43.1
5W-1S
66
53.09 ± 0.73
53.6
68.58 ± 0.62
69.4
26.36 ± 0.28
26.8
42.71 ± 0.27
43.1
5W-1S
93
52.16 ± 0.74
53.6
68.86 ± 0.68
69.4
26.24 ± 0.28
26.8
42.54 ± 0.28
43.1
5W-1S
39
55.11 ± 0.73
53.6
71.59 ± 0.60
69.4
28.29 ± 0.29
26.8
45.19 ± 0.28
43.1
5W-5S
3333
57.42 ± 0.73
56.6
76.61 ± 0.56
76.3
31.19 ± 0.29
30.2
51.56 ± 0.30
51.7
5W-5S
336
57.52 ± 0.73
56.6
77.35 ± 0.53
76.3
31.26 ± 0.28
30.2
52.87 ± 0.31
51.7
5W-5S
363
57.67 ± 0.74
56.6
76.77 ± 0.54
76.3
30.77 ± 0.32
30.2
52.38 ± 0.31
51.7
5W-5S
633
56.17 ± 0.71
56.6
76.35 ± 0.55
76.3
29.89 ± 0.30
30.2
50.99 ± 0.29
51.7
5W-5S
66
55.75 ± 0.71
56.6
75.25 ± 0.53
76.3
29.28 ± 0.30
30.2
51.01 ± 0.30
51.7
5W-5S
93
56.06 ± 0.78
56.6
75.84 ± 0.55
76.3
29.34 ± 0.31
30.2
50.73 ± 0.30
51.7
5W-5S
39
56.65 ± 0.72
56.6
76.95 ± 0.55
76.3
30.09 ± 0.30
30.2
52.33 ± 0.31
51.7
20W-1S
3333
63.29 ± 0.79
61.7
76.75 ± 0.58
76.3
35.35 ± 0.35
34.1
51.96 ± 0.30
51.7
20W-1S
336
61.47 ± 0.79
61.7
77.20 ± 0.56
76.3
34.10 ± 0.34
34.1
52.24 ± 0.30
51.7
20W-1S
363
62.64 ± 0.79
61.7
76.32 ± 0.58
76.3
34.51 ± 0.33
34.1
52.03 ± 0.31
51.7
20W-1S
633
61.99 ± 0.76
61.7
76.27 ± 0.56
76.3
34.69 ± 0.34
34.1
51.54 ± 0.31
51.7
20W-1S
66
60.15 ± 0.78
61.7
75.14 ± 0.58
76.3
32.48 ± 0.32
34.1
50.39 ± 0.30
51.7
20W-1S
93
59.92 ± 0.76
61.7
75.78 ± 0.57
76.3
33.22 ± 0.32
34.1
51.22 ± 0.31
51.7
20W-1S
39
62.95 ± 0.78
61.7
77.08 ± 0.56
76.3
34.52 ± 0.33
34.1
53.14 ± 0.30
51.7
20W-5S
3333
61.56 ± 0.75
60.3
81.65 ± 0.56
80.8
35.53 ± 0.34
34.0
58.39 ± 0.31
58.4
20W-5S
336
60.97 ± 0.75
60.3
81.28 ± 0.51
80.8
35.16 ± 0.33
34.0
59.45 ± 0.31
58.4
20W-5S
363
61.77 ± 0.76
60.3
81.68 ± 0.53
80.8
34.63 ± 0.33
34.0
59.41 ± 0.31
58.4
20W-5S
633
60.35 ± 0.72
60.3
80.68 ± 0.52
80.8
33.66 ± 0.34
34.0
57.03 ± 0.31
58.4
20W-5S
66
60.16 ± 0.74
60.3
80.60 ± 0.52
80.8
33.75 ± 0.34
34.0
58.74 ± 0.31
58.4
20W-5S
93
58.33 ± 0.75
60.3
80.57 ± 0.49
80.8
32.31 ± 0.33
34.0
57.40 ± 0.30
58.4
20W-5S
39
60.75 ± 0.75
60.3
81.65 ± 0.51
80.8
33.03 ± 0.33
34.0
58.67 ± 0.31
58.4
24
VOLUME 11, 2023

## [第 25 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
FIGURE 9. Resource cost per accuracy gain for varying target sums.
VOLUME 11, 2023
25

## [第 26 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
APPENDIX D EXTENDED MEDMNIST 2D RESULTS
TABLE 24. Comprehensive results on MedMNIST v2 in terms of AUC and ACC. Notes: Values are mean AUC/ACC over three training runs. ‘‘(28)’’ and
‘‘(224)’’ denote input resolutions of 28×28 and 224×224, respectively. ∗For BreastMNIST at 28×28, we report the midpoint of the performance range
reported in Table 12.
Method
Path
AUC
Path
ACC
Chest
AUC
Chest
ACC
Derma
AUC
Derma
ACC
ResNet-18 (28) [27], [28]
0.983
0.907
0.768
0.947
0.917
0.735
ResNet-18 (224) [27], [28]
0.989
0.909
0.773
0.947
0.920
0.758
ResNet-50 (28) [27], [28]
0.990
0.911
0.769
0.947
0.913
0.735
ResNet-50 (224) [27], [28]
0.989
0.892
0.773
0.948
0.912
0.731
Auto-sklearn [27], [29]
0.934
0.716
0.649
0.779
0.902
0.719
AutoKeras [27], [30]
0.959
0.834
0.742
0.937
0.915
0.749
Google AutoML Vision [27]
0.944
0.728
0.778
0.948
0.914
0.768
Sum12 Multi-Scale (28)
0.980
0.889
0.704
0.948
0.931
0.780
Sum12 Multi-Scale (224)
0.985
0.912
0.635
0.947
0.930
0.758
Method
OCT
AUC
OCT
ACC
Pneum
AUC
Pneum
ACC
Retina
AUC
Retina
ACC
ResNet-18 (28) [27], [28]
0.943
0.743
0.944
0.854
0.717
0.524
ResNet-18 (224) [27], [28]
0.958
0.763
0.956
0.864
0.710
0.493
ResNet-50 (28) [27], [28]
0.952
0.762
0.948
0.854
0.726
0.528
ResNet-50 (224) [27], [28]
0.958
0.776
0.962
0.884
0.716
0.511
Auto-sklearn [27], [29]
0.887
0.601
0.942
0.855
0.690
0.515
AutoKeras [27], [30]
0.955
0.763
0.947
0.878
0.719
0.503
Google AutoML Vision [27]
0.963
0.771
0.991
0.946
0.750
0.531
Sum12 Multi-Scale (28)
0.955
0.786
0.975
0.915
0.733
0.525
Sum12 Multi-Scale (224)
0.969
0.795
0.971
0.918
0.729
0.531
Method
Breast
AUC
Breast
ACC
Blood
AUC
Blood
ACC
Tissue
AUC
Tissue
ACC
ResNet-18 (28) [27], [28]
0.901
0.863
0.998
0.958
0.930
0.676
ResNet-18 (224) [27], [28]
0.891
0.833
0.998
0.963
0.933
0.681
ResNet-50 (28) [27], [28]
0.857
0.812
0.997
0.956
0.931
0.680
ResNet-50 (224) [27], [28]
0.866
0.842
0.997
0.950
0.932
0.680
Auto-sklearn [27], [29]
0.836
0.803
0.984
0.878
0.828
0.532
AutoKeras [27], [30]
0.871
0.831
0.998
0.961
0.941
0.703
Google AutoML Vision [27]
0.919
0.861
0.998
0.966
0.924
0.673
Sum12 Multi-Scale (28)∗
0.896
0.820
0.998
0.965
0.930
0.681
Sum12 Multi-Scale (224)
–
–
0.999
0.973
0.926
0.670
Method
OrganA
AUC
OrganA
ACC
OrganC
AUC
OrganC
ACC
OrganS
AUC
OrganS
ACC
ResNet-18 (28) [27], [28]
0.997
0.935
0.992
0.900
0.972
0.782
ResNet-18 (224) [27], [28]
0.998
0.951
0.994
0.920
0.974
0.778
ResNet-50 (28) [27], [28]
0.997
0.935
0.992
0.905
0.972
0.770
ResNet-50 (224) [27], [28]
0.998
0.947
0.993
0.911
0.975
0.785
Auto-sklearn [27], [29]
0.963
0.762
0.976
0.829
0.945
0.672
AutoKeras [27], [30]
0.994
0.905
0.990
0.879
0.974
0.813
Google AutoML Vision [27]
0.990
0.886
0.988
0.877
0.964
0.749
Sum12 Multi-Scale (28)
0.997
0.939
0.995
0.928
0.976
0.810
Sum12 Multi-Scale (224)
0.997
0.943
0.993
0.918
0.980
0.810
26
VOLUME 11, 2023

## [第 27 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
APPENDIX E STM32 DEPLOYMENT IMAGES
FIGURE 10. Graph produced by STM32CubeIDE showing the fully recognized model.
VOLUME 11, 2023
27

## [第 28 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
(a) Validation on host.
(b) Validation on the STM32 target.
FIGURE 11. STM32 AI Studio hardware-usage reports for the Sum12 encoder: (a) validation on host of the partially quantized model and (b) validation on
the target STM32 platform of the fully INT8-quantized model.
28
VOLUME 11, 2023

## [第 29 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
REFERENCES
[1] J. Snell, K. Swersky, and R. Zemel, ‘‘Prototypical networks for few-shot
learning,’’ in Proc. Adv. Neural Inf. Process. Syst., 2017, pp. 4077–4087.
[2] N. Dong and E. P. Xing, ‘‘Few-shot semantic segmentation with prototype
learning,’’ in Proc. Brit. Mach. Vis. Conf. (BMVC), 2018, Art. no. 79.
[3] Y. Liu, X. Zhang, S. Zhang, and X. He, ‘‘Part-aware prototype network
for few-shot semantic segmentation,’’ in Proc. Eur. Conf. Comput. Vis.,
Lecture Notes in Computer Science, vol. 12346, 2020, pp. 142–158, doi:
10.1007/978-3-030-58545-7_9.
[4] A. Shaban, S. Bansal, Z. Liu, I. Essa, and B. Boots, ‘‘One-shot learning
for semantic segmentation,’’ in Proc. IEEE Conf. Comput. Vis. Pattern
Recognit., 2017, pp. 6489–6498, doi: 10.1109/CVPR.2017.687.
[5] K. Rakelly, E. Shelhamer, T. Darrell, A. A. Efros, and S. Levine, ‘‘Few-
shot segmentation propagation with guided networks,’’ in Proc. Int. Conf.
Learn. Represent., 2018.
[6] Z. Wu, X. Shi, G. Lin, and J. Cai, ‘‘Learning meta-class memory
for few-shot semantic segmentation,’’ in Proc. IEEE/CVF Int. Conf.
Comput. Vis. (ICCV), Montreal, QC, Canada, 2021, pp. 497–506, doi:
10.1109/ICCV48922.2021.00056.
[7] C. Zhang, G. Lin, F. Liu, R. Yao, and C. Shen, ‘‘CANet: Class-agnostic seg-
mentation networks with iterative refinement and attentive few-shot learn-
ing,’’ in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR),
2019, pp. 5212–5221, doi: 10.1109/CVPR.2019.00536.
[8] X. Zhang, Y. Wei, Y. Yang, and T. S. Huang, ‘‘SG-One: Similarity guidance
network for one-shot semantic segmentation,’’ IEEE Trans. Cybern., vol.
50, no. 9, pp. 3855–3865, Sep. 2020, doi: 10.1109/TCYB.2020.2992433.
[9] L. Bertinetto, J. F. Henriques, P. H. S. Torr, and A. Vedaldi, ‘‘Meta-
learning with differentiable closed-form solvers,’’ in Proc. Int. Conf. Learn.
Represent., 2019.
[10] C. Szegedy et al., ‘‘Going deeper with convolutions,’’ in Proc. IEEE Conf.
Comput. Vis. Pattern Recognit., 2015, pp. 1–9.
[11] M. Tan and Q. V. Le, ‘‘MixConv: Mixed depthwise convolutional kernels,’’
in Proc. Brit. Mach. Vis. Conf., 2019.
[12] F. B. Tek, İ. Çam, and D. Karlı, ‘‘Adaptive convolution kernel for artificial
neural networks,’’ J. Vis. Commun. Image Represent., vol. 75, Art. no.
103015, 2021.
[13] B.-S. Hua, M.-K. Tran, and S.-K. Yeung, ‘‘Pointwise convolutional neural
networks,’’ in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit., 2018,
pp. 984–993.
[14] K. Simonyan and A. Zisserman, ‘‘Very deep convolutional networks for
large-scale image recognition,’’ arXiv:1409.1556, 2014.
[15] O. Vinyals, C. Blundell, T. Lillicrap, K. Kavukcuoglu, and D. Wierstra,
‘‘Matching networks for one shot learning,’’ in Proc. Adv. Neural Inf.
Process. Syst., 2016, pp. 3630–3638.
[16] T. Munkhdalai and H. Yu, ‘‘Meta networks,’’ in Proc. Int. Conf. Mach.
Learn., 2017, pp. 2554–2563.
[17] G. Koch, R. Zemel, and R. Salakhutdinov, ‘‘Siamese neural networks for
one-shot image recognition,’’ in Proc. ICML Deep Learn. Workshop, 2015.
[18] B. N. Oreshkin, P. Rodriguez, and A. Lacoste, ‘‘TADAM: Task dependent
adaptive metric for improved few-shot learning,’’ in Proc. Adv. Neural Inf.
Process. Syst., 2018, pp. 721–731.
[19] C. Finn, P. Abbeel, and S. Levine, ‘‘Model-agnostic meta-learning for fast
adaptation of deep networks,’’ in Proc. Int. Conf. Mach. Learn., 2017, pp.
1126–1135.
[20] H. Edwards and A. Storkey, ‘‘Towards a neural statistician,’’ in Proc. Int.
Conf. Learn. Represent., 2017.
[21] S. Ravi and H. Larochelle, ‘‘Optimization as a model for few-shot learn-
ing,’’ in Proc. Int. Conf. Learn. Represent., 2017.
[22] A. Santoro, S. Bartunov, M. Botvinick, D. Wierstra, and T. P. Lillicrap,
‘‘Meta-learning with memory-augmented neural networks,’’ in Proc. Int.
Conf. Mach. Learn., 2016, pp. 1842–1850.
[23] F. Sung, Y. Yang, L. Zhang, T. Xiang, P. H. S. Torr, and T. M. Hospedales,
‘‘Learning to compare: Relation network for few-shot learning,’’ in Proc.
IEEE/CVF Conf. Comput. Vis. Pattern Recognit., 2018, pp. 1199–1208.
[24] W. Luo, Y. Li, R. Urtasun, and R. Zemel, ‘‘Understanding the effective
receptive field in deep convolutional neural networks,’’ in Proc. Adv.
Neural Inf. Process. Syst., 2016, pp. 4898–4906.
[25] T. Lindeberg, ‘‘Scale-space theory: A basic tool for analyzing structures at
different scales,’’ J. Appl. Statist., vol. 21, no. 1–2, pp. 225–270, 1994.
[26] T. Lindeberg, ‘‘Feature detection with automatic scale selection,’’ Int. J.
Comput. Vis., vol. 30, no. 2, pp. 77–116, 1998.
[27] J. Yang et al., ‘‘MedMNIST v2: A large-scale lightweight benchmark for
2D and 3D biomedical image classification,’’ Sci. Data, vol. 10, Art. no.
41, 2023, doi: 10.1038/s41597-022-01721-8.
[28] K. He, X. Zhang, S. Ren, and J. Sun, ‘‘Deep residual learning for image
recognition,’’ in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2016,
pp. 770–778.
[29] M. Feurer, A. Klein, K. Eggensperger, J. T. Springenberg, M. Blum, and F.
Hutter, ‘‘Auto-sklearn: Efficient and robust automated machine learning,’’
in Automated Machine Learning. Cham, Switzerland: Springer, 2019, pp.
113–134.
[30] H. Jin, Q. Song, and X. Hu, ‘‘Auto-Keras: An efficient neural architecture
search system,’’ in Proc. ACM SIGKDD Conf. Knowl. Discovery Data
Mining, 2019, pp. 1946–1956.
[31] H. Zhang, H. Li, and P. Koniusz, ‘‘Multilevel Second-Order few-shot
learning,’’ IEEE Trans. Multimedia, vol. 25, pp. 2111–2126, 2023, doi:
10.1109/TMM.2022.3142955.
[32] X. Luo, H. Wu, J. Zhang, L. Gao, J. Xu, and J. Song, ‘‘A closer look
at few-shot classification again,’’ in Proc. 40th Int. Conf. Mach. Learn.
(ICML), PMLR, vol. 202, pp. 23103–23123, 2023. [Online]. Available:
https://proceedings.mlr.press/v202/luo23e.html
[33] Y. Guan et al., ‘‘Is meta-learning out? Rethinking unsupervised few-shot
classification with limited entropy,’’ in Proc. IEEE/CVF Int. Conf. Comput.
Vis. (ICCV), 2025, pp. 4188–4197, doi: 10.1109/ICCV51701.2025.00399.
[34] Y. Li, J. Guo, L. Qi, W. Li, and Y. Shi, ‘‘Text and image are mutually
beneficial: Enhancing training-free few-shot classification with CLIP,’’ in
Proc. AAAI Conf. Artif. Intell., vol. 39, no. 5, 2025, pp. 5039–5047, doi:
10.1609/aaai.v39i5.32534.
[35] W. Li, Q. Zhu, H. Zhang, Z. Xu, and Z. Li, ‘‘A lightweight network for
portable fry counting devices,’’ Appl. Soft Comput., vol. 136, Art. no.
110140, 2023, doi: 10.1016/j.asoc.2023.110140.
[36] W. Al-Dhabyani, M. Gomaa, H. Khaled, and A. Fahmy, ‘‘Dataset of breast
ultrasound images,’’ Data Brief, vol. 28, Art. no. 104863, Feb. 2020, doi:
10.1016/j.dib.2019.104863.
[37] S. Zhang et al., ‘‘Fully automatic tumor segmentation of breast ultrasound
images with deep learning,’’ J. Appl. Clin. Med. Phys., vol. 24, no. 1, Art.
no. e13863, Jan. 2023, doi: 10.1002/acm2.13863.
[38] T. Lindeberg, ‘‘Generalized Gaussian scale-space axiomatics comprising
linear scale-space, affine scale-space and spatio-temporal scale-space,’’ J.
Math. Imag. Vis., vol. 40, no. 1, pp. 36–81, 2011.
[39] K. Lee, S. Maji, A. Ravichandran, and S. Soatto, ‘‘Meta-learning with
differentiable convex optimization,’’ in Proc. IEEE/CVF Conf. Comput.
Vis. Pattern Recognit., 2019, pp. 10657–10665.
[40] S. Gidaris, A. Bursuc, N. Komodakis, P. Pérez, and M. Cord, ‘‘Boosting
few-shot visual learning with self-supervision,’’ in Proc. IEEE/CVF Int.
Conf. Comput. Vis., 2019, pp. 8059–8068.
[41] G. S. Dhillon, P. Chaudhari, A. Ravichandran, and S. Soatto, ‘‘A baseline
for few-shot image classification,’’ in Proc. Int. Conf. Learn. Represent.,
2020.
[42] S. W. Yoon, J. Seo, and J. Moon, ‘‘TapNet: Neural network augmented with
task-adaptive projection for few-shot learning,’’ in Proc. 36th Int. Conf.
Mach. Learn., 2019, pp. 7115–7123.
[43] J. Liu, L. Song, and Y. Qin, ‘‘Prototype rectification for few-shot learning,’’
in Proc. Eur. Conf. Comput. Vis., 2020, pp. 741–756.
[44] J. Liu, L. Song, and Y. Qin, ‘‘Supplementary material for Prototype
rectification
for
few-shot
learning,’’
2020.
[Online].
Available:
https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123460715-supp.pdf
[45] Y. Tian, Y. Wang, D. Krishnan, J. B. Tenenbaum, and P. Isola, ‘‘Rethinking
few-shot image classification: A good embedding is all you need?’’ in Proc.
Eur. Conf. Comput. Vis., 2020, pp. 266–282.
[46] R. Lafargue et al., ‘‘Oops, I sampled it again: Reinterpreting confidence
intervals in few-shot learning,’’ Trans. Mach. Learn. Res., 2024.
[47] J. Demšar, ‘‘Statistical comparisons of classifiers over multiple data sets,’’
J. Mach. Learn. Res., vol. 7, pp. 1–30, 2006.
[48] L. van der Maaten and G. Hinton, ‘‘Visualizing data using t-SNE,’’ J. Mach.
Learn. Res., vol. 9, pp. 2579–2605, 2008.
[49] L. McInnes, J. Healy, N. Saul, and L. Großberger, ‘‘UMAP: Uniform
manifold approximation and projection,’’ J. Open Source Softw., vol. 3, no.
29, Art. no. 861, Sep. 2018, doi: 10.21105/joss.00861.
VOLUME 11, 2023
29

## [第 30 页]

Malo et al.: A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification
ORIOD MALO received the Bachelor’s degree
(Laurea Triennale) in Electronic and Telecommu-
nication Engineering from Alma Mater Studiorum
– University of Bologna, Italy, in 2019, and the
Master’s degree (Laurea Magistrale) in Electronic
Engineering from the same university in 2022. He
is currently an Assistant Lecturer and Ph.D. can-
didate at University Metropolitan Tirana (UMT).
His doctoral research focuses on machine learning,
neural networks, and medical image analysis, with
particular emphasis on the development and evaluation of artificial intelli-
gence models for healthcare applications.
He received the Recherche Innovation France-Albanie (RIFA) scholarship
in 2024 and 2025 for research periods at ESIEE Paris, Université Gustave
Eiffel, France.
ALEXANDRE XAVIER FALCÃO is a full profes-
sor at the Institute of Computing (IC), University
of Campinas (UNICAMP), with a B.Sc. (UFPE,
1984-1988), M.Sc. (UNICAMP, 1990-1993), and
Ph.D. (UNICAMP, 1993-1996) in Electrical En-
gineering. He is an IEEE Senior member, holds a
CNPq research productivity fellowship at level 1A,
and currently serves as Associate Editor at Pattern
Recognition. He coordinates the Laboratory of Im-
age Data Science at UNICAMP and his research
work aims at computational models to learn, detect, delineate, identify, and
interpret the semantic content of images in the domain of several applications.
The areas of interest include image and video processing, data visualization,
medical image analysis, remote sensing, graph algorithms, image annotation,
organization, and retrieval, and (deep) machine learning and pattern recog-
nition.
LAURENT NAJMAN received the Habilitation à
Diriger les Recherches in 2006 from University
of Marne-la-Vallée, a Ph.D. of applied mathemat-
ics from Paris-Dauphine University in 1994 with
the highest honor (Félicitations du Jury) and an
‘‘Ingénieur’’ degree from the Ecole des Mines de
Paris in 1991. After earning his engineering de-
gree, he worked in the central research labora-
tories of Thomson-CSF for three years, working
on some problems of infrared image segmentation
using mathematical morphology. He then joined a start-up company named
Animation Science in 1995, as director of research and development. The
technology of particle systems for computer graphics and scientific visual-
ization, developed by the company under his technical leadership received
several awards, including the ‘‘European Information Technology Prize
1997’’ awarded by the European Commission (Esprit programme) and by
the European Council for Applied Science and Engineering and the ‘‘Hottest
Products of the Year 1996’’ awarded by the Computer Graphics World
journal. In 1998, he joined OCÉ Print Logic Technologies, as senior scientist.
He worked there on various problems of image analysis dedicated to scanning
and printing. In 2002, he joined the Computer Science Department of ESIEE
Paris, where he is a Professor and a member of the Laboratoire Informatique
Gaspard Monge (LIGM), Université Gustave Eiffel – France. Since August
2025, he has been a Full Professor in the Department of Mathematics at
Khalifa University – UAE, where he is currently on leave from the LIGM. His
current research interest is discrete mathematical morphology and discrete
optimization.
30
VOLUME 11, 2023