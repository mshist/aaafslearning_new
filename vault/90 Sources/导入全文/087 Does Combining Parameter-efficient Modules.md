---
type: source
title: "全文：Does Combining Parameter-efficient Modules ImproveFew-shot Transfer Accuracy?"
paper: "[[087 Does Combining Parameter-efficient Modules]]"
source_file: "2402.15414.pdf"
chars: 50393
created: 2026-12-17
---

# 全文：Does Combining Parameter-efficient Modules ImproveFew-shot Transfer Accuracy?

> [!warning] 自动抽取
> 由收件箱导入自动抽取，未校对；公式、表格、图注可能丢失或错位。原件：`收件箱/2402.15414.pdf`

## [第 1 页]

Does Combining Parameter-efficient Modules Improve
Few-shot Transfer Accuracy?
Nader Asadi * 1 Mahdi Beitollahi * 1 Yasser Khalil 1 Yinchuan Li 1 Guojun Zhang 1 Xi Chen 1
Abstract
Parameter-efficient fine-tuning stands as the stan-
dard for efficiently fine-tuning large language and
vision models on downstream tasks. Specifically,
the efficiency of low-rank adaptation has facili-
tated the creation and sharing of hundreds of cus-
tom LoRA modules, each trained on distinct data
from various downstream tasks. In this paper, we
explore the composability of LoRA modules, ex-
amining if combining these pre-trained modules
enhances generalization to unseen downstream
tasks. Our investigation involves evaluating two
approaches: (a) uniform composition, involving
averaging upstream LoRA modules with equal
weights, and (b) learned composition, where we
learn the weights for each upstream module and
perform weighted averaging.
Our experimen-
tal results on both vision and language models
reveal that in few-shot settings, where only a
limited number of samples are available for the
downstream task, both uniform and learned com-
position methods result in better transfer accu-
racy; outperforming full fine-tuning and training
a LoRA from scratch. Moreover, in full-shot set-
tings, learned composition performs comparably
to regular LoRA training with significantly fewer
number of trainable parameters. Our research un-
veils the potential of uniform composition for en-
hancing transferability in low-shot settings, with-
out introducing additional learnable parameters.
1. Introduction
In recent years, foundation models have demonstrated their
effectiveness across a diverse set of tasks in natural lan-
guage understanding, computer vision, and other fields
(Bommasani et al., 2021). The widespread adoption of
these models, coupled with their zero-shot capability, has
*Equal contribution 1Noah’s Ark Lab, Montreal, Canada. Cor-
respondence to: Nader Asadi <nader.asadi@huawei.com>.
Preprint
Flowers
Cars
SUN397
Food101 CIFAR100
Eurosat
Dataset
0%
2%
4%
6%
8%
10%
12%
14%
16%
18%
20%
22%
24%
26%
28%
Performance relative to Classifer Tunning
5.1%
11.8%
16.0%
16.6%
24.7%
26.9%
LoRA
Full Fine-tuning
Uniform Composition
Learned Composition
Figure 1. Performance of fine-tuning strategies relative to classifier
tuning in the one-shot transfer learning setting. Both learned (blue)
and uniform (orange) composition methods mostly outperform reg-
ular LoRA (green) and full fine-tuning (red) baselines, suggesting
that the linear interpolation of pre-trained LoRA modules helps
few-shot transfer to an unseen downstream task. For each dataset,
we use each of the rest of the dataset as an upstream task. Refer to
Section 5.2 for experiment details.
spurred a trend toward standardization in training models
for new tasks. Both the training methodology, often involv-
ing transfer learning from popular foundational models, and
the model architecture itself have conformed to established
norms, typically following a few influential foundation mod-
els (Dosovitskiy et al., 2020; Chung et al., 2022; Radford
et al., 2021; Touvron et al., 2023). This standardization
has given rise to numerous publicly available fine-tuned
models, all sharing the same architecture. With the availabil-
ity of numerous fine-tuned models derived from the same
foundation model, recent studies have focused on merging
multiple fine-tuned models originating from a set of up-
stream tasks (Matena & Raffel; Choshen et al., 2022; Ram´e
et al., 2023; Davari & Belilovsky, 2023).
Simultaneously, due to the substantial computational cost
of fine-tuning foundation models, there has been a surge in
proposals for efficient adapter modules, enabling parameter-
efficient fine-tuning of these models (Lester et al., 2021; Hu
et al., 2021; Liu et al., 2022). Notably, low-rank adapta-
1
arXiv:2402.15414v1 [cs.LG] 23 Feb 2024

