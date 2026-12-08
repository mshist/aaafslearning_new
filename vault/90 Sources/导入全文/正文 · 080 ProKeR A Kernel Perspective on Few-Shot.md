---
type: source
title: "全文：ProKeR: A Kernel Perspective on Few-Shot Adaptation of Large Vision-Language Models"
paper: "[[080 ProKeR A Kernel Perspective on Few-Shot]]"
source_file: "ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_Models.pdf"
chars: 55125
created: 2026-11-29
---

# 全文：ProKeR: A Kernel Perspective on Few-Shot Adaptation of Large Vision-Language Models

> [!warning] 自动抽取
> 由收件箱导入自动抽取，未校对；公式、表格、图注可能丢失或错位。原件：`收件箱/ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_Models.pdf`

## [第 1 页]

ProKeR: A Kernel Perspective on Few-Shot Adaptation of Large Vision-Language
Models
Yassir Bendou1∗, Amine Ouasfi2∗, Vincent Gripon1, Adnane Boukhayma2
1IMT Atlantique, Brest, France
2Inria, University Rennes, IRISA, CNRS
Abstract
The growing popularity of Contrastive Language-Image
Pretraining (CLIP) has led to its widespread application
in various visual downstream tasks. To enhance CLIP’s
effectiveness and versatility, efficient few-shot adaptation
techniques have been widely adopted. Among these ap-
proaches, training-free methods, particularly caching meth-
ods exemplified by Tip-Adapter, have gained attention for
their lightweight adaptation without the need for additional
fine-tuning. In this paper, we revisit Tip-Adapter from a ker-
nel perspective, showing that caching methods function as
local adapters and are connected to a well-established ker-
nel literature. Drawing on this insight, we offer a theoretical
understanding of how these methods operate and suggest
multiple avenues for enhancing the Tip-Adapter baseline.
Notably, our analysis shows the importance of incorporating
global information in local adapters. Therefore, we subse-
quently propose a global method that learns a proximal reg-
ularizer in a reproducing kernel Hilbert space (RKHS) using
CLIP as a base learner. Our method, which we call Pro-
KeR (Proximal Kernel ridge Regression), has a closed form
solution and achieves state-of-the-art performances across
11 datasets in the standard few-shot adaptation benchmark.
Code is available at https://ybendou.github.io/ProKeR/
1. Introduction
Large scale vision-language models (VLMs) trained with
contrastive learning have gained an increasing attraction in
recent years [21, 41]. These models have shown outstanding
performances across a wide range of tasks such as classifica-
tion [41], segmentation [30] and video understanding [28].
CLIP [41] is one of the most established VLMs offering re-
markable zero-shot capabilities in various downstream tasks.
It operates using only the class label within a textual prompt
such as “A photo of a {CLASS}” where {CLASS} is the
groundtruth text label for each class. However, it is well-
*These authors contributed equally to this work
Train
Test
Tip-Adapter
LLR
ProKeR
Figure 1. Fitting comparison between different methods on synthet-
ically generated data, illustrating Nadaraya-Watson (Tip-Adapter)
bias mitigation via our proposed Local Linear Regression (LLR,
Sec. 3.3) and our final method ProKeR.
known that the zero-shot performance of CLIP is limited
in scenarios with large domain shift from the pre-training
distribution [10, 34]. To further improve CLIP’s generaliza-
tion, multiple follow-up works proposed to include few-shot
data [12, 62, 67] which has shown substantial performance
gains compared to zero-shot CLIP.
Few-shot adaptation of CLIP can be categorized into two
types of methods based on whether they require fine-tuning
on the few-shot samples or not. Among fine-tuning based
methods, prompt learning consists of learning continuous to-
kens instead of hand-crafted templates in CLIP as proposed
by CoOp [67] and CoCoOp [66]. In addition, adapter-based
fine-tuning methods operate in the feature space to train
their classifiers [12, 29]. Despite their promising perfor-
mance on downstream tasks, fine-tuning methods require
additional training costs to learn the new set of parameters.
Furthermore, Tip-Adapter proposed a training-free few-shot
adaptation alternative [62]. Using a caching mechanism,
25092
2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
2575-7075/25/$31.00 ©2025 IEEE
DOI 10.1109/CVPR52734.2025.02336
2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) | 979-8-3315-4364-8/25/$31.00 ©2025 IEEE | DOI: 10.1109/CVPR52734.2025.02336
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 2 页]

it captures knowledge from the few-shot samples without
additional fine-tuning and ensembles it with zero-shot CLIP.
This cache model has shown a significant improvement over
the zero-shot performance, which has led to follow-up work
such as APE [68] and Tip-X [53].
In order to understand caching effectiveness and limi-
tations, we undertake a theoretical analysis to explore the
nature of Tip-Adapter. We begin by demonstrating that the
Tip-Adapter adaptation term is a modified version of the
well-known Nadaraya-Watson (NW) estimator [33], a local
nonparametric regression method that allows Tip-Adapter
to effectively capture various distributions. However, the
NW estimator is also known to be strongly biased [25, 36]
(e.g. Fig. 1). To mitigate this bias, we leverage existing
tools from the literature of kernel methods. An effective
extension to NW estimator is locally linear regression [46].
Initially, by fitting a local linear regression around each test
point using a closed-form solution, we significantly improve
the performance of Tip-Adapter. However, the parameters
are estimated locally, which is prone to overfitting in high-
dimensional problems [16, 36].
Our analysis shows that caching methods can be under-
stood as local nonparametric regression methods regularised
through CLIP pointwise zero-shot predictions. However,
this regularization only acts locally and does not provide
any global information about the few-shot task. Conversely,
recent training-based methods rely on global regularizers
to incorporate global information [50]. Hence, we ask our-
selves the question: how can we leverage global regular-
izers for few-shot adapters while conserving the bene-
fits of training-free methods ? In order to design such
global regularizer, we devise two important design choices:
• Firstly, we restrain the hypothesis space of the learned
function to be a reproducing kernel Hilbert space (RKHS).
• Second, using the RKHS norm, we introduce a proximal
regularization term to ensure that the obtained solution is
close to the base predictor i.e. fclip. Thanks to the proper-
ties of the RKHS, minimizing the difference between two
functions using the RKHS norm ensures that they are close
pointwise. Our method ProKeR provides a more effective
way to preserve prior knowledge from the zero-shot pre-
dictor and maintains the expressive capacity of the learned
functions. Through extensive experiments, we show the ef-
fectiveness of our method ProKeR which achieves consistent
gains over state-of-the-art training-free methods on standard
few-shot classification benchmarks [62] and can be success-
fully combined with existing training-based methods. In
addition, we highlight the robustness and generalizability of
the proposed method across different architectures and on
out-of-distribution datasets.
Summary of contributions:
1. We frame the cache model of Tip-Adapter [62] as a
Nadaraya-Watson estimator, a classical kernel regression
method, and provide a theoretical understanding of how
Tip-Adapter functions.
2. Under this new perspective, we propose multiple improve-
ments on Tip-Adapter either through a closed-form local
linear regression fit or by incorporating global informa-
tion.
3. Our analysis leads to our new proposed method ProKeR,
a training-free method that leverages global regularization
in a reproducing kernel Hilbert space. Through extensive
experiments, ProKeR outperforms existing methods and
sets a new state-of-the-art on standard few-shot classifi-
cation benchmarks.
2. Related Work
2.1. Vision-Language Pre-trained Models
Visual-language models (VLMs) have gained an increasing
popularity lately. These methods, exemplified by CLIP [41],
DeCLIP [27] and ALIGN [21], employ a contrastive learn-
ing framework to learn a vision encoder and a language
encoder with a shared representation space between text
and images. Trained on large-scale datasets of image-text
pairs, VLMs have shown remarkable zero-shot capabilities
on downstream tasks without additional fine-tuning, paving
the way for open vocabulary recognition [14]. VLMs have
been extended to few-shot classification [67] as well as other
tasks beyond image classification such as video understand-
ing [28, 54], image segmentation [30, 52], image genera-
tion [43] and 3D reconstruction [7, 63].
2.2. Few-shot Adaptation
Few-shot adaptation methods in the context of classifica-
tion can be categorized into prompt learning and adapter
based approaches. Inspired by the recent advances in natu-
ral language processing [26], prompt learning aims to learn
effective global text or visual prompts for the downstream
tasks [2, 6, 23, 45, 47, 49, 58, 61, 66, 67]. Although prompt
learning methods have brought significant improvements
over the zero-shot baseline, they require back-propagating
through the entire text encoder and require having access
to the text encoder [38]. On the other hand, adapter-based
approaches operate in the feature space and do not require
having access to the pre-trained model weights. We distin-
guish two families of adapter-based approaches. The first
one is training-based methods [12, 29, 60] which either train
a linear layer [29, 60] or a two-layer MLP such as CLIP-
Adapter [12] to perform residual feature blending of the
zero-shot classifier.
While fine-tuning adapters have achieved a good level
of performance, they still require additional training time
which is impractical under limited resources and might suffer
from the caveats of gradient optimization. To alleviate these
issues, Tip-Adapter [62] emerges as a training-free solution
25093
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 3 页]