## [第 2 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
tion (LoRA) (Hu et al., 2021) has emerged as an efficient
fine-tuning technique. LoRA involves adding and training
lightweight modules to a frozen pre-trained model, achiev-
ing good performance on the downstream task. By alleviat-
ing high memory demands and computational costs, LoRA
has become the standard for fine-tuning Large Language
Models (LLMs), diffusion models, and vision transform-
ers across various downstream tasks (Dettmers et al., 2023;
Xu et al., 2023; Gandikota et al., 2023; Shah et al., 2023).
LoRA’s efficiency has empowered developers to create and
share custom models trained on their unique data for new
tasks, resulting in the availability of hundreds of publicly
accessible LoRA modules tailored for diverse downstream
tasks.
This paper explores the possibility of leveraging pre-trained
LoRA modules for efficient fine-tuning on a new task. In-
spired by the literature on model merging (Wortsman et al.,
2022; Choshen et al., 2022; Ilharco et al., 2022), we explore
the composability of LoRA modules, examining whether
knowledge from multiple upstream tasks can be combined
for tackling new tasks. Specifically, we aim to answer this
question: Does combining pre-trained LoRA modules en-
hance transfer accuracy on unseen tasks?
To answer this question, we adopt a few-shot transfer setting,
where we train LoRA modules on diverse upstream tasks
and subsequently evaluate various composition strategies
on a downstream task with a limited number of samples.
We evaluate two combining strategies: (a) uniform compo-
sition, where upstream LoRA modules are averaged with
equal weights, and (b) learned composition, where we learn
weights for each upstream module and perform weighted
averaging. In real-world scenarios, the upstream and down-
stream tasks can be entirely disentangled, originating from
distinct datasets, diverse domains, or even different parts
of the same dataset. To comprehensively assess the impact
of this disentanglement on the performance of composition
methods, we examine three scenarios wherein upstream
tasks are dissociated from the downstream tasks: (a) label
shift, where upstream tasks and the downstream task each
possess distinct labels from the same dataset; (b) domain
shift, involving the downstream task accessing a unique
domain from the same dataset; and (c) task shift, wherein
both upstream and downstream tasks have exclusive datasets
featuring different tasks.
Our findings in vision and language models demonstrate that
the combination of pre-trained LoRA modules enhances gen-
eralization in a few-shot setting. Specifically, both uniform
and learned composition methods yield superior transfer ac-
curacy, outperforming full fine-tuning and training a LoRA
from scratch as shown in Figure 1. Furthermore, our results
indicate that as the number of samples in the downstream
task increases, learned composition maintains performance
on par with full fine-tuning and regular LoRA training while
utilizing significantly fewer trainable parameters. Lastly, a
comparison of the learned and uniform composition reveals
that as the number of samples in the downstream task in-
creases, the performance gap between learned and uniform
composition widens, with learned composition consistently
delivering superior results.
2. Related Works
Model Merging
These studies aim to bring together sep-
arately trained models to either mimic the advantages of
multi-task learning or enhance the merged model’s perfor-
mance on new data distributions. Wortsman et al. 2022
showed that models fine-tuned with different hyperparame-
ters on the same dataset can be merged through a weighted
average, resulting in a superior-performing model. How-
ever, they didn’t explore merging models from different
tasks. Matena & Raffel focused on merging multiple fine-
tuned models derived from the same pre-trained model but
trained on diverse datasets. The merging process involves
a weighted average determined by the Fisher information
matrix. However, computing the Fisher information ma-
trix becomes computationally expensive with an increasing
number of models. Choshen et al. 2022 demonstrated that
fusing multiple fine-tuned models surpasses the original pre-
trained model in adapting to a new target domain. Ram´e
et al. 2023 took a step further, using multiple fine-tunings of
the same foundation model as initializations for parallel fine-
tunings on target tasks, showing that the averaged model
achieves the best performance in out-of-distribution (OOD)
generalization. Ilharco et al. 2022 introduced Task Vectors,
calculated by subtracting fine-tuned model weights from
their pre-trained initialization. They showed that scaled
averaging of fine-tuned models starting from a pre-trained
model creates a single multi-task model. Following the Task
Vectors idea, Davari & Belilovsky 2023 proposed a masked
averaging method to combine several fine-tuned models into
a single multi-task model.
Adapters
To address the computational and memory
challenges associated with fine-tuning foundation models,
there has been a recent emphasis on developing parameter-
efficient modules known as adapters to efficiently fine-tune
pre-trained models on downstream tasks. Early works (Re-
buffi et al., 2017; Bapna et al., 2019; Lin et al., 2020) pro-
posed to use small trainable feed-forward modules inserted
into the frozen pre-trained model. Other works (Guo et al.,
2020; Sung et al., 2021) suggested selectively fine-tuning
only a subset of parameters. Some other works (Li & Liang,
2021; Lester et al., 2021) proposed to add some learned
embeddings to the model’s input or activations to induce it
to perform a task. Hu et al. 2021 tries to make fine-tuning
more efficient by representing the weight updates with two
2

## [第 3 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
...
Uniform Composition
...
Learned Composition
Figure 2. Method overview. We start with a foundational model that has undergone LoRA fine-tuning on various tasks. During the
few-shot adaptation phase, for each layer of the model, we apply a uniform (left) or learned (right) weighted averaging over the pre-trained
upstream LoRA weights.
smaller matrices, i.e. a low-rank weight matrix with similar
input and output dimensionality as the original weight.
Adapter Composition
Due to the efficiency of parameter-
efficient fine-tuning methods, the adoption of adapter-based
techniques for fine-tuning large pre-trained models has be-
come prevalent. Therefore, recent efforts have focused on
combining multiple adapters for multi-task learning. In a
study by Ponti et al. 2023, the multi-task challenge is tack-
led by softly sharing a set of adapter parameters across tasks.
With N representing the number of adapters and T denoting
the multi-task datasets, they devise a model where N ≪T
by learning a set of adapters and a routing function. As a fol-
low up work, Caccia et al. 2023, suggests employing a multi-
head attention operation as the routing function introduced
by (Ponti et al., 2023), aiming to enhance model perfor-
mance with a slight increase in parameter count. As opposed
to these works, we aim to study the benefits of merging pre-
trained adapters for few-shot transfer to unseen downstream
tasks. Huang et al. 2023 proposes the idea of utilizing avail-
able LoRA modules to achieve adaptable performance on
unseen tasks. They use a black-box gradient-free approach
to select a handful of adapter modules from a hub of thou-
sands. Although the idea of utilizing available LoRAs is
close to the exploratory objectives of our work, their adapter
merging approach is too noisy and does not demonstrate the
effect of simple merging methods on adapters.
3. Problem Definition
Low-Rank Adaption (LoRA)
Starting from a pre-trained
model Θ0, regular fine-tuning learns a different set of param-
eters Θ for each downstream task with |Θ| = |Θ0|. Instead,
LoRA tries to learn a set of task-specific parameters ∆Θ
with a much smaller-sized set of parameters compared to
Θ0 with |∆Θ| ≪|Θ0|. Given a pre-trained weight matrix
W0 ∈Rd×c of the pre-trained model Θ0, LoRA adds a
trainable low-rank decomposition matrix ∆W as adapter
modules to the original weight matrix W0:
ˆ
W = W0 + α∆W,
where ∆W = AB⊤represents a low-rank matrix with rank
r ≪min(d, k) where A ∈Rd×r, B⊤∈Rr×c and α is a
weighting coefficient. Then finding the value of ∆Θ can
be formulated as the standard maximum-likelihood training
with cross-entropy for conditional language modeling:
max
∆Θ
X
(x,y)∈D
|y|
X
t=1
log (PΘ0+∆Θ (yt | x, y<t))
Few-shot Transfer Setup
The goal is to build a single
model, personalized for a novel domain utilizing the pre-
trained LoRA modules from upstream domains. To evaluate
the usefulness of the upstream pre-trained LoRA modules
for the downstream tasks, we consider the few-shot transfer
learning setting. Assuming that we have N distinct upstream
tasks denoted as T = {T1, ..., TN} each having a set of
trained LoRA modules. We evaluate the performance of
several merging approaches of these upstream modules on a
new unseen target domain T ′ /∈T. Each upstream domain
Tn is defined by a set of data points Xn, a set of ground truth
labels Yn, and a distribution Dn over Xn and Yn. Similarly,
the target domain T ′ is defined by a set of data points X ′,
a set of ground truth labels Y′, and a distribution D′ over
X ′ and Y′. The few-shot learning task in the target domain
consists of a very small subset of training data or support
set from D′:
SK = {(xk, yk)}K
k=1 ∼D′,
yi ∈Y′
where K represents the number of adaptation samples per
class, used to fine-tune the model on downstream task T ′.
For the evaluation, we use all of the samples in the test or
query set of the downstream dataset D′.
Objective
Assume for each upstream task Tn
∈
{T1, ..., TN}, we have a set of fine-tuned LoRA modules
denoted as ∆Wn ∈{∆W1, ..., ∆WN}. The objective is
to find a combination of the upstream LoRA modules using
the K samples in support set SK of the unseen task T ′ to
improve the performance on the query or test set. For the lan-
guage modeling experiments, we follow the procedure from
3

## [第 4 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
1
2
5
10
20
50
100
all
Samples per Class (K)
60
65
70
75
80
85
90
95
Accuracy(%)
Split-CIFAR100
Classifier Tuning
Full Fine-tuning
LoRA
Uniform Composition
Learned Composition
Figure 3. Label shift results. Few-shot transfer results with differ-
ent numbers of adaptation samples. We can observe that uniform
and learned composition methods consistently beat other baselines
with fewer number of adaptation samples.
(Raffel et al., 2020) and formulate each task as a text-to-text
problem, enabling standard maximum-likelihood training
with a cross-entropy loss.
4. Combination Methods
This section highlights different strategies for combining
pre-trained LoRA modules. Our objective is to effectively
merge these pre-trained low-rank modules, which were
originally trained on disjoint auxiliary tasks, to enhance
performance in a new unseen downstream task with a
limited number of samples. We consider two major recipes
for merging the pre-trained adapters as shown in Figure 2:
uniform and learned.
4.1. Uniform Composition
We begin with a pre-trained foundation model Θ0 that has
undergone fine-tuning with LoRA for various auxiliary tasks.
Denoting each weight matrix of the foundation model as
W0, LoRA fine-tuning adds a low-rank matrix ∆Wn for
the auxiliary task Tn. The uniform composition is con-
structed by averaging all fine-tuned LoRA modules as:
ˆ
W = W0 + 1
N
N
X
n=1
∆Wn.
4.2. Learned Composition
We also explore a more advanced learned composition
recipe that optimizes LoRA interpolation weights by
gradient-based minibatch optimization. The learned com-
position allows us to determine a specific interpolation of
LoRA modules that best suits the downstream task T ′. It’s
worth noting that this procedure requires loading all LoRA
weights into memory simultaneously. However, due to the
low dimensionality of LoRA parameters, this operation is
feasible, unlike learning interpolation parameters across
large fine-tuned models (Wortsman et al., 2022). More
specifically, we learn a weighting vector parameter v ∈RN,
where vn ∈R denotes to the n-th element of v representing
the weighting coefficient for the adapter of upstream task n
as follows:
ˆ
W = W0 +
N
X
n=1
ˆvn∆Wn,
where ˆvn =
evn
PN
j=1 evj is the softmax operation applied on
the weighting vector v. Note that both the uniform and
learned composition methods are independent of the size of
the upstream LoRA rank.
5. Experiments
Our experimental analysis aims to answer the following
question: Does combining pre-trained LoRA modules en-
hance transfer accuracy on new tasks? We first explain our
benchmark setup, then try to answer this question based on
our observations.
Dataset
# Train
Task
Setting
Spli-CIFAR100
50,000
Vision
Label Shift
PACS
1,336
Vision
Covariate Shift
CIFAR100
50,000
Vision
Task Shift
Food101
75750
Vision
Task Shift
Stanford Cars
12948
Vision
Task Shift
SUN397
108,754
Vision
Task Shift
Flowers
7,169
Vision
Task Shift
Eurosat
27,000
Vision
Task Shift
SciQ
13,679
NLP
Task Shift
CommonSense
12,102
NLP
Task Shift
QuAIL
15,000
NLP
Task Shift
ARC
7,787
NLP
Task Shift
Table 1. Summary of datasets used for each evaluation setting.
Setup
For all of the experiments, learning takes place in
three phases. The first phase is considered as pre-training of
the foundation model Θ0. For all of the vision experiments,
we considered ViT-base (Dosovitskiy et al., 2020) with a
patch-size of 32×32, pre-trained on ImageNet-21K (Ridnik
et al., 2021). For the NLP experiments, we use the pre-
trained Flan-T5 large (Chung et al., 2022); refer to the
original paper for more information. The second phase
consists of fine-tuning a set of LoRA adapters, on the set
of disjoint auxiliary tasks. We refer to this phase as the
upstream training stage. The third and final phase consists
of a few-shot adaptation to a new unseen task. For the
vision task, we focus on the image classification problem,
reporting top-1 accuracy as our evaluation metric. For the
NLP task, we focus on multi-choice question answering
problems, reporting exact match as the evaluation metric.
We summarize the datasets in Table 1.
4

## [第 5 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
1
2
5
10
20
50
all
Samples per Class (K)
30
40
50
60
70
80
Accuracy(%)
Food101
1
2
5
10
20
50
all
Samples per Class (K)
86
88
90
92
94
96
98
Accuracy(%)
Flowers
1
2
5
10
20
50
all
Samples per Class (K)
40
50
60
70
80
90
100
Accuracy(%)
Eurosat
1
2
5
10
20
50
all
Samples per Class (K)
40
50
60
70
80
90
Accuracy(%)
cifar100
Classifier Tuning
Full Fine-tuning
LoRA
Uniform Composition
Learned Composition
Figure 4. Task shift results (vision). Few-shot transfer results with different number of adaptation samples. We observe that both uniform
and learned composition methods significantly improve the performance with few number of adaptation samples, while maintaining
comparable performance against regular LoRA fine-tuning in the full-shot scenario.
Hyperparameter selection
In all our experiments, we
train LoRA with a rank of 16 for the query, key, and value
weight matrices. This practice applies to both the ViT-base
and Flan-T5 models unless stated otherwise. In our vision
experiments using the ViT-base, we warm up the classifier
head for 50 epochs at the beginning of training. For each
method, optimal hyperparameters were selected via a grid
search performed on the validation set. The selection pro-
cess was done on a per-dataset basis, where we picked the
configuration that maximized the accuracy averaged over
different settings. We report performance with the mean
and standard deviation, calculated over three random seeds.
5.1. Label Shift
We begin our study with label shift as the first scenario to
explore the benefits of uniform and learned LoRA composi-
tion under the few-show transfer setting. In this experiment,
we consider Split-CIFAR100 (Krizhevsky et al., 2009), com-
prised of 4 subsets, each containing a disjoint set of 25 labels.
We consider 3 of these as the upstream (seen) tasks, and the
4th as the downstream (unseen) task. Figure 3 demonstrates
the performance of different methods under the few shot
transfer setting. The x-axis represents the number of support
samples per class for adapting to the downstream task. We
can observe that specifically in the low data regime, with
less than 10 samples per class, the learned composition is
able to find a combination of upstream expert adapters for
the downstream task. Interestingly, even in the full-shot set-
ting, the learned composition method manages to perform
comparably to the conventional LoRA fine-tuning approach,
all while maintaining an order of magnitude fewer trainable
parameters.
5.2. Task Shift
To further explore the benefits of merging pre-trained LoRA
modules for cross-task generalization, we conducted experi-
ments under task shift for both vision and natural language
understanding domains.
Vision Results For our vision experiments, we consider us-
ing a subset of the 6 datasets, as used in previous work
(Kornblith et al., 2019).
We assessed few-shot trans-
fer accuracy across Stanford Cars (Krause et al., 2013),
5