"a photo of a cat"
"a photo of a dog"
"a photo of a bird"
Text
encoder
Visual
encoder
1 0 0
1 0 0
1 0 0
1 0
0
1 0
0
1 0
0
1
0 0
1
0 0
1
0 0
cat
dog
bird
Input
Adaptation data
-shot
-way
Tip-Adapter
ProKeR
Zero-shot CLIP
Figure 2. Overview of our training-free method ProKeR. While Tip-Adapter builds a key-value cache model using the few-shot samples,
ProKeR incorporates a proximal global regularization based on the zero-shot predictor in a reproducing kernel Hilbert space (RKHS). This
allows the use of a richer model without overfitting on the few-shot data.
based on a key-value cache model. Building on Tip-Adapter,
multiple caching methods have been proposed. APE [68] in-
cludes a feature selection step to the cache model. CaFo [64]
uses an ensemble of foundation models for the cache model
and augments text prompts using a Large Language model.
SuS-X and its module Tip-X [53] first generates the few-shot
set using Stable Diffusion then uses the inter-modal simi-
larities between the test images and the few-shot set. In a
transductive setting, DMN [65] proposes a dynamic mem-
ory mechanism to cache historical test data. More recently,
GDA proposes to use a Linear Discriminant Analysis to set
a strong baseline for training-free methods [55]. Despite the
good level of performance, there is currently no theoretical
framework for understanding the motivation behind caching
models.
3. Method
We expose in this section the details of the proposed method.
Our starting point consists in framing Tip-Adapter as a ker-
nel method. Thanks to this new perspective, we develop
multiple improvements tailored for it. Conclusively, we pro-
pose ProKeR, a method that introduces a global proximal
regularization in a reproducing kernel Hilbert space (RKHS).
3.1. Tip-Adapter as a Nadaraya-Watson estimator
As illustrated in Fig. 2, let x ∈RD be the features of an
input query image extracted using the visual encoder of CLIP,
S ∈RNK×D the visual features of the training set and L ∈
RNK×N the associated matrix of one-hot labels where N is
the number of classes and K is the number of shots per class.
Let Wclip ∈RD×N be the text prototypes of the classes
extracted with the text encoder using the standard hand-
crafted templates in the form of “a photo of a {CLASS}” [29,
62, 67]. The zero-shot predictor from CLIP is defined as
fclip : x 7→xWclip.
To alleviate fclip prediction errors due to lack of gener-
alization, Tip-Adapter [62] utilizes a cache model to learn
knowledge from the few-shot samples. The predicted logits
can be formulated as:
 \phi _ \text {T i p }(\
m
at
h
b f {x})
~=~f_{\text {clip}}(\mathbf {x}) + \alpha \exp \left (-\beta \left (1-\mathbf {x}\mathbf {S}^{\top }\right )\right )\mathbf {L}, \label {eq:tip-adapter}
(1)
where β is a smoothing scalar and α controls the balance
between textual features and few-shot images. Note that
since the features in CLIP are normalized (i.e. ||x||2 = 1) ,
we can rewrite Eq. (1) as:
 \phi _ \text {T i p
}(
\
mat
hbf
 
{x
} )~=~ f _{\t
e
x
t {clip}}(\mathbf {x}) + \alpha \sum \limits _{i=1}^{NK}\exp \left (-\frac {\beta }{2}\left |\left |\mathbf {S}_i-\mathbf {x}\right |\right |^2_2\right )\mathbf {L}_i, \label {eq:tip-adapter2}
(2)
where Si is the i-th few-shot sample. Interestingly, the right
term of Tip-Adapter can be seen as a modified version of the
well-known Nadaraya-Watson (NW) estimator [33] with a
Radial Basis Function (RBF) kernel [37]:
 \ph i
 (\
mat hbf {x} )~=~\f
rac
 {\ sum _{i =1}^
{
NK}k_
{\bet a
 }
(
d(
\mathb
f {x}, \mathbf {S}_{i}))\mathbf {L}_{i}}{\sum _{i=1}^{NK}k_{\beta }(d(\mathbf {x}, \mathbf {S}_{i}))}, \\ \text {where} \quad k_{\beta }(u)~=~\left (\frac {\beta }{2}\right )^D\exp (-\frac {\beta }{2}u), \label {eq:nadaraya-waston}
(3)
25094
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 4 页]

where d is the distance between the query image and
the shots in the feature space. In essence, when d is the
Euclidean distance, as in Eq. (2), the adaptation term of Tip-
Adapter is a nonparametric regression, obtained by perform-
ing a smooth and locally weighted average of the one-hot
labels of the few-shot samples using a kernel function, which
quantifies the similarity between the query image and the
shots.
3.2. Training-free few-shot adapters as a Bayes op-
timal mapping
We formulate the few-shot visual-language adaptation as
a Bayes optimal mapping [17] associated to the following
pointwise risk:
 R( \math b f {x}, \p hi (\ m athbf { x })) = \mathbb {E}_{Y\mid {X}}[s({Y},\phi ({X})) + \mathcal {R}_{\text {clip}}\mid {X}=\mathbf {x}] ,
(4)
where s is a cost function and Rclip is a regularization term
using CLIP prediction independent of Y . Here, X and Y
are random variables representing the image features and the
labels respectively.
The pointwise Bayes optimal mapping is defined as [17]:
 \p h i ( \ma
thb f {x })
 &=
~ \ar g \
min
 