## [第 6 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
Method
ARC-Challenge
K=1
K=2
K=3
K=4
K=5
|Θ|
Zero-shot
49.31 ±0.0
49.31 ±0.0
49.31 ±0.0
49.31 ±0.0
49.31 ±0.0
0
Full Fine-tuning
57.05 ±1.02
59.06 ±0.98
59.71 ±0.42
60.94 ±0.58
62.13 ±0.61
787M
LoRA
56.48 ±1.20
58.44 ±0.93
58.95 ±0.34
59.47 ±0.42
60.16 ±0.65
471M
Uniform Composition
59.11 ±0.0
59.11 ±0.0
59.11 ±0.0
59.11 ±0.0
59.11 ±0.0
0
Learned Composition
59.40 ±0.87
59.97 ±0.61
60.39 ±0.30
60.67 ±0.39
61.12 ±0.43
1.6K
Table 2. Task shift results (NLP). We can observe that the uniform composition method improves the transfer performance of Flan-T5
large by 9.8% in the zero-shot setting. Also, the learned composition method beats the full and LoRA fine-tuning baselines with less than
3 and 5 adaptation samples respectively. Note that |Θ| represents the number of trainable parameters.
Method
PACS (Art painting)
K=1
K=5
K=10
K=50
K=100
K=all
Classifier Tuning
46.37 ± 12.00
69.35 ± 2.50
73.02 ± 2.19
82.88 ± 0.97
84.68 ± 0.37
86.30 ± 0.24
Full Fine-tuning
50.28 ± 9.88
79.05 ± 2.83
83.45 ± 1.99
92.58 ± 0.14
93.64 ± 0.42
95.43 ± 0.98
LoRA
44.66 ± 12.00
77.51 ± 2.48
83.29 ± 1.15
91.93 ± 0.64
93.07 ± 0.85
93.88 ± 0.24
Uniform Composition
56.88± 11.02
78.73± 2.30
81.09± 1.92
86.47± 0.42
88.02± 1.21
90.06± 0.30
Learned Composition
57.21± 11.56
79.54± 2.31
81.25± 1.75
86.55± 0.80
88.43± 0.99
90.87± 0.42
Table 3. Covariate shift results. Utilizing the upstream modules from Photo (P), Cartoon (C), and Sketch (S) domains, uniform and
learned composition methods beat the performance of other baselines with less than 5 adaptation samples.
Food101 (Bossard et al., 2014), Sun397 (Xiao et al., 2010),
Eurosat (Helber et al., 2019), Flowers (Nilsback & Zisser-
man, 2008), and CIFAR100 (Krizhevsky et al., 2009). Our
task shift experiments were conducted in 6 rounds, where
each round considered one of these datasets as the down-
stream task and the others as the upstream tasks. The results
can be seen in Figure 4 for Food101, Flowers, EuroSat,
and CIFAR100 as the downstream tasks. Note that the
few-shot downstream adaptation is the third phase of our
experimental setup, with the second phase involving the
auxiliary training of upstream adapters on the remaining
datasets mentioned earlier.
From Figure 4, we can observe that the uniform composition
still improves the model’s performance when there’s very
little data available. Specifically, in all cases, uniform com-
position outperforms both LoRA and regular fine-tuning
methods when we have only 1 or 2 samples per class. On
the other hand, the learned composition not only performs
better in low-data situations but also maintains good trans-
fer performance across the entire spectrum. Interestingly,
the learned composition performs nearly as well as LoRA
fine-tuning in a scenario with plenty of data, while having a
considerably smaller number of trainable parameters. This
observation answers our initial question: pre-trained LoRA
modules on different tasks can indeed enhance the model’s
performance on new, unseen tasks.
NLP Results For the NLP experiments, we consider a
subset of CrossFit benchmark (Ye et al., 2021). We fo-
cus on multi-choice question answering problem using
SciQ (Bhakthavatsalam et al., 2021), CommonSense (Welbl
et al., 2017), QuAIL (Rogers et al., 2020), and ARC (Bhak-
thavatsalam et al., 2021) datasets. We evaluate the few-
shot transfer accuracy of Flan-T5 large, reporting the exact
match (EM) as our evaluation metric. Table 2 presents our
results on ARC dataset. We consider SciQ, CommonSense,
and QuAIL as the upstream tasks. Note that the uniform
composition method is also evaluated in zero-shot setting.
We can observe that the uniform merging of the upstream
adapters significantly improves the zero-shot performance
of the model. Additionally, the learned composition outper-
forms regular LoRA fine-tuning when less than five samples
are available for training.
5.3. Covariate Shift
We also evaluate the transferability of pre-trained LoRA
modules in covariate shift settings, where upstream tasks
and downstream tasks each have unique domains. To eval-
uate this setting, we utilize PACS dataset (Li et al., 2017),
where we consider the three upstream domains as Photo (P),
Cartoon (C), and Sketch (S); and the downstream domain as
Art Painting (A) images. The results can be found in Table 3.
We can see that our observation is consistent with previous
experiments. Uniform and learned composition methods
consistently beat all of the other baselines by a considerable
6

## [第 7 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
1
2
3
4
5
Number of Upstream Tasks (N)
72
74
76
78
80
82
84
Accuracy (%)
Classifier Tuning
Full Fine-tuning
LoRA
Uniform Composition
Learned Composition
Figure 5. Effect of scaling number of upstream tasks. The re-
sults on Food101 dataset in full-shot (K = all) scenario indicate
that, as the number of pre-trained upstream modules increases, the
learned composition of these modules significantly enhances the
model’s performance.
margin. In Appendix A.2, we also report the results on
the Sketch (S) domain as the downstream and Photo (P),
Cartoon (C), and Art Painting (A) as upstream domains.
6. Analysis
6.1. Scaling the Number of Upstream Tasks (N)
In this section, we explore how the number of pre-trained
upstream LoRA modules affects the transfer accuracy to a
new dataset under task shift setting. Figure 5 presents our
results on Food101 dataset in full-shot (K = all) scenario.
Our findings indicate that, as the number of pre-trained up-
stream modules increases, the learned composition of these
modules significantly enhances the model’s performance,
narrowing the performance gap compared to full-finetuning
even in scenarios where all data is available. Notably, when
utilizing only one upstream module, we observe a consider-
able variation in model performance. This variation stems
from differences in the usefulness of individual upstream
modules for the downstream task. Interestingly, our analysis
reveals that the performance achieved by the learned compo-
sition of all five upstream LoRA modules surpasses that of
the best individual module. This suggests that leveraging a
linear combination of LoRA modules can notably improve
transfer accuracy across diverse tasks. In Section 6.5, we
delve into how the learned composition effectively selects
relevant upstream modules, shedding further light on the
mechanism driving these improvements.
6.2. Effect of Split Size
In this section, we aim to do an ablation study on the ef-
fect of split-size in label shift setting on the performance
of composition methods. More specifically, we split the
Split-CIFAR100 dataset into 2 sets of 25 labels for the
1
3
5
15
25
Number of Splits
80
83
86
89
92
95
98
Accuracy (%)
Method
Uniform
Learned
Num Samples (K)
2
8
16
500
Figure 6. Effect of split-size. As the number of Split-CIFAR100
subsets increases in label shift setting, the performance gap be-
tween uniform and learned composition methods increases as well.
downstream task and 75 labels to allocate to the down-
stream tasks. Then, we further split those 75 labels into
N = {1, 3, 5, 15, 25} disjoint upstream tasks, and report
the results in Figure 6. We can observe that as the number
of upstream tasks increases, i.e. more LoRA modules, the
gap between learned and uniform composition increases as
well. This observation suggests that the learned composition
allows the model to find a specific interpolation of LoRA
modules that best suits the downstream task. Further, Figure
6 shows that as we increase the number of splits, the perfor-
mance of learned and uniform compositions decreases. This
can be explained by the overfitting of upstream tasks to few
labels and therefore these upstream tasks cannot generalize
to the new downstream task.
Downstream
Classes
Composition
Method
Weights of Upstream Tasks
Acc. (%)
v1−25 v26−50 v51−75 v76−100
75 - 100
uniform
0.25
0.25
0.25
0.25
95.7
learned
0.08
0.09
0.15
0.68
98.9
25 - 50
uniform
0.25
0.25
0.25
0.25
94.1
learned
0.07
0.67
0.14
0.10
96.3
15 - 40
uniform
0.25
0.25
0.25
0.25
93.8
learned
0.24
0.46
0.19
0.11
95.9
Table 4. Ablation on entangled upstream and downstream data
under label shift setting on Split-CIFAR100.
6.3. Entangling downstream and upstream tasks
In our previous experiments, we assumed that the upstream
tasks were completely independent of the downstream task.
However, in Table 4, we explore a scenario where one
or more upstream tasks have partial data relevant to the
downstream task. More specifically, we utilize the Split-
CIFAR100 dataset with 4 disjoint upstream tasks of 25
labels, where upstream tasks have access to labels 1-25,
26-50, 51-75, and 76-100 respectively. We evaluate three
7

## [第 8 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
ranges of labels for the downstream task: (a) 76-100, (b)
26-50, and (d) 15-40. Looking at the results in Table 4,
we notice a strong correlation between the similarity of the
downstream and upstream tasks and the merging weights
generated by the learned composition method. This finding
implies that the learned composition method can effectively
select upstream modules that provide the most benefit to the
downstream task.
Method
Food101
r = 4
r = 8
r = 16
r = 32
LoRA
84.21 ± 0.17
84.24 ± 0.12
84.19 ± 0.10
84.03 ± 0.10
uniform
79.64 ± 0.03
79.73 ± 0.04
79.81 ± 0.04
79.70 ± 0.04
learned
81.97 ± 0.08
82.22 ± 0.10
82.07 ±0.09
81.88 ± 0.10
Table 5. Ablation on rank. We validate the downstream accuracy
on Food101 dataset under task shift setting.
6.4. Effect of Rank (r)
So far, in the previous experiments we set the rank r = 16.
In this section, we evaluate the effect of r on the combina-
tion methods using the task shift settings. More specifically,
we compare module combination methods for a rank of 4,
8, 16, and 32. Table 5 shows that surprisingly the perfor-
mance of the LoRA baseline as well as the composition
methods are very competitive with small rank. This obser-
vation is consistent with the ablation study in LoRA rank in
the original paper (Hu et al., 2021).
6.5. Visualizing Learned Composition
This section studies the internal representation structure of
the learned LoRA composition and see if the learned compo-
sition selects the relevant upstream module. Our exploration
involves visualizing the learned vector v at each layer of
the network. At the same time, to measure the relevancy
between the downstream task and each upstream task, we
use Canonical Correlation Analysis (CKA) (Kornblith et al.,
2019) to quantify the feature similarity between pre-trained
upstream LoRA modules and the ground-truth LoRA mod-
ule of the downstream task. CKA is a widely adopted metric
for assessing feature representation similarity across layers
and models trained on diverse tasks (Ramasesh et al., 2020;
Davari et al., 2022). Given a dataset with m samples and
their representations denoted as X and Y , the linear CKA
between X and Y is expressed as:
CKA(XX⊤, Y Y ⊤) =
∥Y ⊤X∥2
F
∥X⊤X∥F ∥Y ⊤Y ∥F
Consequently, in our analysis, a high CKA value indicates
a significant similarity in representations between the up-
stream and downstream tasks at a specific layer of the net-
work. In Figure 7, we present visualizations of the learned
SUN
Cars
Euro Flower CIFAR
0
1
2
3
4
5
6
7
8
9
10
11
Layers
0.99
0.01
0.00
0.00
0.00
0.97
0.03
0.00
0.00
0.00
0.86
0.00
0.00
0.00
0.14
0.18
0.28
0.00
0.00
0.54
0.77
0.23
0.00
0.00
0.01
0.73
0.27
0.00
0.00
0.00
0.39
0.00
0.00
0.40
0.21
0.53
0.16
0.00
0.00
0.31
0.38
0.00
0.00
0.56
0.06
0.21
0.00
0.00
0.00
0.79
0.45
0.00
0.38
0.00
0.17
0.47
0.00
0.00
0.00
0.53
Learned Composition Weights
SUN
Cars
Euro Flower CIFAR
0
1
2
3
4
5
6
7
8
9
10
11
0.31
0.30
0.01
0.01
0.37
0.82
0.15
0.00
0.00
0.03
0.56
0.25
0.01
0.01
0.16
0.58
0.14
0.02
0.03
0.23
0.67
0.04
0.01
0.02
0.26
0.72
0.09
0.00
0.00
0.19
0.65
0.09
0.01
0.02
0.22
0.56
0.12
0.02
0.05
0.25
0.56
0.09
0.03
0.08
0.25
0.55
0.11
0.03
0.07
0.23
0.55
0.13
0.03
0.09
0.19
0.59
0.11
0.03
0.07
0.20
CKA Heatmap
Figure 7. Visualization of the learned composition weights v (left)
and the CKA similarity map (right) for the key weight matrix
of ViT-base. The x-axis represents the upstream LoRA module
and the y-axis represents the layer number. We can observe a
high correlation between the upstream module picked by learned
composition and the CKA similarity of upstream and downstream.
composition vectors v and the CKA heatmap for the “key”
weight matrices of attention modules across all layers of the
ViT-base model. For this analysis, Food101 serves as the
downstream task, while Stanford Cars, SUN397, Eurosat,
CIFAR100, and Flowers are selected as the upstream tasks.
The CKA values are normalized across the upstreams (x-
axis). Notably, our observations reveal a preference for
utilizing SUN397 and CIFAR100 upstream modules in the
learned composition. Intriguingly, the CKA heatmap aligns
with this pattern, indicating a higher similarity between the
feature embeddings of the upstream tasks (SUN397 and
Stanford Cars) and the Food101 downstream task. This
alignment suggests that the learned composition effectively
combines valuable information from the upstream tasks.
7. Conclusion
Our investigation into the composability of LoRA mod-
ules demonstrates their efficacy in enhancing transferability
for downstream tasks. Both uniform and learned compo-
sition approaches prove advantageous, particularly in few-
shot settings, surpassing traditional fine-tuning methods and
even outperforming training a LoRA from scratch by up to
10.23%. This research underscores the potential of uniform
composition for improving transfer accuracy in low-shot set-
tings without introducing additional learnable parameters.
8