_
{\ma thbf {q} \ in M} R(\mathbf {x}, \mathbf {q}) \\ &=\arg \min _{\mathbf {q}\in M} \int _{M} s(\mathbf {y},\mathbf {q}) d\mu _{\mathbf {x}}(\mathbf {y}) + \mathcal {R}_{\text {clip}},\label {eq:local-frechet}
(6)
where dµx is the conditional probability of Y conditioned
on X = x and M is the output space. Following [17], we
leverage kernel estimators to rewrite the adaptation problem
as:
 \p h i ( \ma
t
h
bf
 {
x
})~
=~\arg \min _{\ mat h bf {q}} \frac {1}{NK} \sum \limits _{i=1}^{NK} k_{\beta }(d(\mathbf {x}, \mathbf {S}_{i}))s(\mathbf {q},\mathbf {L}_i) + \mathcal {R}_{\text {clip}}.\label {eq:local-frechet}
(7)
This formulation offers a new perspective on the adapta-
tion, where for each test point the cost function is minimized
over the output space, with a weighting from each training
sample. The regularization term guarantees that the obtained
predictions are not far from zero-shot CLIP.
Interestingly, this formulation paves the way for consider-
ing different choices of cost functions s, regularization terms
Rclip and kernels kβ. The consistency of the obtained esti-
mator is discussed in [17] where the solution of Eq. (7) is ob-
tained using a gradient descent algorithm. While this optimi-
sation can be time consuming, there are cases where a closed
form solution can be derived. For instance, when s is the
squared Euclidean distance and Rclip = λ∥q −fclip(x)∥2
2,
we can derive the following solution:
 \ph i
 (\
mat h bf {x})~=~\f
r
a
c { \ lamb
da
 
NK}
{\lambd a NK + 
\math
cal {
Z}
 
(\m
athbf { x}) } f_{\text {clip}}(\mathbf {x}) \\ + \frac {1}{\lambda NK + \mathcal {Z} (\mathbf {x}) } \sum \limits _{i=1}^{NK}k_{\beta }(d(\mathbf {x}, \mathbf {S}_{i}))\mathbf {L}_{i}, \\ \text {where} \quad \mathcal {Z}(\mathbf {x}) = \sum \limits _{i=1}^{NK}k_{\beta }(d(\mathbf {x}, \mathbf {S}_{i})), \label {eq:closed-form-local-frechet}
(8)
where λ is a regularization term that balances the predictions
of zero-shot CLIP and the local fit. The obtained closed
form of the estimator in Eq. (7) is equivalent to Tip-Adapter
up to a scaling factor which depends on each input x. The
main difference between the two formulations in Eq. (2) and
Eq. (8) is that the second term in Eq. (8) is agnostic to the
training size and is query dependent.
Although the Nadaraya-Watson estimator is a nonpara-
metric model that allows to capture any type of distribution,
it is well known to suffer from poor bias at the boundaries
of the training samples [36]. In the following, we propose
two methods to alleviate this bias.
3.3. Local Linear Regression
A standard way to alleviate the boundary bias of the NW
estimator is by moving from a local constant fit to a local
linear fit around each test point. Instead of using the estimate
from Eq. (7), local linear regression (LLR) forms the local
estimate ϕ(x)
=
˜xA, where ˜x
=
[1
x], and A ∈
R(d+1)c minimizes the following problem:
 \
m
i
n 
_{
\
mat
hbf {A} } \frac {1} {NK } \sum \limits _{i=1}^{NK} k_{\beta }(d(\mathbf {x}, \mathbf {S}_{i}))s(\Tilde {\mathbf {S}}_{i}\mathbf {A},\mathbf {L}_i) + \mathcal {R}_{\text {clip}},\label {eq:llr}
(9)
which is a weighted ordinary least square problem around
each test point weighted by the kernel values kβ(d(x, Si)).
Using the same cost function as for Eq. (8) and using the
regularization term Rclip = λ∥˜xA −fclip(x)∥2
2, we derive
a closed form solution for Eq. (9) as follows:
 \ph i (\math
bf {x
} ) = \Ti l de {\math
bf 
{ x }} \m a thbf {A}^{-1} \mathbf {B}, \\ \text {where} \quad \mathbf {A} = \Tilde {\mathbf {S}}^\top \mathbf {\Omega } \Tilde {\mathbf {S}} + \lambda NK \Tilde {\mathbf {x}}^\top \Tilde {\mathbf {x}}, \\ \text {and} \quad \mathbf {B} = \Tilde {\mathbf {S}}^\top \mathbf {\Omega } \mathbf {L} + \lambda NK \Tilde {\mathbf {x}}^\top f_\text {clip}(\mathbf {x}), \label {eq:closed_form_llr}
(10)
where Ωis the NK ×NK matrix with ith diagonal element
as kβ(d(x, Si)).
This method, that we dub henceforth LLR, boils down to
fitting a local linear regression while enforcing the obtained
fit to be close to the text predictions locally around the query
input sample. While LLR usually improves performance,
it is time consuming as one needs to fit a linear regression
for each input sample. Furthermore, the parameters of LLR
25095
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 5 页]

are solely estimated locally, which is prone to overfitting in
high-dimensional problems [36]. Alternatively, one possi-
ble way to eliminate the bias of NW estimator due to the
bandwidth selection without significantly increasing the time
complexity is by equipping the kernel with a better distance
function d [36].
3.4. Local methods with a global metric
While there exists multiple strategies to construct a good
metric [36, 56], using the Mahalanobis distance with the co-
variance matrix estimated from the training data is a simple
yet well-performing one [3]:
 d(\mathbf {x}, \mathbf {S}_i)~=~\|\mathbf {x}-\mathbf {S}_i\|_{\hat {\mathbf {\Lambda }}} ,