## [第 9 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
References
Bapna, A., Arivazhagan, N., and Firat, O. Simple, scalable
adaptation for neural machine translation. arXiv preprint
arXiv:1909.08478, 2019.
Bhakthavatsalam, S., Khashabi, D., Khot, T., Mishra, B. D.,
Richardson, K., Sabharwal, A., Schoenick, C., Tafjord,
O., and Clark, P. Think you have solved direct-answer
question answering? try arc-da, the direct-answer ai2
reasoning challenge. arXiv preprint arXiv:2102.03315,
2021.
Bommasani, R., Hudson, D. A., Adeli, E., Altman, R.,
Arora, S., von Arx, S., Bernstein, M. S., Bohg, J., Bosse-
lut, A., Brunskill, E., et al. On the opportunities and risks
of foundation models. arXiv preprint arXiv:2108.07258,
2021.
Bossard, L., Guillaumin, M., and Van Gool, L. Food-101–
mining discriminative components with random forests.
In Computer Vision–ECCV 2014: 13th European Con-
ference, Zurich, Switzerland, September 6-12, 2014, Pro-
ceedings, Part VI 13, pp. 446–461. Springer, 2014.
Caccia, L., Ponti, E., Su, Z., Pereira, M., Le Roux, N., and
Sordoni, A. Multi-head adapter routing for cross-task
generalization. In Thirty-seventh Conference on Neural
Information Processing Systems, 2023.
Choshen, L., Venezian, E., Slonim, N., and Katz, Y. Fusing
finetuned models for better pretraining. arXiv preprint
arXiv:2204.03044, 2022.
Chung, H. W., Hou, L., Longpre, S., Zoph, B., Tay, Y.,
Fedus, W., Li, Y., Wang, X., Dehghani, M., Brahma,
S., et al. Scaling instruction-finetuned language models.
arXiv preprint arXiv:2210.11416, 2022.
Davari, M. and Belilovsky, E. Model breadcrumbs: Scal-
ing multi-task model merging with sparse masks. arXiv
preprint arXiv:2312.06795, 2023.
Davari, M., Asadi, N., Mudur, S., Aljundi, R., and
Belilovsky, E. Probing representation forgetting in super-
vised and unsupervised continual learning. In Proceed-
ings of the IEEE/CVF Conference on Computer Vision
and Pattern Recognition, pp. 16712–16721, 2022.
Dettmers, T., Pagnoni, A., Holtzman, A., and Zettlemoyer,
L. Qlora: Efficient finetuning of quantized llms. arXiv
preprint arXiv:2305.14314, 2023.
Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn,
D., Zhai, X., Unterthiner, T., Dehghani, M., Minderer, M.,
Heigold, G., Gelly, S., et al. An image is worth 16x16
words: Transformers for image recognition at scale. arXiv
preprint arXiv:2010.11929, 2020.
Gandikota, R., Materzynska, J., Zhou, T., Torralba, A., and
Bau, D. Concept sliders: Lora adaptors for precise control
in diffusion models. arXiv preprint arXiv:2311.12092,
2023.
Guo, D., Rush, A. M., and Kim, Y. Parameter-efficient
transfer learning with diff pruning.
arXiv preprint
arXiv:2012.07463, 2020.
Helber, P., Bischke, B., Dengel, A., and Borth, D. Eurosat:
A novel dataset and deep learning benchmark for land
use and land cover classification. IEEE Journal of Se-
lected Topics in Applied Earth Observations and Remote
Sensing, 12(7):2217–2226, 2019.
Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang,
S., Wang, L., and Chen, W. Lora: Low-rank adaptation of
large language models. arXiv preprint arXiv:2106.09685,
2021.
Huang, C., Liu, Q., Lin, B. Y., Pang, T., Du, C., and Lin, M.
Lorahub: Efficient cross-task generalization via dynamic
lora composition.
arXiv preprint arXiv:2307.13269,
2023.
Ilharco, G., Ribeiro, M. T., Wortsman, M., Gururangan, S.,
Schmidt, L., Hajishirzi, H., and Farhadi, A. Editing mod-
els with task arithmetic. arXiv preprint arXiv:2212.04089,
2022.
Kornblith, S., Shlens, J., and Le, Q. V. Do better imagenet
models transfer better? In Proceedings of the IEEE/CVF
conference on computer vision and pattern recognition,
pp. 2661–2671, 2019.
Krause, J., Stark, M., Deng, J., and Fei-Fei, L. 3d object rep-
resentations for fine-grained categorization. In Proceed-
ings of the IEEE international conference on computer
vision workshops, pp. 554–561, 2013.
Krizhevsky, A., Hinton, G., et al. Learning multiple layers
of features from tiny images. 2009.
Lester, B., Al-Rfou, R., and Constant, N. The power of scale
for parameter-efficient prompt tuning. arXiv preprint
arXiv:2104.08691, 2021.
Li, D., Yang, Y., Song, Y.-Z., and Hospedales, T. M. Deeper,
broader and artier domain generalization. In Proceedings
of the IEEE international conference on computer vision,
pp. 5542–5550, 2017.
Li, X. L. and Liang, P. Prefix-tuning: Optimizing continuous
prompts for generation. arXiv preprint arXiv:2101.00190,
2021.
Lin, Z., Madotto, A., and Fung, P. Exploring versatile gen-
erative language model via parameter-efficient transfer
9