(11)
where ˆΛ is the estimated precision matrix from the few-
shot samples. This metric effectively incorporates global
information and captures the geometry of the space which
allows to construct a better kernel function tailored to the
downstream task. The classical RBF kernel corresponds to
using an isotropic covariance matrix. While still being a
local method, adapting the metric to the downstream task
allows to incorporate global information about the underly-
ing distribution and improves over Tip-Adapter as shown in
Fig. 3.
3.5. Proximal Kernel Ridge Regression
As can be seen in Fig. 3, incorporating global information
about the task through a global metric effectively outper-
forms both Tip-Adapter and LLR. However, the choice of
the global metric for NW estimator beyond the Mahalanobis
distance remains challenging [56], especially in the few-shot
setting. Furthermore, despite being equipped with a global
metric, the NW estimator remains in essence a local method
and still lacks a global regularization. Whilst the use of a
global regularization has been recently addressed in training-
based methods [50], using a truly global regularization in a
training-free manner remains challenging and unexplored.
These limitations highlight the necessity for regulariza-
tion in this adaptation process. The main idea is to balance
the need to maintain the expressive capacity of the learned
functions while ensuring stability and robustness. To this
end we introduce two key design choices: (1) we constrain
the hypothesis space of the learned function to a reproduc-
ing kernel Hilbert space (RKHS), and (2) we incorporate
a proximal regularization term, based on the RKHS norm,
to ensure the solution remains close to the base predictor
(fclip). The RKHS norm’s properties guarantee that minimiz-
ing the difference between two functions in this space results
in pointwise closeness. Consequently, this proximal term
serves as a global regularization that preserves prior knowl-
edge from the zero-shot predictor, resulting in more robust
solutions that are less prone to overfitting on the few-shot
data.
Given the multi-output nature of the problem, the em-
ployed reproducing kernel Kβ is a reproducing kernel for
vector valued functions. The main difference is that the
kernel is matrix valued. Several instances of multi-output
kernels have been proposed in the literature [1, 5], with sepa-
rable kernels being among the most widely used for learning
vector-valued functions due to their simplicity and computa-
tional efficiency. These kernels are formulated as a product
of a kernel function for the input space alone and a matrix
that encodes the interactions among the outputs. Let us con-
sider Kβ : RD × RD 7→RN×N as a separable kernel of
the form:
 (\mathbf {K}_\beta (\mathbf {x},\mathbf {x}'))_{j,j'} = k_{\beta }(\mathbf {x},\mathbf {x}')\mathbf {B} ,
(12)
where B is a N × N symmetric and positive semi-definite
matrix which captures the correlations between the outputs.
A simple yet effective choice for B is the identity matrix
where all outputs are treated as being unrelated.
Our goal is to learn a multi-output predictor ϕ using the
following objective:
 \
min
 _
{
\ph
i \in \ math
c a l { H }}~\sum
 \limits _{i=1}^{NK}\|\phi (\mathbf {S_{i}})-\mathbf {L}_i\|^2_2 + \lambda \|\phi -f_{\text {clip}}\|^2_{\mathcal {H}}. \label {eq:krr_objective}
(13)
By the representer theorem [22, 32], the unique minimizer
of problem in Eq. (13) emerges naturally as the solution of
a Kernel Ridge Regression (KRR) problem:
 \ phi ~ =
~f
_
{\t
ext {c lip}}
 + \s
u m \ l i
mits _ {i=1}^{ N K}k_{\beta }(\mathbf {S_i, .})\bm {\gamma }_{i}, \\ \text {where} \quad \bm {\gamma }~=~(\mathbf {I}+\frac {1}{\lambda }k_{\beta }(\mathbf {S}, \mathbf {S}))^{-1}(\mathbf {L}-f_{\text {clip}}(\mathbf {S})). \label {equ:proker}
(14)
Here, (kβ(S, S))i,j = kβ(Si, Sj) and γi ∈RN. This ap-
proach allows to map data to an infinite dimensional space.
Furthermore, the regularization term allows the use of a
richer model that captures the complex structure of the data
while preserving its smoothness, avoiding overfitting on the
few-shot data.
3.6. Mercer decomposition of kernel methods
One additional benefit of this perspective on caching meth-
ods is memory reduction which allows to overcome the ne-
cessity of storing training data. For positive definite kernel,
we can leverage Mercer theorem [13] to write the kernel
function as follow:
 k_{ \
be t a }(\mathbf {x}, \mathbf {x^{'}})=\psi _{\beta }(\mathbf {x})\psi _{\beta }(\mathbf {x}^{\top }) .
(15)
This allows us to write:
 
\
sum
 \limi ts _ {
i=
1
}^{
NK}k_{\beta }
(\ma
t hbf {S_i
, \ m a t hb
f {x}})\mathbf {\gamma }_{i} &= \sum \limits _{i=1}^{NK} \psi _{\beta }(\mathbf {x) \psi _{\beta }(\mathbf {S_i}}) \mathbf {\gamma }_{i} \\ &= \psi _{\beta }(\mathbf {x})[\mathbf {\Psi }_{\beta }^{1},\dots ,\mathbf {\Psi }_{\beta }^{N}] .
(17)
25096
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 6 页]

Hence, we compute prototypes per class without the need
to store additional samples. However, the feature map ψ
may not be available in closed form and may be infinite
dimensional. For shift invariant kernels like the Gaussian
kernel, we leverage the Bochner’s theorem following [42] to
write:
 k_{\beta }(\mathbf {x}, \mathbf {x}') = k(\mathbf {x}-\mathbf {x'}) = \mathbb {E}_{\mathbf {w} \sim p(\mathbf {w}) }(\psi _{\mathbf {w}}(\mathbf {x}) \psi _{\mathbf {w}}(\mathbf {x'})^{\top } ), \\ \text {where} \quad \psi (\mathbf {x}) = \exp (i\mathbf {x}\mathbf {w}) ,
(18)
where p(w) is the Fourier transform of the kernel k. This
formulation allows to approximate the RBF kernel with Ran-
dom Fourier features (RFF). In practice, to lower the variance
of the kernel estimate, and thus keep a good balance between
performance and the number of RFFs, we use Orthogonal
Fourier Features [59].
3.7. Training-based ProKeR
In addition to our training-free method, we propose a trained
version of ProKeR. The optimization problem in Eq. 13 al-
lows for the use of any base learner and is not limited to
the zero-shot CLIP. In this training-based version, instead
of using the zero-shot CLIP as the base learner to regular-
ize our method in the RKHS, we iteratively optimize for
a regularizer and the obtained solution from ProKeR. Our
method consists of training a linear classifier using the same
loss LCLAP proposed in CLAP [50] while solving the linear
system of ProKeR at each iteration as follows:
 \m
i n _{\math bf {W
}} \m
athca l { L
}_
{
\te
xt {CL AP}}(
\ph
i _{ \ m
athbf {W}},\m a thbf {S},\mathbf {L}),\\ \text {where} \quad \phi _{\mathbf {W}}(\mathbf {x})~=~\mathbf {x}\mathbf {W} + \sum \limits _{i=1}^{NK}k_{\beta }(\mathbf {S_i, \mathbf {x}})\bm {\gamma }_{i}, \\ \text {and} \quad \bm {\gamma }~=~(\mathbf {I}+\frac {1}{\lambda }k_{\beta }(\mathbf {S}, \mathbf {S}))^{-1}(\mathbf {L}-\mathbf {S}\mathbf {W}). \label {eq:train_krr}
(19)
By jointly optimizing the base learner and the solution of the
Kernel Ridge Regression problem, our method (ProKeR +
CLAP) allows to learn a regularizer specific to the few-shot
task which takes into account the latter problem.
4. Experiments
In this section, we evaluate our method on multiple image
classification benchmarks. We compare our results to exist-
ing training-free methods, notably Tip-Adapter [62], which
is the baseline of our work. For a fair comparison, we use
the same text inputs for all reported methods. We also com-
pare to other state-of-the-art conventional methods, such as
APE [68], Tip-X [53], GDA [55], CLIP [41] and CALIP [15]
which proposes a parameter-free attention mechanism to im-
prove CLIP in a zero-shot manner. We run APE with the
same text templates as Tip-Adapter using their official im-
plementation. Finally, we report the average running times
on ImageNet [9] for each method using an NVIDIA RTX
A6000 GPU. For completeness, we additionally provide
a comparison of our method with existing state-of-the-art
training-based methods.
4.1. Datasets and Evaluation Protocol
For comprehensive evaluation, we adopt 11 image clas-
sification benchmarks: ImageNet [9], Caltech101 [11],
DTD [8], EuroSAT [18], FGVCAircraft [31], Flow-
ers102 [35], Food101 [4], OxfordPets [40], Stanford-
Cars [24], SUN397 [57], and UCF101 [51]. For testing
the generalization ability of our method, we further test on
ImageNet-Sketch [48] and ImageNet-V2 [44].
For a fair comparison with previous work, we use ResNet-
50 for the visual encoder of CLIP unless mentioned other-
wise. We follow two settings for our experiments. The
first setting, initially introduced by [50] for training-based
methods, consists of selecting the best hyperparameters of
each method on ImageNet and transfer them to the other
datasets and report the average performance. This setting
reflects real-life scenarios where a validation set may not be
available especially in a few-shot regime. The second setting
follows CoOp’s benchmark [67] where validation shots are
used to select the hyperparameters and evaluate the results
on the full test set.
4.2. Experiment Results and Analysis
4.2.1. Comparison with alternatives to Tip-Adapter
0
5
10
15
65
70
75
Shots Number
Accuracy (%)
Average over 11 datasets
Tip-Adapter
NW (ours)
LLR (ours)
NW w. global metric (ours)
ProKeR (ours)
Figure 3. Average performance for different methods on 11 image
classification datasets.
We compare in Fig. 3 our result when improving Tip-
Adapter using kernel based approaches across 11 datasets.
Our reformulation in Eq. (8) outperforms Tip-Adapter for 8
25097
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 7 页]

and 16 shots and maintains the same level of performance in
the lower shot setting. We argue that this is due to the fact
that our reformulation is agnostic to the training size. Debi-
asing the NW estimator using our regularized LLR in Eq. (9)
significantly improves the performance as a first order poly-
nomial fit compared to the constant fit of the NW estimator.
Additionally, the use of the Mahalanobis distance as global
metric for NW estimator further increases the performance
especially with more shots as the estimation of the precision
matrix from the training set becomes more accurate. Further-
more, by introducing a proximal regularization in the RKHS,
our method ProKeR significantly outperforms Tip-Adapter
as well as all the proposed alternatives especially with more
shots.
4.2.2. Comparison with training-free methods
We report in Tab. 1 the performance of different methods in
a realistic and practical validation-free experimental setting.
First, our method ProKeR outperforms existing alternatives
on average by a large margin (2.04% compared to the second
best), especially in the low shot regimes (1, 2 and 4) and is
only outperformed in the 8 shot setting. Furthermore, when
using a Polynomial kernel (as defined in Tab. 5), our method
sets a new standard in the 16 shots regime.
Shots
1
2
4
8
16
Average
Tip-Adapter [62]
58.86
60.33
61.49
63.15
64.61
61.68
APE [68]
60.09
62.33
65.36
67.95
69.89
65.12
GDA [55]
57.49
63.43
66.68
72.46
75.12
67.03
ProKeR (Polynomial) (ours)
62.39
65.59
68.05
71.81
75.82
68.72
ProKeR (RBF) (ours)
63.13
66.31
68.64
72.15
75.12
69.07
Table 1. Average performance on 11 classification datasets for
different shots. Hyperparameters are transfered from ImageNet.
In the CoOp’s benchmark where hyperparamters are tai-
lored for each dataset, our method ProKeR surpasses existing
training-free methods as shown in Tab. 2. These superior
results fully validate the significance of using the global reg-
ularization in the RKHS. However, as noted by [50], this
setting may not be practical since the hyperparameters are
tuned on the test set.
Shots
1
2
4
8
16
Average
GDA [55]
62.19
66.19
69.77
73.30
76.04
69.49
Tip-Adapter [62]
62.83
64.84
66.50
68.64
70.02
66.56
Tip-Adapter [62] with RFF
62.77
64.58
66.29
68.15
69.60
66.27
APE [68]
64.43
66.48
68.66
70.75
72.81
68.62
APE [68] with RFF
64.16
66.11
68.76
70.37
72.02
68.28
ProKeR (ours)
64.01
67.31
70.42
73.85
76.75
70.46
ProKeR with RFF (ours)
64.01
67.12
70.28
73.61
76.44
70.29
Table 2. Performance on 11 different classification datasets (CoOp’s
benchmark).
4.2.3. Generalization Ability
In Tab. 3, we test the generalization ability of the different
methods on out-of-distribution datasets. Notably, the shots
are drawn from ImageNet and the test set is drawn from
either ImageNet-V2 or ImageNet-Sketch. ProKeR achieves
state-of-the-art performance for training-free methods on
both in-distribution and out-of-distribution datasets.
Datasets
Source
Target
ImageNet
-V2
-Sketch
-A
-R
Average
[9]
[44]
[48]
[20]
[19]
Zero-Shot CLIP [41]
60.33
53.27
35.44
23.61
60.42
46.61
Tip-Adapter [62]
61.43
54.13
35.71
23.63
60.41
47.06
APE [68]
62.60
54.93
35.41
22.95
59.90
47.15
GDA [55]
63.82
55.35
34.32
19.53
55.56
45.71
ProKeR (Polynomial) (Ours)
64.66
56.11
36.08
23.27
60.55
48.13
ProKeR (Ours)
64.45
56.02
36.08
23.37
60.59
48.10
Table 3. Robustness to distribution shift of different methods for
16 shots.
4.2.4. Comparison with training-based methods
We report in Tab. 4 the comparison of our method with
training-based methods.
While being training-free, our
method ProKeR outperforms existing training-based meth-
ods on 8 out of 11 datasets. This emphasizes the effec-
tiveness of incorporating a global regularization using the
zero-shot predictor in a reproducing kernel Hilbert space
(RKHS).
Shots
1
2
4
8
16
Average
Tip-Adapter-F [62]
60.29
62.26
65.32
68.35
71.40
65.52
CrossModalLP [29]
62.24
64.48
66.67
70.36
73.65
67.48
TaskRes [60]
61.44
65.26
68.35
71.66
74.42
68.22
APE-T [68]
62.72
63.93
66.57
68.96
72.15
66.86
CLAP [50]
62.79
66.07
69.13
72.08
74.57
68.92
ProKeR (ours)
63.13
66.31
68.64
72.15
75.12
69.07
ProKeR + CLAP (ours)
64.16
67.60
70.97
74.12
76.84
70.73
Table 4. Average performance on 11 classification datasets for
different shots. Hyperparameters are transfered from ImageNet.
The jointly trained version of ProKeR with CLAP
achieves significantly better results compared to existing
training-based methods and increases the average perfor-
mance of the ProKeR by 1.73% accuracy. This shows the
importance of using a strong base learner. Furthermore, the
joint training allows to leverage both the expressive power
of the RKHS and the flexibility of the linear classifier.
4.3. Kernel abltation
So far, we have performed our analysis using the RBF ker-
nel, a commonly used kernel in the kernel literature and in
cache-based methods. Nevertheless, through the lens of our
kernel perspective on cache-based methods, different kernels
can be considered ranging from a linear kernels to more elab-
orate ones. We perform in Tab. 5 an ablation study where
25098
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 8 页]

we discuss different kernel choices. Besides RBF, we con-
sider three commonly used kernels: the Linear kernel, the
Epanechnikov kernel and the Polynomial kernel. The RBF
kernel outperforms the linear, Epanechnikov and the poly-
nomial kernels. Using the RBF kernel allows us to project
data into an infinite dimensional space which captures more
complex relationships.
Kernel
k(x, x′)
Accuracy
Linear
xx′⊤
72.34
Epanechnikov
3
4
 1 −∥x −y′∥2
2

74.43
Polynomial
 xy′⊤2
76.61
RBF
exp(−β
2 ∥(x −y′∥2
2))
76.75
Table 5. Kernel Ablation for 16 shots on 11 datasets on CoOp’s
benchmark.
4.4. Ablation on CLIP architectures
In Tab. 6, we report the performance of training-free methods
using different backbones on ImageNet for 16 shots. Our
method consistently outperforms the alternatives across all
architectures. While all methods improve with more capable
architectures, the gap between our method and the second
best one (APE) remains stable.
Models
ResNet-50
ResNet-101
ViT-B/32
ViT-B/16
Zero-shot CLIP [41]
60.33
62.53
63.80
68.73
Tip-Adapter [62]
61.43
64.08
65.18
70.25
APE [68]
62.60
65.61
66.31
71.37
ProKeR (Ours)
64.45
67.39
68.12
73.25
Table 6. Average performance on 16-shot ImageNet with different
backbones.
4.5. Adressing memory limitations of cache-based
methods
In Tab. 2, we report the performance when using Random
Fourier features to alleviate the memory limitations of cache-
based methods. Using RFFs, we are able to drastically re-
duce the memory footprint of caching methods while main-
taining almost the same performance across different shots.
Our method when combined with RFFs still maintains state-
of-the-art performance.
4.6. Running times and memory requirements
Next, we report running time (train and test) for differ-
ent methods as well as the memory requirements for each
method (Tab.7). Our method is on par with Tip-Adapter
and GDA in term of speed. Note that APE runs a feature
selection step which takes additional time to run, making it
slower than the previously mentioned competition. On the
other hand, training-based methods are orders of magnitude
slower. Regarding the memory complexity, ProKeR stores
the training shots similarly to APE and Tip-Adapter. How-
ever, when using Random Fourier features, our method does
need to store additional training samples.
Methods
Overall Time
Train
Memory requirements
CoOp[67]
∼17h
✓
N × T × D
Clip-Adapter[12]
∼40min
✓
(2N + D1) × D
CrossModal-LP[29]
∼3min
✓
N × D
Standard LP[41]
∼3min
✓
N × D
Tip-adapter-F[62]
∼7min
✓
N × K + N × (K + 1) × D
Tip-Adapter[62]
2.1s
✗
N × K + N × (K + 1) × D
APE [68]
24.6s
✗
N × K + N × (K + 1) × D
GDA [55]
1.6 s
✗
2 × N × D
ProKeR (Ours)
4.7s
✗
N × K + N × (K + 1) × D
ProKeR with RFF (Ours)
4.2s
✗
N × (D + R)
Table 7. Running times on ImageNet for 16 shots. All exper-
iments are performed on a RTX A6000 GPU. For each method
we report the memory requirements. D1 is the inner dimension of
the MLP used in Clip-Adapter [12] and T is the number of text
tokens in CoOp [67]. R is the number of Fourier features used to
approximate the RBF kernel.
5. Limitations & Future Work
Based on our analysis, caching methods can be understood
as local non-parametric regressors. These methods lack a
global regularization from zero-shot CLIP which limits their
generalization ability when performing adaptation. On the
other hand, global methods may lack the flexibility when
dealing with complex data. As part of future work, we will
explore how both local and global methods can be com-
bined to benefit from the best of both worlds. Furthermore,
our formulation of caching methods as a Nadaraya-Watson
estimator offers multiple options for the choice the regular-
ization term, the metric used in the kernel, as well as the
bandwidth selection [39]. These choices constitute different
ways to reduce the bias-variance trade-off inherent to these
methods [16].
6. Conclusion
In this paper, we proposed a new theoretical understanding
of Tip-Adapter, a prominent training-free caching-based ap-
proach for LVM few-shot adaptation. Our analysis suggests
that Tip-Adapter is a local nonparametric regression that has
well-known bias limitations. We proposed multiple angles of
improvement that have shown significant increase over the
Tip-Adapter baseline. Subsequently, we demonstrate that
incorporating global information in a training-free method
can be achieved using a global regularization in a reproduc-
ing kernel Hilbert space (RKHS), which conclusively further
improves the state-of-the-art for training-free methods.
25099
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 9 页]

References
[1] Mauricio A Alvarez, Lorenzo Rosasco, Neil D Lawrence, et al.
Kernels for vector-valued functions: A review. Foundations
and Trends® in Machine Learning, 4(3):195–266, 2012. 5
[2] Hyojin Bahng, Ali Jahanian, Swami Sankaranarayanan, and
Phillip Isola. Visual prompting: Modifying pixel space to
adapt pre-trained models. arXiv preprint arXiv:2203.17274,
2022. 2
[3] Peyman Bateni, Raghav Goyal, Vaden Masrani, Frank Wood,
and Leonid Sigal. Improved few-shot visual classification. In
Proceedings of the IEEE/CVF conference on computer vision
and pattern recognition, pages 14493–14502, 2020. 5
[4] Lukas Bossard, Matthieu Guillaumin, and Luc Van Gool.
Food-101–mining discriminative components with random
forests. In Computer Vision–ECCV 2014: 13th European
Conference, Zurich, Switzerland, September 6-12, 2014, Pro-
ceedings, Part VI 13, pages 446–461. Springer, 2014. 6
[5] Andrea Caponnetto, Charles A Micchelli, Massimiliano Pon-
til, and Yiming Ying. Universal multi-task kernels. The
Journal of Machine Learning Research, 9:1615–1646, 2008.
5
[6] Guangyi Chen, Weiran Yao, Xiangchen Song, Xinyue Li,
Yongming Rao, and Kun Zhang. Plot: Prompt learning with
optimal transport for vision-language models. arXiv preprint
arXiv:2210.01253, 2022. 2
[7] Runnan Chen, Youquan Liu, Lingdong Kong, Xinge Zhu,
Yuexin Ma, Yikang Li, Yuenan Hou, Yu Qiao, and Wenping
Wang. Clip2scene: Towards label-efficient 3d scene under-
standing by clip. In Proceedings of the IEEE/CVF Conference
on Computer Vision and Pattern Recognition, pages 7020–
7030, 2023. 2
[8] Mircea Cimpoi, Subhransu Maji, Iasonas Kokkinos, Sammy
Mohamed, and Andrea Vedaldi. Describing textures in the
wild. In Proceedings of the IEEE conference on computer
vision and pattern recognition, pages 3606–3613, 2014. 6
[9] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li, and Li
Fei-Fei. Imagenet: A large-scale hierarchical image database.
In 2009 IEEE conference on computer vision and pattern
recognition, pages 248–255. Ieee, 2009. 6, 7
[10] Alex Fang, Gabriel Ilharco, Mitchell Wortsman, Yuhao Wan,
Vaishaal Shankar, Achal Dave, and Ludwig Schmidt. Data
determines distributional robustness in contrastive language
image pre-training (clip). In International Conference on
Machine Learning, pages 6216–6234. PMLR, 2022. 1
[11] Li Fei-Fei, Rob Fergus, and Pietro Perona. Learning gener-
ative visual models from few training examples: An incre-
mental bayesian approach tested on 101 object categories. In
2004 conference on computer vision and pattern recognition
workshop, pages 178–178. IEEE, 2004. 6
[12] Peng Gao, Shijie Geng, Renrui Zhang, Teli Ma, Rongyao
Fang, Yongfeng Zhang, Hongsheng Li, and Yu Qiao. Clip-
adapter: Better vision-language models with feature adapters.
arXiv preprint arXiv:2110.04544, 2021. 1, 2, 8
[13] Benyamin Ghojogh, Ali Ghodsi, Fakhri Karray, and Mark
Crowley. Reproducing kernel hilbert space, mercer’s theo-
rem, eigenfunctions, nystr\" om method, and use of kernels
in machine learning: Tutorial and survey. arXiv preprint
arXiv:2106.08443, 2021. 5
[14] Xiuye Gu, Tsung-Yi Lin, Weicheng Kuo, and Yin Cui. Open-
vocabulary object detection via vision and language knowl-
edge distillation. arXiv preprint arXiv:2104.13921, 2021.
2
[15] Ziyu Guo, Renrui Zhang, Longtian Qiu, Xianzheng Ma, Xu-
peng Miao, Xuming He, and Bin Cui.
Calip: Zero-shot
enhancement of clip with parameter-free attention. In Pro-
ceedings of the AAAI Conference on Artificial Intelligence,
pages 746–754, 2023. 6
[16] Trevor Hastie, Robert Tibshirani, Jerome H Friedman, and
Jerome H Friedman. The elements of statistical learning:
data mining, inference, and prediction. Springer, 2009. 2, 8
[17] Matthias Hein. Robust nonparametric regression with metric-
space valued output. Advances in neural information process-
ing systems, 22, 2009. 4
[18] Patrick Helber, Benjamin Bischke, Andreas Dengel, and
Damian Borth. Eurosat: A novel dataset and deep learning
benchmark for land use and land cover classification. IEEE
Journal of Selected Topics in Applied Earth Observations and
Remote Sensing, 12(7):2217–2226, 2019. 6
[19] Dan Hendrycks, Steven Basart, Norman Mu, Saurav Kada-
vath, Frank Wang, Evan Dorundo, Rahul Desai, Tyler Zhu,
Samyak Parajuli, Mike Guo, et al. The many faces of robust-
ness: A critical analysis of out-of-distribution generalization.
In Proceedings of the IEEE/CVF international conference on
computer vision, pages 8340–8349, 2021. 7
[20] Dan Hendrycks, Kevin Zhao, Steven Basart, Jacob Steinhardt,
and Dawn Song. Natural adversarial examples. CVPR, 2021.
7
[21] Chao Jia, Yinfei Yang, Ye Xia, Yi-Ting Chen, Zarana Parekh,
Hieu Pham, Quoc Le, Yun-Hsuan Sung, Zhen Li, and Tom
Duerig. Scaling up visual and vision-language representation
learning with noisy text supervision. In International confer-
ence on machine learning, pages 4904–4916. PMLR, 2021.
1, 2
[22] Hachem Kadri, Emmanuel Duflos, Philippe Preux, Stéphane
Canu, Alain Rakotomamonjy, and Julien Audiffren. Operator-
valued kernels for learning from functional response data.
Journal of Machine Learning Research, 17(20):1–54, 2016. 5
[23] Muhammad Uzair Khattak, Hanoona Rasheed, Muhammad
Maaz, Salman Khan, and Fahad Shahbaz Khan. Maple: Multi-
modal prompt learning. In The IEEE/CVF Conference on
Computer Vision and Pattern Recognition, 2023. 2
[24] Jonathan Krause, Michael Stark, Jia Deng, and Li Fei-Fei. 3d
object representations for fine-grained categorization. In Pro-
ceedings of the IEEE international conference on computer
vision workshops, pages 554–561, 2013. 6
[25] Tam Le, Truyen Nguyen, Makoto Yamada, Jose Blanchet, and
Viet Anh Nguyen. Adversarial regression with doubly non-
negative weighting matrices. Advances in Neural Information
Processing Systems, 34:16964–16976, 2021. 2
[26] Brian Lester, Rami Al-Rfou, and Noah Constant. The power
of scale for parameter-efficient prompt tuning. arXiv preprint
arXiv:2104.08691, 2021. 2
25100
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 10 页]

[27] Yangguang Li, Feng Liang, Lichen Zhao, Yufeng Cui, Wanli
Ouyang, Jing Shao, Fengwei Yu, and Junjie Yan.
Su-
pervision exists everywhere: A data efficient contrastive
language-image pre-training paradigm.
arXiv preprint
arXiv:2110.05208, 2021. 2
[28] Ziyi Lin, Shijie Geng, Renrui Zhang, Peng Gao, Gerard
De Melo, Xiaogang Wang, Jifeng Dai, Yu Qiao, and Hong-
sheng Li. Frozen clip models are efficient video learners. In
European Conference on Computer Vision, pages 388–404.
Springer, 2022. 1, 2
[29] Zhiqiu Lin, Samuel Yu, Zhiyi Kuang, Deepak Pathak, and
Deva Ramanan. Multimodality helps unimodality: Cross-
modal few-shot learning with multimodal models. In Pro-
ceedings of the IEEE/CVF Conference on Computer Vision
and Pattern Recognition, pages 19325–19337, 2023. 1, 2, 3,
7, 8
[30] Timo Lüddecke and Alexander Ecker. Image segmentation us-
ing text and image prompts. In Proceedings of the IEEE/CVF
conference on computer vision and pattern recognition, pages
7086–7096, 2022. 1, 2
[31] Subhransu Maji, Esa Rahtu, Juho Kannala, Matthew
Blaschko, and Andrea Vedaldi.
Fine-grained visual clas-
sification of aircraft. arXiv preprint arXiv:1306.5151, 2013.
6
[32] Charles A Micchelli and Massimiliano Pontil. On learning
vector-valued functions. Neural computation, 17(1):177–204,
2005. 5
[33] Elizbar A Nadaraya. On estimating regression. Theory of
Probability & Its Applications, 9(1):141–142, 1964. 2, 3
[34] Thao Nguyen, Gabriel Ilharco, Mitchell Wortsman, Sewoong
Oh, and Ludwig Schmidt.
Quality not quantity: On the
interaction between dataset design and robustness of clip. Ad-
vances in Neural Information Processing Systems, 35:21455–
21469, 2022. 1
[35] Maria-Elena Nilsback and Andrew Zisserman. Automated
flower classification over a large number of classes. In 2008
Sixth Indian conference on computer vision, graphics & image
processing, pages 722–729. IEEE, 2008. 6
[36] Yung-Kyun Noh, Masashi Sugiyama, Kee-Eung Kim, Frank
Park, and Daniel D Lee. Generative local metric learning for
kernel regression. Advances in neural information processing
systems, 30, 2017. 2, 4, 5
[37] Mark JL Orr et al. Introduction to radial basis function net-
works, 1996. 3
[38] Yassine Ouali, Adrian Bulat, Brais Matinez, and Georgios
Tzimiropoulos. Black box few-shot adaptation for vision-
language models. In Proceedings of the IEEE/CVF Interna-
tional Conference on Computer Vision, pages 15534–15546,
2023. 2
[39] Byeong Park and Berwin Turlach. Practical performance of
several data driven bandwidth selectors. Technical report,
Université catholique de Louvain, Center for Operations Re-
search and . . ., 1992. 8
[40] Omkar M Parkhi, Andrea Vedaldi, Andrew Zisserman, and
CV Jawahar. Cats and dogs. In 2012 IEEE conference on
computer vision and pattern recognition, pages 3498–3505.
IEEE, 2012. 6
[41] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya
Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry,
Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen
Krueger, and Ilya Sutskever. Learning transferable visual
models from natural language supervision. In Proceedings
of the 38th International Conference on Machine Learning,
pages 8748–8763. PMLR, 2021. 1, 2, 6, 7, 8
[42] Ali Rahimi and Benjamin Recht. Random features for large-
scale kernel machines. Advances in neural information pro-
cessing systems, 20, 2007. 6
[43] Aditya Ramesh, Mikhail Pavlov, Gabriel Goh, Scott Gray,
Chelsea Voss, Alec Radford, Mark Chen, and Ilya Sutskever.
Zero-shot text-to-image generation. In International confer-
ence on machine learning, pages 8821–8831. Pmlr, 2021.
2
[44] Benjamin Recht, Rebecca Roelofs, Ludwig Schmidt, and
Vaishaal Shankar. Do imagenet classifiers generalize to im-
agenet? In International conference on machine learning,
pages 5389–5400. PMLR, 2019. 6, 7
[45] Shuvendu Roy and Ali Etemad.
Consistency-guided
prompt learning for vision-language models. arXiv preprint
arXiv:2306.01195, 2023. 2
[46] David Ruppert and Matthew P Wand. Multivariate locally
weighted least squares regression. The annals of statistics,
pages 1346–1370, 1994. 2
[47] Jameel Hassan Abdul Samadh, Hanan Gani, Noor Hazim
Hussein, Muhammad Uzair Khattak, Muzammal Naseer, Fa-
had Khan, and Salman Khan. Align your prompts: Test-time
prompting with distribution alignment for zero-shot general-
ization. In Thirty-seventh Conference on Neural Information
Processing Systems, 2023. 2
[48] Hengcan Shi, Munawar Hayat, Yicheng Wu, and Jianfei
Cai. Proposalclip: Unsupervised open-category object pro-
posal generation via exploiting clip cues. In Proceedings of
the IEEE/CVF Conference on Computer Vision and Pattern
Recognition, pages 9611–9620, 2022. 6, 7
[49] Manli Shu, Weili Nie, De-An Huang, Zhiding Yu, Tom Gold-
stein, Anima Anandkumar, and Chaowei Xiao. Test-time
prompt tuning for zero-shot generalization in vision-language
models. Advances in Neural Information Processing Systems,
35:14274–14289, 2022. 2
[50] Julio Silva-Rodriguez, Sina Hajimiri, Ismail Ben Ayed, and
Jose Dolz. A closer look at the few-shot adaptation of large
vision-language models. arXiv preprint arXiv:2312.12730,
2023. 2, 5, 6, 7
[51] Khurram Soomro, Amir Roshan Zamir, and Mubarak Shah.
Ucf101: A dataset of 101 human actions classes from videos
in the wild. arXiv preprint arXiv:1212.0402, 2012. 6
[52] Zeyi Sun, Ye Fang, Tong Wu, Pan Zhang, Yuhang Zang, Shu
Kong, Yuanjun Xiong, Dahua Lin, and Jiaqi Wang. Alpha-
clip: A clip model focusing on wherever you want. arXiv
preprint arXiv:2312.03818, 2023. 2
[53] Vishaal Udandarao, Ankush Gupta, and Samuel Albanie. Sus-
x: Training-free name-only transfer of vision-language mod-
els. In Proceedings of the IEEE/CVF International Confer-
ence on Computer Vision, pages 2725–2736, 2023. 2, 3, 6
25101
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply. 

## [第 11 页]

[54] Mengmeng Wang, Jiazheng Xing, and Yong Liu. Actionclip:
A new paradigm for video action recognition. arXiv preprint
arXiv:2109.08472, 2021. 2
[55] Zhengbo Wang, Jian Liang, Lijun Sheng, Ran He, Zilei Wang,
and Tieniu Tan. A hard-to-beat baseline for training-free clip-
based adaptation. arXiv preprint arXiv:2402.04087, 2024. 3,
6, 7, 8
[56] Kilian Q Weinberger and Gerald Tesauro. Metric learning
for kernel regression. In Artificial intelligence and statistics,
pages 612–619. PMLR, 2007. 5
[57] Jianxiong Xiao, James Hays, Krista A Ehinger, Aude Oliva,
and Antonio Torralba. Sun database: Large-scale scene recog-
nition from abbey to zoo. In 2010 IEEE computer society
conference on computer vision and pattern recognition, pages
3485–3492. IEEE, 2010. 6
[58] Hantao Yao, Rui Zhang, and Changsheng Xu.
Visual-
language prompt tuning with knowledge-guided context op-
timization. In Proceedings of the IEEE/CVF Conference on
Computer Vision and Pattern Recognition, pages 6757–6767,
2023. 2
[59] Felix Xinnan X Yu, Ananda Theertha Suresh, Krzysztof M
Choromanski, Daniel N Holtmann-Rice, and Sanjiv Kumar.
Orthogonal random features. Advances in neural information
processing systems, 29, 2016. 6
[60] Tao Yu, Zhihe Lu, Xin Jin, Zhibo Chen, and Xinchao Wang.
Task residual for tuning vision-language models. In Proceed-
ings of the IEEE/CVF Conference on Computer Vision and
Pattern Recognition, pages 10899–10909, 2023. 2, 7
[61] Yuhang Zang, Wei Li, Kaiyang Zhou, Chen Huang, and
Chen Change Loy. Unified vision and language prompt learn-
ing. arXiv preprint arXiv:2210.07225, 2022. 2
[62] Renrui Zhang, Rongyao Fang, Wei Zhang, Peng Gao, Kun-
chang Li, Jifeng Dai, Yu Qiao, and Hongsheng Li.
Tip-
adapter: Training-free clip-adapter for better vision-language
modeling. arXiv preprint arXiv:2111.03930, 2021. 1, 2, 3, 6,
7, 8
[63] Renrui Zhang, Ziyu Guo, Wei Zhang, Kunchang Li, Xupeng
Miao, Bin Cui, Yu Qiao, Peng Gao, and Hongsheng Li. Point-
clip: Point cloud understanding by clip. In Proceedings of
the IEEE/CVF conference on computer vision and pattern
recognition, pages 8552–8562, 2022. 2
[64] Renrui Zhang, Xiangfei Hu, Bohao Li, Siyuan Huang, Hanqiu
Deng, Yu Qiao, Peng Gao, and Hongsheng Li. Prompt, gener-
ate, then cache: Cascade of foundation models makes strong
few-shot learners. In Proceedings of the IEEE/CVF Con-
ference on Computer Vision and Pattern Recognition, pages
15211–15222, 2023. 3
[65] Yabin Zhang, Wenjie Zhu, Hui Tang, Zhiyuan Ma, Kaiyang
Zhou, and Lei Zhang. Dual memory networks: A versatile
adaptation approach for vision-language models. In Proceed-
ings of the IEEE/CVF conference on computer vision and
pattern recognition, pages 28718–28728, 2024. 3
[66] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and Ziwei
Liu. Conditional prompt learning for vision-language models.
In IEEE/CVF Conference on Computer Vision and Pattern
Recognition (CVPR), 2022. 1, 2
[67] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and Ziwei
Liu. Learning to prompt for vision-language models. Interna-
tional Journal of Computer Vision, 130(9):2337–2348, 2022.
1, 2, 3, 6, 8
[68] Xiangyang Zhu, Renrui Zhang, Bowei He, Aojun Zhou, Dong
Wang, Bin Zhao, and Peng Gao. Not all features matter:
Enhancing few-shot clip with adaptive prior refinement. In
Proceedings of the IEEE/CVF International Conference on
Computer Vision, pages 2605–2615, 2023. 2, 3, 6, 7, 8
25102
Authorized licensed use limited to: Yanshan University. Downloaded on November 29,2026 at 09:37:00 UTC from IEEE Xplore. Restrictions apply.