## [第 10 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
learning. In Findings of the Association for Computa-
tional Linguistics: EMNLP 2020, pp. 441–459, 2020.
Liu, H., Tam, D., Muqeeth, M., Mohta, J., Huang, T., Bansal,
M., and Raffel, C. A. Few-shot parameter-efficient fine-
tuning is better and cheaper than in-context learning. Ad-
vances in Neural Information Processing Systems, 35:
1950–1965, 2022.
Matena, M. and Raffel, C.
Merging models with
fisher-weighted averaging,
2021.
arXiv preprint
arXiv:2111.09832.
Nilsback, M.-E. and Zisserman, A. Automated flower clas-
sification over a large number of classes. In 2008 Sixth
Indian conference on computer vision, graphics & image
processing, pp. 722–729. IEEE, 2008.
Ponti, E. M., Sordoni, A., Bengio, Y., and Reddy, S. Com-
bining parameter-efficient modules for task-level gener-
alisation. In Proceedings of the 17th Conference of the
European Chapter of the Association for Computational
Linguistics, pp. 687–702, 2023.
Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G.,
Agarwal, S., Sastry, G., Askell, A., Mishkin, P., Clark, J.,
et al. Learning transferable visual models from natural
language supervision. In International conference on
machine learning, pp. 8748–8763. PMLR, 2021.
Raffel, C., Shazeer, N., Roberts, A., Lee, K., Narang, S.,
Matena, M., Zhou, Y., Li, W., and Liu, P. J. Exploring
the limits of transfer learning with a unified text-to-text
transformer. The Journal of Machine Learning Research,
21(1):5485–5551, 2020.
Ramasesh, V. V., Dyer, E., and Raghu, M. Anatomy of
catastrophic forgetting: Hidden representations and task
semantics. arXiv preprint arXiv:2007.07400, 2020.
Ram´e, A., Ahuja, K., Zhang, J., Cord, M., Bottou, L., and
Lopez-Paz, D.
Model ratatouille: Recycling diverse
models for out-of-distribution generalization. In Inter-
national Conference on Machine Learning, pp. 28656–
28679. PMLR, 2023.
Rebuffi, S.-A., Bilen, H., and Vedaldi, A. Learning multiple
visual domains with residual adapters. Advances in neural
information processing systems, 30, 2017.
Ridnik, T., Ben-Baruch, E., Noy, A., and Zelnik-Manor, L.
Imagenet-21k pretraining for the masses. arXiv preprint
arXiv:2104.10972, 2021.
Rogers, A., Kovaleva, O., Downey, M., and Rumshisky,
A. Getting closer to ai complete question answering:
A set of prerequisite real tasks. In Proceedings of the
AAAI conference on artificial intelligence, volume 34, pp.
8722–8731, 2020.
Shah, V., Ruiz, N., Cole, F., Lu, E., Lazebnik, S., Li, Y., and
Jampani, V. Ziplora: Any subject in any style by effec-
tively merging loras. arXiv preprint arXiv:2311.13600,
2023.
Sung, Y.-L., Nair, V., and Raffel, C. A. Training neural
networks with fixed sparse masks. Advances in Neural
Information Processing Systems, 34:24193–24205, 2021.
Touvron, H., Martin, L., Stone, K., Albert, P., Almahairi,
A., Babaei, Y., Bashlykov, N., Batra, S., Bhargava, P.,
Bhosale, S., et al. Llama 2: Open foundation and fine-
tuned chat models. arXiv preprint arXiv:2307.09288,
2023.
Welbl, J., Liu, N. F., and Gardner, M.
Crowdsourc-
ing multiple choice science questions. arXiv preprint
arXiv:1707.06209, 2017.
Wortsman, M., Ilharco, G., Gadre, S. Y., Roelofs, R.,
Gontijo-Lopes, R., Morcos, A. S., Namkoong, H.,
Farhadi, A., Carmon, Y., Kornblith, S., et al. Model
soups: averaging weights of multiple fine-tuned mod-
els improves accuracy without increasing inference time.
In International Conference on Machine Learning, pp.
23965–23998. PMLR, 2022.
Xiao, J., Hays, J., Ehinger, K. A., Oliva, A., and Torralba, A.
Sun database: Large-scale scene recognition from abbey
to zoo. In 2010 IEEE computer society conference on
computer vision and pattern recognition, pp. 3485–3492.
IEEE, 2010.
Xu, C., Guo, D., Duan, N., and McAuley, J. Baize: An
open-source chat model with parameter-efficient tuning
on self-chat data. arXiv preprint arXiv:2304.01196, 2023.
Ye, Q., Lin, B. Y., and Ren, X. Crossfit: A few-shot learn-
ing challenge for cross-task generalization in nlp. arXiv
preprint arXiv:2104.08835, 2021.
10

## [第 11 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
A. Results
In this section, we provide our complete experimental results for task and domain shift settings in table format.
A.1. Task Shift Results
Method
Food101
|Θ|
K=1
K=2
K=5
K=10
K=20
K=50
K=all
Classifier Tuning
30.94± 1.62
40.21± 1.59
51.77± 0.68
58.43± 0.11
63.17± 0.16
67.52± 0.25
75.89± 0.03
0
Full Fine-tuning
32.92± 1.67
43.31± 1.47
59.29± 0.57
67.25± 0.21
72.40± 0.32
76.36± 0.20
84.23± 0.15
86M
LoRA
31.02± 1.72
41.30± 1.80
55.71± 0.54
64.40± 0.28
70.19± 0.14
75.27± 0.19
83.76± 0.64
0.88M
Uniform Composition
33.71± 0.26
47.50± 0.37
60.06± 0.50
65.50± 0.12
69.33± 0.06
72.78± 0.23
79.93± 0.04
0
Learned Composition
36.09± 0.24
49.88± 0.50
63.03± 0.61
68.37± 0.49
72.03± 0.79
76.26± 0.57
82.31± 0.49
108
Method
Eurosat
|Θ|
K=1
K=2
K=5
K=10
K=20
K=50
K=all
Classifier Tuning
43.88± 1.62
58.27± 0.83
70.98± 1.48
75.50± 0.23
78.32± 1.00
85.78± 0.28
95.72± 0.05
0
Full Fine-tuning
53.14± 3.39
68.58± 0.78
83.41± 0.13
87.65± 0.35
92.56± 0.10
95.37± 0.34
98.84± 0.03
86M
LoRA
44.37± 2.03
58.21± 0.14
72.29± 1.76
76.96± 0.44
80.05± 0.64
88.54± 0.40
98.37± 0.02
0.88M
Uniform Composition
52.20± 4.02
66.86± 3.30
80.23± 0.42
82.24± 0.41
85.32± 0.59
90.76± 0.20
96.68± 0.30
0
Learned Composition
55.68± 4.24
70.53± 3.47
85.16± 0.66
87.50± 0.71
91.13± 0.27
95.21± 0.12
98.05± 0.46
108
Method
Flowers
|Θ|
K=1
K=2
K=5
K=10
K=20
K=50
K=all
Classifier Tuning
87.49± 0.82
90.09± 0.67
93.85± 0.73
95.45± 0.22
95.45± 0.22
95.45± 0.22
95.62± 0.07
0
Full Fine-tuning
89.23± 0.41
93.26± 0.85
97.22± 0.38
98.02± 0.19
98.02± 0.19
98.02± 0.19
98.42± 0.02
86M
LoRA
87.83± 1.09
90.63± 0.80
95.24± 0.49
96.97± 0.21
96.97± 0.21
97.07± 0.26
97.55± 0.04
0.88M
Uniform Composition
91.29± 0.21
94.35± 0.59
96.46± 0.53
97.40± 0.19
97.37± 0.17
97.39± 0.17
97.63± 0.07
0
Learned Composition
91.95± 0.46
94.80± 0.58
96.86± 0.50
97.75± 0.11
97.75± 0.11
97.81± 0.09
98.08± 0.08
108
Method
CIFAR100
|Θ|
K=1
K=2
K=5
K=10
K=20
K=50
K=all
Classifier Tuning
41.37± 1.00
50.71± 2.17
60.69± 0.41
66.54± 0.16
69.86± 0.19
72.69± 0.09
77.70± 0.02
0
Full Fine-tuning
46.74± 0.80
59.93± 1.53
74.53± 0.92
82.26± 0.37
85.26± 0.25
86.73± 0.22
89.97± 0.04
86M
LoRA
41.59± 0.92
51.92± 2.17
65.37± 0.68
75.59± 0.18
80.93± 0.29
84.36± 0.18
89.76± 0.06
0.88M
Uniform Composition
49.65± 0.39
59.20± 1.61
68.81± 0.44
74.02± 0.28
76.48± 0.23
78.77± 0.18
81.95± 0.46
0
Learned Composition
51.60± 0.65
62.51± 2.02
72.74± 0.41
77.54± 1.27
80.30± 0.61
81.82± 0.59
84.64± 0.74
108
Table 6. Task shift results. Here K represents the number of training samples for each class and |Θ| presents the total number of trainable
parameters excluding the classifier head.
A.2. Covariate Shift Results
A.3. Visualization of Learned Composition Weights
In Figure 8, we present visualizations of the learned composition vectors v and the CKA heatmap for the “query” and
“value” weight matrices of attention modules across all layers of the ViT-base model. For this analysis, Food101 serves as
the downstream task, while Stanford Cars, SUN397, Eurosat, CIFAR100, and Flowers are selected as the upstream tasks.
The CKA values are normalized across the upstreams (x-axis).
11

## [第 12 页]

Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?
Method
Domain shift (Sketch)
|Θ|
K=1
K=5
K=10
K=50
K=100
K=all
Classifier Tuning
35.41 ± 2.93
48.15 ± 2.91
51.29 ± 1.30
56.69 ± 1.22
65.18 ± 1.95
69.55 ± 0.58
0
Full Fine-tuning
42.58 ± 1.27
60.04 ± 0.92
66.37 ± 4.64
83.22 ± 1.51
87.00 ± 0.29
95.07 ± 0.07
86M
LoRA
40.72 ± 3.63
52.69 ± 4.15
56.64 ± 6.02
70.82 ± 6.51
77.96 ± 1.21
88.98 ± 0.06
0.88M
Uniform Composition
49.09 ± 3.60
58.60 ± 4.11
63.14 ± 1.30
69.51 ± 1.10
72.95 ± 1.33
80.38 ± 0.11
0
Learned Composition
49.34 ± 3.85
61.11 ± 4.01
63.31 ± 1.86
71.63 ± 0.48
74.78 ± 0.96
81.06 ± 0.22
108
Method
Domain shift (Art painting)
|Θ|
K=1
K=5
K=10
K=50
K=100
K=all
Classifier Tuning
46.37 ± 12.00
69.35 ± 2.50
73.02 ± 2.19
82.88 ± 0.97
84.68 ± 0.37
86.30 ± 0.24
0
Full Fine-tuning
50.28 ± 9.88
79.05 ± 2.83
83.45 ± 1.99
92.58 ± 0.14
93.64 ± 0.42
95.43 ± 0.98
86M
LoRA
44.66 ± 12.00
77.51 ± 2.48
83.29 ± 1.15
91.93 ± 0.64
93.07 ± 0.85
93.88 ± 0.24
0.88M
Uniform Composition
56.88± 11.02
78.73± 2.30
81.09± 1.92
86.47± 0.42
88.02± 1.21
90.06± 0.30
0
Learned Composition
57.21± 11.56
79.54± 2.31
81.25± 1.75
86.55± 0.80
88.43± 0.99
90.87± 0.42
108
Table 7. Covariate shift results. Here K represents the number of training samples for each class and |Θ| presents the total number of
trainable parameters excluding the classifier head.
SUN
Cars
Euro Flower CIFAR
0
1
2
3
4
5
6
7
8
9
10
11
Layers
0.41
0.00
0.00
0.00
0.59
1.00
0.00
0.00
0.00
0.00
0.82
0.00
0.00
0.00
0.18
0.91
0.00
0.00
0.00
0.09
0.44
0.10
0.00
0.00
0.46
0.76
0.00
0.00
0.00
0.24
0.56
0.22
0.00
0.22
0.00
0.27
0.14
0.00
0.56
0.03
0.47
0.00
0.00
0.50
0.03
0.09
0.21
0.00
0.30
0.40
0.43
0.13
0.00
0.00
0.45
0.66
0.00
0.00
0.00
0.34
Query
SUN
Cars
Euro Flower CIFAR
0
1
2
3
4
5
6
7
8
9
10
11
0.64
0.00
0.00
0.00
0.36
0.69
0.31
0.00
0.00
0.00
0.92
0.02
0.00
0.00
0.06
0.97
0.00
0.00
0.00
0.03
1.00
0.00
0.00
0.00
0.00
0.38
0.00
0.00
0.29
0.33
0.88
0.00
0.00
0.12
0.00
0.00
0.01
0.00
0.39
0.61
0.67
0.00
0.00
0.30
0.04
0.53
0.00
0.00
0.00
0.47
0.75
0.00
0.00
0.00
0.25
1.00
0.00
0.00
0.00
0.00
Value
Learned Composition Weights
(a)
SUN
Cars
Euro Flower CIFAR
0
1
2
3
4
5
6
7
8
9
10
11
0.21
0.20
0.19
0.20
0.20
0.44
0.25
0.02
0.02
0.26
0.37
0.27
0.08
0.08
0.20
0.48
0.14
0.05
0.09
0.24
0.39
0.11
0.05
0.08
0.37
0.43
0.15
0.05
0.09
0.27
0.52
0.06
0.05
0.08
0.30
0.66
0.12
0.02
0.07
0.13
0.71
0.07
0.01
0.03
0.17
0.70
0.10
0.01
0.03
0.15
0.61
0.12
0.02
0.06
0.19
0.60
0.12
0.02
0.07
0.20
Query
SUN
Cars
Euro Flower CIFAR
0
1
2
3
4
5
6
7
8
9
10
11
0.30
0.30
0.02
0.01
0.36
0.79
0.17
0.00
0.00
0.04
0.53
0.26
0.02
0.02
0.17
0.54
0.15
0.03
0.04
0.24
0.64
0.05
0.01
0.02
0.28
0.69
0.10
0.00
0.01
0.21
0.62
0.11
0.02
0.03
0.23
0.53
0.13
0.03
0.06
0.26
0.53
0.10
0.03
0.09
0.25
0.51
0.12
0.04
0.09
0.24
0.51
0.14
0.04
0.10
0.20
0.55
0.12
0.03
0.09
0.21
Value
Layer-wise CKA Heatmap
(b)
Figure 8. Visualization of the learned composition weights v (a) and the CKA similarity map (b) for the Query and Value weight matrix
of ViT-base. Here, the x-axis represents the upstream LoRA module and the y-axis represents the layer number. We can observe a high
correlation between the upstream module picked by learned composition and the CKA similarity of upstream and downstream tasks.
12