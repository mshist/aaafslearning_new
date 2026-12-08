---
type: source
title: "全文：Prompt, Generate, Then Cache: Cascade of Foundation Models Makes Strong Few-Shot Learners"
paper: "[[063 Prompt, Generate, Then Cache Cascade of]]"
source_file: "科研/第三周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners.pdf"
chars: 53758
created: 2026-11-29
---

# 全文：Prompt, Generate, Then Cache: Cascade of Foundation Models Makes Strong Few-Shot Learners

> [!warning] 自动抽取
> 由 `tools/ingest_batch.py` 从原件抽取，未校对；公式、表格、图注可能丢失或错位。原件：`科研/第三周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners.pdf`

## [第 1 页]

Prompt, Generate, then Cache:
Cascade of Foundation Models makes Strong Few-shot Learners
Renrui Zhang∗2,3, Xiangfei Hu∗3, Bohao Li3, Siyuan Huang3, Hanqiu Deng3
Yu Qiao3, Peng Gao†1,3, Hongsheng Li2,4
1Shenzhen Institute of Advanced Technology, Chinese Academy of Science
2CUHK MMLab
3Shanghai Artiﬁcial Intelligence Laboratory
4CPII under InnoHK
{zhangrenrui, huxiangfei, gaopeng}@pjlab.org.cn
hsli@ee.cuhk.edu.hk
Abstract
Visual recognition in low-data regimes requires deep neural
networks to learn generalized representations from limited
training samples.
Recently, CLIP-based methods have
shown promising few-shot performance beneﬁted from the
contrastive language-image pre-training. We then question,
if the more diverse pre-training knowledge can be cascaded
to further assist few-shot representation learning. In this
paper, we propose CaFo, a Cascade of Foundation models
that incorporates diverse prior knowledge of various pre-
training paradigms for better few-shot learning. Our CaFo
incorporates
CLIP’s
language-contrastive
knowledge,
DINO’s vision-contrastive knowledge, DALL-E’s vision-
generative knowledge, and GPT-3’s language-generative
knowledge. Speciﬁcally, CaFo works by ‘Prompt, Generate,
then Cache’. Firstly, we leverage GPT-3 to produce textual
inputs for prompting CLIP with rich downstream linguistic
semantics. Then, we generate synthetic images via DALL-E
to expand the few-shot training data without any manpower.
At last, we introduce a learnable cache model to adaptively
blend the predictions from CLIP and DINO. By such col-
laboration, CaFo can fully unleash the potential of different
pre-training methods and unify them to perform state-of-
the-art for few-shot classiﬁcation.
Code is available at
https://github.com/ZrrSkywalker/CaFo.
1. Introduction
Convolutional neural networks [44] and transform-
ers [68] have attained great success on a wide range of vi-
sion tasks with abundant datasets [15]. Instead, for some
data-deﬁcient and resource-ﬁnite scenarios, few-shot learn-
ing [63,70] also becomes a research hotspot, where the net-
∗Equal contribution. † Corresponding author

/$.1.
."
 .#


/$.1.
."
 .#

%$.
 $&-
 %%2!
!0/31 23
!0/31 23
$#/#1 3#
0"1
 "/&4"&%=#0/31"23-5%
 /06.%$&%
!-2-0/=&%/%1"3-5%
 /06.%$&%
!-2-0/=#0/31"23-5%
 /06.%$&%

%!
$%%#&
$"# -
#./23
$#/#1 3#
 % 3
 
"0$
.00-2
.&-#4

 .#
-..&0
-%&!2
 "/&4"&%=&%/%1"3-5%
 /06.%$&%
Figure 1. The Cascade Paradigm of CaFo. We adaptively incor-
porate the knowledge from four types of pre-training methods and
achieve a strong few-shot learner.
works are constrained to learn from limited images with
annotations.
Many previous works have been proposed
in this ﬁeld to enhance model’s generalization capability
by meta learning [20, 71], metric learning [74], and data
augmentation [31, 73].
Recently, CLIP [57] pre-trained
by large-scale language-image pairs shows favorable zero-
shot transfer ability for open-vocabulary visual recogni-
tion. The follow-up CoOp [83], CLIP-Adapter [24] and
Tip-Adapter [76] further extend it for few-shot classiﬁca-
tion and achieve superior performance on various down-
stream datasets. This indicates that, even if the few-shot
training data is insufﬁcient, the large-scale pre-training has
endowed the network with strong representation ability,
which highly beneﬁts the few-shot learning on downstream
domains.
Now that there exist various self-supervisory
paradigms besides CLIP, could we adaptively integrate their
pre-learned knowledge and collaborate them to be a better
15211
2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
979-8-3503-0129-8/23/$31.00 ©2023 IEEE
DOI 10.1109/CVPR52729.2023.01460
2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) | 979-8-3503-0129-8/23/$31.00 ©2023 IEEE | DOI: 10.1109/CVPR52729.2023.01460
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 2 页]

few-shot learner?
To tackle this issue, we propose CaFo, a Cascade of
Fooundation models blending the knowledge from mul-
tiple pre-training paradigms with a ‘Prompt, Generate,
then Cache’ pipeline.
As shown in Figure 1, we in-
tegrate CLIP [57], DINO [7], DALL-E [58], and GPT-
3 [4] to provide four types of prior knowledge for CaFo.
Therein, CLIP [57] is pre-trained to produce paired fea-
tures in the embedding space for every image and its de-
scriptive text.
Guided by texts with different categor-
ical semantics, CLIP [57] can well classify the images
aided by language-contrastive knowledge.
DINO fol-
lows contrastive self-supervised learning [7] to match the
representations between two transformations of one same
image, which is expert at distinguishing different images
with vision-contrastive knowledge. Similar to CLIP [57],
DALL-E [58] is also pre-trained by image-text pairs but
learns to predict the encoded image tokens based on the
given text tokens. Conditioned on the input text, DALL-
E [58] could leverage the vision-generative knowledge to
create high-quality synthetic images in a zero-shot manner.
Pre-trained by large-scale language corpus, GPT-3 [4] takes
a few hand-written templates as input, and autoregressively
generates human-like texts, which contain rich language-
generative knowledge. Therefore, the four models have
distinctive pre-training goals and can provide complemen-
tary knowledge to assist the few-shot visual recognition.
In detail, we cascade them by three steps.: 1) Prompt.
We adopt GPT-3 [4] to produce textual prompts for CLIP
based on a few hand-written templates. These prompts with
richer language knowledge are fed into CLIP’s textual en-
coder.
2) Generate.
We adopt DALL-E [58] to gener-
ate additional training images for different categories based
on the domain-speciﬁc texts, which enlarges the few-shot
training data, but costs no extra manpower for collection
and annotation. 3) Cache. We utilize a cache model to
adaptively incorporate the predictions from both CLIP [57]
and DINO [7]. Referring to Tip-Adapter [76], we build
the cache model with two kinds of keys respectively for
the two pre-trained models. Regarding zero-shot CLIP as
the distribution baseline, we adaptively ensemble the pre-
dictions of two cached keys as the ﬁnal output. By only
ﬁne-tuning the lightweight cache model via expanded train-
ing data, CaFo can learn to fuse diverse prior knowledge
and leverage their complementary characteristics for better
few-shot visual recognition.
Our main contributions are summarized as follows:
• We propose CaFo to incorporate the prior knowledge
learned from various pre-training paradigms for better
few-shot learning.
• By collaborating CLIP, DINO, GPT-3 and DALL-E,
CaFo utilizes more semantic prompts, enriches the
limited few-shot training data, and adaptively ensem-
bles diverse predictions via the cache model.
• We conduct thorough experiments on 11 datasets for
few-shot classiﬁcation, where CaFo achieves state-of-
the-art without using extra annotated data.
2. Related Work
Pre-training of Vision Models.
With the breakthroughs
in deep learning models [18, 35, 48], most modern vision
models are based on the paradigm of pre-training on Ima-
geNet [15] and ﬁne-tuning on downstream tasks [34]. Pre-
trained models have shown promising adaptability for var-
ious downstream tasks, such as object detection [46], se-
mantic segmentation [9], and 3D recognition [8, 22, 23, 29,
77, 80, 81].
To improve the representation capability by
overcoming the constraints of annotation, self-supervised
pre-training has attracted wide attention using large-scale
unlabeled datasets
[42]. Self-supervised learning is ini-
tialized by pretext tasks, such as image restoration from
corruption [25, 32, 55, 69], pseudo labels [17, 53] and clus-
tering [5]. Recently, contrast learning, which learns rep-
resentations by contrasting positive pairs against negative
pairs, has gotten well studied for diverse visual represen-
tation learning [7, 10, 11, 28, 33, 67]. Besides, language-
supervised visual pre-training emerges as a novel paradigm
closer to natural visual understanding [2,51,59,62], among
which CLIP [57] obtains powerful zero-shot transferability
by contrastive pre-training on image-text pairs. In addition,
vision-language pre-training can also promote the zero-shot
image generation from text. Open generative models, such
as DALL-E [58] and CogView [16] pre-trained on large-
scale image-text pairs are able to generate images with di-
verse contents by given texts.
In this paper, CaFo cas-
cades three visual pre-training models, CLIP, DINO [7],
and DALL-E-mini [14], which contributes to better few-
shot learning capacity.
Language-assisted Vision Models.
As different form of
data, linguistic knowledge normally contains complemen-
tary knowledge to images.
For vision-language models,
several works [4,26,57] have showed the format of prompts
would highly affect the accuracy on vision tasks.
Thus,
prompt engineering is worth putting in great effort. Some
efforts [39,60,79,84] utilize learnable textual inputs and op-
timize them during training. Other works [50, 56] propose
to leverage linguistic knowledge pre-trained from large lan-
guage models to generate prompts for each visual category,
which enhances vision-language models without any addi-
tional training or labeling. Our CaFo refers to CuPL [56] to
produce semantic-rich texts by GPT-3 [4] to prompt CLIP
for better text-image alignment.
15212
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 3 页]

Few-shot Learning.
Few-shot learning highly relies on
the transferability of the trained neural networks. From the
perspective of distance measurement, some metric learning
methods learn a metric space by computing the distances
from the instances to new categories [63, 65, 70].
Also,
meta-learning is proposed to improve the few-shot adapta-
tion ability of the models by ﬁnding a set of initialized pa-
rameters that can rapidly adapt to novel domains [12,21,40,
45]. More recently, with the vision-language pre-training
model CLIP [57] exhibiting strong zero-shot adaptation per-
formance, several efforts have started to ﬁnd efﬁcient strate-
gies to adapt it to downstream few-shot datasets. CoOp [83]
is proposed as a prompt tuning adaptation method by op-
timizing a set of learnable prompt tokens. Subsequently,
to inject textual branch with visual signals, CoCoOp [85]
and VT-CLIP [79] propose to train a intermediate network
to generate image tokens as conditional inputs for the tex-
tual vectors.
Referring to adapters [38] in natural lan-
guage processing, CLIP-Adapter [24] is introduced to ﬁne-
tune CLIP by applying lightweight residual-style adapters.
Tip-Adapter [76] is then proposed as a training-free adap-
tion method with a constructed key-value cache model. It
can also be regarded as a better initialization of CLIP-
Adapter with much faster convergence when ﬁne-tuning.
CALIP [30] proposes a parameter-free attention to enhance
CLIP in a zero-shot manner, and its parametric solution
further attains higher few-shot accuracy. SuS-X [66] con-
structs a dynamic support set and extends Tip-Adapter by
leveraging image-text distances. Besides, many follow-up
works [39, 47, 66, 75, 78, 82, 86] have also been proposed
for further adapting CLIP to various vision tasks. Different
from all existing methods, we integrate other powerful pre-
training paradigms with CLIP and collaborate them with
customized pipelines.
3. Cascade of Foundation Models
In this section, we ﬁrst brieﬂy revisit four types of pre-
training paradigms in CaFo. Then, we speciﬁcally introduce
how we cascade them by ‘Prompt, Generate, then Cache’.
3.1. Different Pre-training Paradigms
Contrastive Vision-Language Pre-training.
The se-
ries [10] of contrastive learning between vision and lan-
guage learn to map the two modalities into the same em-
bedding space via a contrastive loss. Driven by web-scale
datasets, e.g., 400 million for CLIP [57] and 1.8 billion for
ALIGN [41], the basic pre-training target is to minimize the
embedding distances of images and their textual descrip-
tions, while maximize those unpaired ones. By the cross-
modal alignment, we can discriminate images of different
categorizes by the texts with different semantics. We de-
note such learned prior as language-contrastive knowledge
0.1
 %#"$&
 !-/
$1%B%b "##c4==3A423.O
$"5
%1-
2"0%"
3"##.5
 !3".0.0- "5&-13.&4
!=D&%6E=C2-.6B2/E%b "##cO

-=0BE>2&%44E1%A/=C@4.0AF
%B%24F%6->=26BE.%@ANNN
-=04==3A423.%?C%-@C>.-
5%55%4D2B1/C@@EA326NNN
-=04==3A423.%/=C@4.00.-
5%55%4D2B1/C@NNN

P^TR`TS Q^VU]`_M a
&%>B2=6=/%625%0.=/%b "##cM
"0-6"-&
1//"0%4
Figure 2. Prompt with GPT-3 [4]. As the ﬁrst step in CaFo, we
utilize the pre-trained GPT-3 to produce prompts with rich linguis-
tic semantics for CLIP’s textual encoder.
and adopt CLIP as the representative model for such pre-
training method.
Contrastive Vision Pre-training.
As the traditional
self-supervised learning methods, vision-contrastive mod-
els [10] focus on the discrimination between different im-
ages. Normally, the positive pairs to be drawn close are
two transformations of the same image, while the opti-
mization of negative pairs [27] is optional, which can be
replaced by a momentum encoder [33] or cluster assign-
ments [6].
Recent works reveal that we can learn self-
supervised features without negative pairs between im-
ages [7,28]. Given the strong linear classiﬁcation capacity,
the pre-trained DINO [7] is adopted here to provide vision-
contrastive knowledge for collaboration.
Generative Language Pre-training.
With 175 billion
parameters, the large-scale pre-trained GPT-3 [4] is pow-
erful to produce human-like texts with diverse contents and
incredible quality. Taking as input a few designed language
commands, GPT-3 is able to output prompts with rich lin-
guistic semantics for vision-language models. CLIP uti-
lizes handcrafted templates as prompts, e.g., “a photo of a
[CLASS]”, which however lacks sufﬁcient textual seman-
tics to align with input images. We thus leverage GPT-3 to
produce CLIP’s prompts to better align with visual informa-
tion from images.
Generative
Vision-Language
Pre-training.
Learned
from millions of image-caption pairs, the DALL-E series
can generate language-conditioned images in a zero-shot
manner. They are pre-trained to autoregressively predict
the encoded image tokens from the textual tokens of the
captions. With such language-generative knowledge, the
pre-trained DALL-E can be viewed as a free lunch to en-
large the training data without any manpower. Considering
publicity, we select DALL-E-mini [14] as the representative
among DALL-E models.
15213
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 4 页]

%
/-.0.
.&
%
!%%6"
# ! ""$
@>Q
AMC
N>FA>
O>??DQ
-
-
-
-

!$&-
 %$.
 %01!&
-".#$/
!"%$ -#$&
/.&
=O>DFDFC 5E>CBP2
6 =O>DFDFC 3>QBCMODBP
1.
 
 
4BFBO>QBA 5E>CBP
.#-%0
.$%./
0.&
/.1&"&2
!
!%#&
 "$!#&
-
-
-
-
?=@#1314/51
?>@ /021
Figure 3. Generate via DALL-E [58], then Cache by CLIP [57] and DINO [7]. We adopt DALL-E to generate synthetic images to
expand the limited few-shot training samples. Then, we construct the cache model with two kinds of keys to adaptively fuse the knowledge
from CLIP and DINO.
3.2. Prompt, Generate, then Cache
To cascade different pre-training paradigms, we intro-
duce CaFo with a pipeline of ‘Prompt, Generate, then
Cache’, which respectively unleashes the powers of differ-
ent self-supervised knowledge.
Prompt with GPT-3.
Under the N-way K-shot settings,
we have the few-shot training images IN,K with labels
LN,K that contain K samples for each N categories. As
shown in Figure 2 (1), for N categories, we adopt a uniﬁed
series of templates as the language command for GPT-3 [4],
e.g., “What a [CLASS] looks like?”, “How can you identify
a [CLASS]?”, and “A caption of an image of a [CLASS]:”.
We denote the created prompts for N categories as PN, for-
mulated as
PN = GPT-3(Commands).
(1)
Then, we adopt PN as the input of CLIP’s textual encoder.
Further, for some downstream data with specialized cate-
gories, we can customize the language commands for pro-
ducing prompts with more domain-speciﬁc semantics. For
example, in OxfordPets [54] dataset of pet images, we adopt
the input of GPT-3 as “This is a pet bulldog, it has thin neck,
short face, ﬂoppy ears. It’s coat is short, straight, and in
brindle color. This is a pet [CLASS],”. Based on that, GPT-
3 continues to describe more details of the [CLASS] pet.
Generate via DALL-E
Via the zero-shot DALL-E [14],
we generate synthesis images to enrich our limited train-
ing images IN,K, as shown in Figure 3 (2). For different
categories, we adopt a simple template, e.g., “a photo of
a [CLASS].”. After the generation, we utilize CLIP to ﬁl-
ter the top-K′ best-quality images as the newly-expanded
training samples for each category. Then, we obtain the N-
category (K + K′)-sample training images, formulated as
IN,(K+K′) = {DALL-E(TN), IN,K}, ,
(2)
where TN denotes the N-category textual inputs. We keep
K′ comparable with K to ensure the synthesis quality and
also preserve the low-data regimes.
By the pre-trained
language-generative knowledge, the data expansion is to-
tally zero-shot, which requires no manpower to collect or
annotate the data, and alleviates the data deﬁciency issue
inherently for few-shot learning.
Cache by CLIP and DINO.
We construct a key-value
cache model for adaptive knowledge ensemble. Different
from Tip-Adapter [76] only adapting CLIP, our cache model
contains the pre-learned knowledge from both CLIP and
DINO by caching two kinds of keys. Speciﬁcally in Fig-
ure 3 (3), we ﬁrst utilize CLIP and DINO to independently
extract visual features of the few-shot training images, for-
mulated as
FCLIP = CLIPvis(IN,(K+K′));
(3)
FDINO = DINO(IN,(K+K′)),
(4)
where CLIPvis denotes the CLIP’s visual encoder and
FCLIP, FDINO ∈RN(K+K′)×C. Besides the two keys, we
convert the few-shot training labels into one-hot encodings
Lonehot ∈RN(K+K′)×N, and regard them as the same val-
ues for both keys. During training, we follow Tip-Adapter
that only enables the cached keys in the adapter to be learn-
able and keeps the pre-trained models frozen.
15214
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 5 页]

 "#
$/0 %
&!-"#.
/-B
0>3
?-=0-
@-..4B
24=> 16354
EOMR
FMPQ

P%N
D S
2! $
D S
2 "#
?! $
? "#
?&%
"$! #
"$! #
! $
C! $
C "#
&=A16.510 5>34BA
!"%$ -#$&
Figure 4. Adaptive Inference with Cache Model. We regard the test image as a query and retrieves CLIP and DINO’s knowledge from
the corresponding two keys in the cache model. Then, we calculate the distribution similarities between different classiﬁcation logits for
adaptive ensemble.
3.3. Adaptive Inference
For a test image in Figure 4, we ﬁrst extract its two
visual features fCLIP, fDINO ∈R1×C and regard them as
queries to retrieve diverse knowledge from the cache model.
Then, we could acquire three predicted classiﬁcation log-
its pZS, pCLIP, pDINO ∈R1×N, which are respectively from
CLIP’s zero-shot alignment and the two keys of cache
model. We formulate them as
pZS = fCLIP CLIPtex(PN)T ;
(5)
pCLIP = ϕ(fCLIPF T
CLIP) Lonehot;
(6)
pDINO = ϕ(fDINOF T
DINO) Lonehot,
(7)
where CLIPtex represents CLIP’s textual encoder, PN de-
notes GPT-3’s created prompts, and fCLIPF T
CLIP denotes the
query-key afﬁnity matrix of the CLIP’s keys, analogous to
DINO’s. ϕ(x) = exp(−β · (1 −x)) serves as a non-linear
modulator to control the sharpness of afﬁnity matrix.
As the language-contrastive pZS is pre-trained by 400
million data and can perform strong zero-shot transfer abil-
ity, we regard pZS as the prediction baseline and calculate
the weights of pCLIP, pDINO for ensemble based on their dis-
tribution similarity with pZS. By this, we can suppress some
obviously false category possibilities in pCLIP, pDINO and
also amplify the moderately correct ones during ensemble.
Firstly, we respectively normalize the scales of three clas-
siﬁcation logits into -1∼1 by their each mean and standard
deviation. We then calculate the distribution similarities as
the ensemble weights for the two logits of the cache as
wCLIP = pCLIP pT
ZS; wDINO = pDINO pT
ZS.
(8)
Finally, we adopt the softmax function to normalize the
weights and obtain the ﬁnal ensemble logits as
pen = pZS +

i
pi · softmax(wi),
(9)
where i ∈{CLIP, DINO}. By such similarity-based en-
semble, pen can adaptively fuse the prior knowledge learned
by CLIP and DINO’s pre-training and achieve stronger few-
shot image classiﬁcation.
4. Experiments
4.1. Settings
Datasets.
We conduct few-shot experiments on 11 pub-
licly
available
datasets:
ImageNet
[15],
Standford-
Cars [43], UCF101 [64], Caltech101 [19], Flowers102 [52],
SUN397 [72], DTD [13], EuroSAT [36], FGVCAir-
craft [49], OxfordPets [54], and Food101 [3]. We follow
Tip-Adapter [76] to train CaFo with 1, 2, 4, 8, 16 shots and
test on the full test set. As we adopt DALL-E to generate
training images in a zero-shot manner, we can train CaFo
only by the generated images and report its zero-shot per-
formance without few-shot training set.
Implementation.
Our CaFo integrates the knowledge
from pre-trained CLIP [57], DINO [7], DALL-E [58], and
GPT-3 [4]. For CLIP, we utilize ResNet-50 [35] as the vi-
sual encoder and its aligned transformer as the textual en-
coder. To align with the visual representation from CLIP,
we also adopt DINO pre-trained upon ResNet-50.
For
DALL-E, we adopt different domain-speciﬁc textual tem-
plates as the input for different datasets, which correspond
to the original textual prompts for CLIP’s textual encoder.
For GPT-3, we adopt ﬁve simple templates as the language
commands shared by different categories. Each command
outputs ten prompts, which obtains ﬁfty prompts in total.
For each category, we simply ensemble the features of dif-
ferent prompts following CuPL [4]. During training, we
only set the two kinds of keys in cache model to be learnable
and utilize the data augmentation following Tip-Adapter-
F. We train CaFo using batch size 64 only for 20 epochs,
and adopt AdamW optimizer with the initial learning rate
15215
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 6 页]

Figure 5.
Performance (%) Comparison on ImageNet.
We
compare CaFo with other methods for different few-shot settings.
Models
Epochs
Time
Accuracy Gain
Zero-shot CLIP
0
0
60.33
-
Zero-shot CALIP
0
0
60.57
-
Linear-probe CLIP
-
13min
56.13
-4.20
CoOp
200
14h 40min
62.95
+2.62
CLIP-Adapter
200
50min
63.59
+3.26
Tip-Adapter-F
20
5min
65.51
+5.18
CALIP-FS
200
1h
65.81
+5.48
CaFo
20
10min
68.79
+8.46
Table 1. Efﬁciency Comparison on ImageNet. We test the train-
ing time with a single A100 GPU under 16-shot setting.
0.0001 with a cosine scheduler. Note that, we tune the hy-
perparameters in CaFo by the ofﬁcial validation sets.
4.2. Performance
On ImageNet.
We compare CaFo with other CLIP-
based adaption methods on the most representative Im-
ageNet [15]:
CALIP [30],
Linear-probe CLIP [57],
CoOp [83], CLIP-Adapter [24], Tip-Adapter-F [76], and
CALIP-FS [30]. All these methods are based on the pre-
trained CLIP [57] with ResNet-50 visual encoders. As re-
ported in Figure 5 and Table 2, CaFo surpasses all exist-
ing methods for different shot settings. Remarkably, CaFo
with 1 shot even outperforms the 8-shot Linear-probe CLIP
and CoOp, and CaFo with 8 shots is better than all meth-
ods with 16 shots.
For zero-shot learning, CaFo sigiiﬁ-
cantly surpasses CLIP and CALIP, demonstrating the im-
portance of DALL-E’s generation. In Table 1, we present
the efﬁciency of CaFo concerning training epochs and time.
Our CaFo achieves the best performance-efﬁciency trade-
off with 68.79% accuracy and only 10 minutes training.
Shot
0
1
2
4
8
16
Zero-shot CLIP
60.33
-
-
-
-
-
Zero-shot CALAP 60.57
-
-
-
-
-
Linear-probe CLIP
-
22.17 31.90 41.20 49.52 56.13
CoOp
-
57.15 57.81 59.99 61.56 62.95
CLIP-Adapter
-
61.20 61.52 61.84 62.68 63.59
VT-CLIP
-
60.53 61.29 62.02 62.81 63.92
Tip-Adapter-F
-
61.32 61.69 62.52 64.00 65.51
CALIP-FS
-
61.35 62.03 63.13 64.11 65.81
CaFo
62.99 63.80 64.34 65.64 66.86 68.79
Table 2. Quantative Performance (%) Comparison on Ima-
geNet. For zero-shot performance, CaFo is trained with images
generated by DALL-E without any few-shot data.
Datasets
Source
Target
ImageNet
-V2
-Sketch
Zero-shot CLIP
60.33
53.27
35.44
Zero-shot CALIP
60.57
53.70
35.61
CoOp
62.95
54.58
31.04
CLIP-Adapter
63.59
55.69
35.68
CALIP-FS
65.81
55.98
35.37
Tip-Adapter-F
65.51
57.11
36.00
CaFo
68.79
57.99
39.43
Table 3. Distribution Shift (%) Comparison. We train the mod-
els on “Source” dataset and test on “Target” datasets.
On Other Datasets.
To further assess the robustness in
different scenarios, we test CaFo on extra 10 datasets in Fig-
ure 6. For different semantic domains including real-world
scenes, detailed textures, and satellite-captured landscapes,
CaFo consistently shows leading performance and indicates
excellent robustness via the collaboration of diverse knowl-
edge. Notably, on some datasets, e.g., Caltech101 and Ox-
fordPets, the zero-shot CaFo perform even comparably to
other methods with 4 shots, demonstrating the effectiveness
of zero-shot DALL-E for few-shot data expansion.
Distribution Shift.
We further evaluate the robustness of
CaFo to distribution shift by training on “Source” dataset and test-
ing on “Target” datasets. In Table 3, we select the “Source” as
ImageNet and the “Target” as ImageNet-V2 [61] and ImageNet-
Sketch [37]. As we can utilize some prior knowledge of the tar-
get domain for GPT-3 and DALL-E for prompting and generation,
CaFo achieves the best out-of-distribution performance on the two
“Target” datasets, surpassing the second-best Tip-Adapter-F by
+3.28%, +0.88%, and +3.43%, respectively.
15216
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 7 页]

Figure 6. Performance (%) Comparison on 10 Datasets. Our method shows state-of-the-art performance for all few-shot settings on
different datasets, which indicates superior generalization capacity.
Pre-trained Models
Shot
CLIP DINO DALL-E GPT-3
1
4
16
✓
61.32 62.52 65.51
✓
34.14 40.47 53.27
✓
✓
61.39 63.96 68.08
✓
✓
✓
63.24 65.23 68.42
✓
✓
✓
62.32 64.64 68.51
✓
✓
✓
✓
63.80 65.64 68.79
Table 4. Ablation Study (%) of Cascaded Models. We ablate
different pre-trained models on ImageNet with 1, 4, and 16 shots.
4.3. Ablation study
Cascaded Models.
In Table 4, we explore how each pre-
trained model contributes to the collaboration on different shots
of ImageNet. Therein, “CLIP” denotes the zero-shot CLIP with
cache model containing only CLIP’s keys, and “DINO” denotes
only the cache model with DINO’s keys. As shown in the ﬁrst
three rows, the CLIP’s language-contrastive knowledge performs
stronger than DINO’s vision-contrastive knowledge, which might
beneﬁt from millions of pre-training data. Their adaptive ensem-
ble by cache model can bring larger improvement when the shot
number increases. For the next two rows, DALL-E and GPT-3 can
independently boost both CLIP and DINO for nearly all shots with
the prompts and generated synthetic images. The last row repre-
sents our ﬁnal solution, CaFo that incorporates all three pre-trained
models with the best performance for all shots.
Generated Number via DALL-E.
We utilize DALL-E to
generate synthetic images as the expanded few-shot training data.
In Table 6, we explore the best synthetic number K′ for each cat-
Method
Shot
1
2
4
8
16
CLIP
61.36
61.78
62.83
64.04
65.53
DINO
34.13
34.44
41.12
45.01
53.63
Average
60.70
60.72
60.99
61.47
61.97
Maximum
61.64
62.45
62.95
63.60
64.97
pCLIP Base.
62.36
63.22
64.11
65.50
67.40
pDINO Base.
62.61
63.39
64.31
65.83
67.73
pZS Base.
63.80
64.34
65.64
66.86
68.79
Table 5. Ablation Study (%) of Adaptive Inference. We conduct
different ensemble methods of cache model on ImageNet.
egory of different shots on ImageNet. We observe that the larger
K′ does not lead to better few-shot performance. As we adopt
pre-trained CLIP to select the top-K′ generated images, which are
scored by the similarities between CLIP-encoded images and cat-
egory texts, the larger K′ would contain more low-quality images
and adversely affect the cache model. Furthermore, the amount
of expanded data is comparable to the original K shots and thus
preserves the characteristic of few-shot learning.
Adaptive Inference.
In Table 5, we ablate different ensemble
methods of CLIP and DINO’s predictions during inference on Im-
ageNet. The ﬁrst two rows represent the cache model with one
type of keys respectively for two pre-trained models without en-
semble. Then, we adopt average and maximum pooling between
the two predictions and ensemble the result with pZS. However,
such naive integration without adaptive weights causes accuracy
degradation. In the last three rows, we calculate the distribution
similarities for adaptive ensemble and respectively select the three
logits as the baseline. As shown, using pZS as the distribution base-
15217
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 8 页]

Figure 7. Visualizations of DALL-E’s Generated Images. Ex-
amples are from ImageNet, OxfordPets and Caltech101 datasets.
DALL-E
1
2
4
8
16
1
63.29
64.06
65.11
66.48
68.64
2
63.66
64.34
65.37
66.86
68.79
4
63.71
64.33
65.35
66.75
68.61
8
63.80
64.26
65.64
66.68
68.76
16
63.68
64.16
65.40
66.57
68.41
Table 6. Ablation Study (%) of Generated Number via DALL-
E. We compare different shot numbers on ImageNet.
line performs the best, since pZS itself shows strong transfer ability
and can effectively suppress the wrong predictions of other logits.
4.4. Visualization
DALL-E’s Generated Images.
In Figure 7, we visualize the
synthetic images generated by DALL-E on ImageNet [15], Ox-
fordPets [54] and Caltech101 [19] datasets. As shown, beneﬁted
from the vision-generative knowledge, the generated images are
realistic and well highlight the downstream semantics of target
category. This effectively expands the few-shot training set in low-
data regimes for better network training.
GPT-3’s Prompts for CLIP.
In Figure 8, We present a recti-
ﬁed example in ImageNet [15] dataset aided by GPT-3’s prompts
in our CaFo. As shown, the prompting by GPT-3 (Left) produces
Figure 8. Visualization of GPT-3’s Prompts for CLIP. The ex-
ample shown is from the ImageNet dataset.
texts with rich semantics compared to CLIP’s handcrafted tem-
plates (Right), and better depicts the visual appearances in the im-
age. In this way, CaFo predicts the correct category of ‘Goldﬁsh’,
other than ‘Coral Reef’.
5. Conclusion
We propose CaFo, a cascade of foundation models that com-
prehends diverse knowledge from different pre-training and fol-
lows the ‘Prompt, Generate, then Cache’ pipeline. We ﬁrst in-
corporate the generative language model, GPT-3, for prompting
CLIP with more semantic texts, and adopt DALL-E to expand the
few-shot training data. Then, we adaptively fuse DINO with CLIP
via a uniﬁed cache model. By collaboration, CaFo achieves state-
of-the-art performance for few-shot learning on 11 datasets. Al-
though CaFo has uniﬁed four types of pre-training, our future di-
rection will focus on integrating more existing pre-trained knowl-
edge, e.g., the masked-generative MAE [32], the 3D-contrastive
CrossPoint [1], and 3D-generative I2P-MAE [80].
Acknowledgement.
This project is funded in part by National
Key R&D Program of China Project 2022ZD0161100, by the Cen-
tre for Perceptual and Interactive Intelligence (CPII) Ltd under
the Innovation and Technology Commission (ITC)’s InnoHK, by
General Research Fund of Hong Kong RGC Project 14204021,
by the National Natural Science Foundation of China (Grant No.
62206272), and by Shanghai Committee of Science and Technol-
ogy (Grant No. 21DZ1100100). Hongsheng Li is a PI of CPII
under the InnoHK.
15218
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 9 页]

References
[1] Mohamed Afham, Isuru Dissanayake, Dinithi Dissanayake,
Amaya Dharmasiri, Kanchana Thilakarathna, and Ranga Ro-
drigo. Crosspoint: Self-supervised cross-modal contrastive
learning for 3d point cloud understanding. In Proceedings of
the IEEE/CVF Conference on Computer Vision and Pattern
Recognition, pages 9902–9912, 2022. 8
[2] Stanislaw Antol, Aishwarya Agrawal, Jiasen Lu, Margaret
Mitchell, Dhruv Batra, C. Lawrence Zitnick, and Devi
Parikh. Vqa: Visual question answering. In Proceedings
of the IEEE International Conference on Computer Vision
(ICCV), December 2015. 2
[3] Lukas Bossard, Matthieu Guillaumin, and Luc Van Gool.
Food-101–mining discriminative components with random
forests. In European conference on computer vision, pages
446–461. Springer, 2014. 5
[4] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Sub-
biah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakan-
tan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Lan-
guage models are few-shot learners. Advances in neural in-
formation processing systems, 33:1877–1901, 2020. 2, 3, 4,
5
[5] Mathilde Caron, Piotr Bojanowski, Armand Joulin, and
Matthijs Douze. Deep clustering for unsupervised learning
of visual features. In Proceedings of the European Confer-
ence on Computer Vision (ECCV), September 2018. 2
[6] Mathilde Caron, Ishan Misra, Julien Mairal, Priya Goyal, Pi-
otr Bojanowski, and Armand Joulin. Unsupervised learning
of visual features by contrasting cluster assignments. Ad-
vances in Neural Information Processing Systems, 33:9912–
9924, 2020. 3
[7] Mathilde Caron, Hugo Touvron, Ishan Misra, Herv´e J´egou,
Julien Mairal, Piotr Bojanowski, and Armand Joulin. Emerg-
ing properties in self-supervised vision transformers.
In
Proceedings of the IEEE/CVF International Conference on
Computer Vision (ICCV), pages 9650–9660, October 2021.
2, 3, 4, 5
[8] Anthony Chen, Kevin Zhang, Renrui Zhang, Zihan Wang,
Yuheng Lu, Yandong Guo, and Shanghang Zhang. Pimae:
Point cloud and image interactive masked autoencoders for
3d object detection. arXiv preprint arXiv:2303.08129, 2023.
2
[9] Liang-Chieh Chen, George Papandreou, Iasonas Kokkinos,
Kevin Murphy, and Alan L. Yuille. Deeplab: Semantic im-
age segmentation with deep convolutional nets, atrous con-
volution, and fully connected crfs. IEEE Transactions on
Pattern Analysis and Machine Intelligence, 40(4):834–848,
2018. 2
[10] Ting Chen, Simon Kornblith, Mohammad Norouzi, and Ge-
offrey Hinton. A simple framework for contrastive learn-
ing of visual representations. In Hal Daum´e III and Aarti
Singh, editors, Proceedings of the 37th International Con-
ference on Machine Learning, volume 119 of Proceedings
of Machine Learning Research, pages 1597–1607. PMLR,
13–18 Jul 2020. 2, 3
[11] Xinlei Chen, Haoqi Fan, Ross Girshick, and Kaiming He.
Improved baselines with momentum contrastive learning.
2020. 2
[12] Yinbo Chen, Zhuang Liu, Huijuan Xu, Trevor Darrell, and
Xiaolong Wang.
Meta-baseline: Exploring simple meta-
learning for few-shot learning.
In Proceedings of the
IEEE/CVF International Conference on Computer Vision
(ICCV), pages 9062–9071, October 2021. 3
[13] Mircea Cimpoi, Subhransu Maji, Iasonas Kokkinos, Sammy
Mohamed, and Andrea Vedaldi. Describing textures in the
wild. In Proceedings of the IEEE conference on computer
vision and pattern recognition, pages 3606–3613, 2014. 5
[14] Boris Dayma, Suraj Patil, Pedro Cuenca, Khalid Saifullah,
Tanishq Abraham, Phuc Le Khac, Luke Melas, and Ritobrata
Ghosh. Dall·e mini. 7 2021. 2, 3, 4
[15] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li,
and Li Fei-Fei. Imagenet: A large-scale hierarchical image
database. In 2009 IEEE conference on computer vision and
pattern recognition, pages 248–255. Ieee, 2009. 1, 2, 5, 6, 8
[16] Ming Ding, Zhuoyi Yang, Wenyi Hong, Wendi Zheng,
Chang Zhou, Da Yin, Junyang Lin, Xu Zou, Zhou Shao,
Hongxia Yang, and Jie Tang.
Cogview: Mastering text-
to-image generation via transformers.
In M. Ranzato,
A. Beygelzimer, Y. Dauphin, P.S. Liang, and J. Wortman
Vaughan, editors, Advances in Neural Information Process-
ing Systems, volume 34, pages 19822–19835. Curran Asso-
ciates, Inc., 2021. 2
[17] Carl Doersch, Abhinav Gupta, and Alexei A. Efros.
Un-
supervised visual representation learning by context predic-
tion. In Proceedings of the IEEE International Conference
on Computer Vision (ICCV), December 2015. 2
[18] Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov,
Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner,
Mostafa Dehghani, Matthias Minderer, Georg Heigold, Syl-
vain Gelly, Jakob Uszkoreit, and Neil Houlsby. An image is
worth 16x16 words: Transformers for image recognition at
scale. 2020. 2
[19] Li Fei-Fei, Rob Fergus, and Pietro Perona. Learning gener-
ative visual models from few training examples: An incre-
mental bayesian approach tested on 101 object categories. In
2004 conference on computer vision and pattern recognition
workshop, pages 178–178. IEEE, 2004. 5, 8
[20] Chelsea Finn, Pieter Abbeel, and Sergey Levine.
Model-
agnostic meta-learning for fast adaptation of deep networks.
In International conference on machine learning, pages
1126–1135. PMLR, 2017. 1
[21] Chelsea Finn, Pieter Abbeel, and Sergey Levine.
Model-
agnostic meta-learning for fast adaptation of deep networks.
In Doina Precup and Yee Whye Teh, editors, Proceedings
of the 34th International Conference on Machine Learning,
volume 70 of Proceedings of Machine Learning Research,
pages 1126–1135. PMLR, 06–11 Aug 2017. 3
[22] Kexue Fu, Peng Gao, ShaoLei Liu, Renrui Zhang, Yu Qiao,
and Manning Wang. Pos-bert: Point cloud one-stage bert
pre-training. arXiv preprint arXiv:2204.00989, 2022. 2
[23] Kexue Fu, Peng Gao, Renrui Zhang, Hongsheng Li, Yu Qiao,
and Manning Wang. Distillation with contrast is all you need
15219
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 10 页]

for self-supervised point cloud representation learning. arXiv
preprint arXiv:2202.04241, 2022. 2
[24] Peng Gao, Shijie Geng, Renrui Zhang, Teli Ma, Rongyao
Fang, Yongfeng Zhang, Hongsheng Li, and Yu Qiao.
Clip-adapter: Better vision-language models with feature
adapters. 2021. 1, 3, 6
[25] Peng Gao,
Renrui Zhang,
Rongyao Fang,
Ziyi Lin,
Hongyang Li, Hongsheng Li, and Qiao Yu. Mimic before
reconstruct: Enhancing masked autoencoders with feature
mimicking. arXiv preprint arXiv:2303.05475, 2023. 2
[26] Tianyu Gao, Adam Fisch, and Danqi Chen.
Making pre-
trained language models better few-shot learners.
arXiv
preprint arXiv:2012.15723, 2020. 2
[27] Jean-Bastien Grill, Florian Strub, Florent Altch´e, Corentin
Tallec, Pierre Richemond, Elena Buchatskaya, Carl Doersch,
Bernardo Avila Pires, Zhaohan Guo, Mohammad Ghesh-
laghi Azar, et al. Bootstrap your own latent-a new approach
to self-supervised learning. Advances in Neural Information
Processing Systems, 33:21271–21284, 2020. 3
[28] Jean-Bastien Grill, Florian Strub, Florent Altch´e, Corentin
Tallec, Pierre Richemond, Elena Buchatskaya, Carl Doersch,
Bernardo Avila Pires, Zhaohan Guo, Mohammad Ghesh-
laghi Azar, Bilal Piot, koray kavukcuoglu, Remi Munos, and
Michal Valko. Bootstrap your own latent - a new approach
to self-supervised learning. In H. Larochelle, M. Ranzato,
R. Hadsell, M.F. Balcan, and H. Lin, editors, Advances in
Neural Information Processing Systems, volume 33, pages
21271–21284. Curran Associates, Inc., 2020. 2, 3
[29] Ziyu Guo, Xianzhi Li, and Pheng Ann Heng. Joint-mae: 2d-
3d joint masked autoencoders for 3d point cloud pre-training.
arXiv preprint arXiv:2302.14007, 2023. 2
[30] Ziyu Guo, Renrui Zhang, Longtian Qiu, Xianzheng Ma, Xu-
peng Miao, Xuming He, and Bin Cui.
Calip: Zero-shot
enhancement of clip with parameter-free attention.
arXiv
preprint arXiv:2209.14169, 2022. 3, 6
[31] Bharath Hariharan and Ross B. Girshick. Low-shot visual
recognition by shrinking and hallucinating features. In IEEE
ICCV, pages 3037–3046, 2017. 1
[32] Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr
Doll´ar, and Ross Girshick. Masked autoencoders are scalable
vision learners. In Proceedings of the IEEE/CVF Conference
on Computer Vision and Pattern Recognition (CVPR), pages
16000–16009, June 2022. 2, 8
[33] Kaiming He, Haoqi Fan, Yuxin Wu, Saining Xie, and Ross
Girshick. Momentum contrast for unsupervised visual repre-
sentation learning. In Proceedings of the IEEE/CVF Confer-
ence on Computer Vision and Pattern Recognition (CVPR),
June 2020. 2, 3
[34] Kaiming He, Ross Girshick, and Piotr Dollar. Rethinking
imagenet pre-training. In Proceedings of the IEEE/CVF In-
ternational Conference on Computer Vision (ICCV), October
2019. 2
[35] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun.
Deep residual learning for image recognition. In Proceed-
ings of the IEEE Conference on Computer Vision and Pattern
Recognition (CVPR), June 2016. 2, 5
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
Morrone, Quentin De Laroussilhe, Andrea Gesmundo, Mona
Attariyan, and Sylvain Gelly.
Parameter-efﬁcient transfer
learning for nlp. In International Conference on Machine
Learning, pages 2790–2799. PMLR, 2019. 3
[39] Tony Huang, Jack Chu, and Fangyun Wei.
Unsupervised
prompt learning for vision-language models. arXiv preprint
arXiv:2204.03649, 2022. 2, 3
[40] Muhammad Abdullah Jamal and Guo-Jun Qi. Task agnos-
tic meta-learning for few-shot learning. In Proceedings of
the IEEE/CVF Conference on Computer Vision and Pattern
Recognition (CVPR), June 2019. 3
[41] Chao Jia, Yinfei Yang, Ye Xia, Yi-Ting Chen, Zarana Parekh,
Hieu Pham, Quoc Le, Yun-Hsuan Sung, Zhen Li, and Tom
Duerig. Scaling up visual and vision-language representa-
tion learning with noisy text supervision. In International
Conference on Machine Learning, pages 4904–4916. PMLR,
2021. 3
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
librium for few-shot object detection.
In Proceedings of
the IEEE/CVF Conference on Computer Vision and Pattern
Recognition, pages 7363–7372, 2021. 3
[46] Tsung-Yi Lin, Priya Goyal, Ross Girshick, Kaiming He, and
Piotr Dollar. Focal loss for dense object detection. In Pro-
ceedings of the IEEE International Conference on Computer
Vision (ICCV), Oct 2017. 2
[47] Ziyi Lin, Shijie Geng, Renrui Zhang, Peng Gao, Gerard
de Melo, Xiaogang Wang, Jifeng Dai, Yu Qiao, and Hong-
sheng Li. Frozen clip models are efﬁcient video learners. In
European Conference on Computer Vision, pages 388–404.
Springer, 2022. 3
[48] Ze Liu, Yutong Lin, Yue Cao, Han Hu, Yixuan Wei,
Zheng Zhang, Stephen Lin, and Baining Guo. Swin trans-
former: Hierarchical vision transformer using shifted win-
dows. In Proceedings of the IEEE/CVF International Con-
ference on Computer Vision (ICCV), pages 10012–10022,
October 2021. 2
15220
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 11 页]

[49] Subhransu Maji,
Esa Rahtu,
Juho Kannala,
Matthew
Blaschko, and Andrea Vedaldi. Fine-grained visual classi-
ﬁcation of aircraft. arXiv preprint arXiv:1306.5151, 2013.
5
[50] Sachit Menon and Carl Vondrick. Visual classiﬁcation via
description from large language models.
arXiv preprint
arXiv:2210.07183, 2022. 2
[51] Antoine Miech, Dimitri Zhukov, Jean-Baptiste Alayrac,
Makarand
Tapaswi,
Ivan
Laptev,
and
Josef
Sivic.
Howto100m: Learning a text-video embedding by watching
hundred million narrated video clips. In Proceedings of the
IEEE/CVF International Conference on Computer Vision
(ICCV), October 2019. 2
[52] Maria-Elena Nilsback and Andrew Zisserman. Automated
ﬂower classiﬁcation over a large number of classes. In 2008
Sixth Indian Conference on Computer Vision, Graphics &
Image Processing, pages 722–729. IEEE, 2008. 5
[53] Mehdi Noroozi and Paolo Favaro.
Unsupervised learning
of visual representations by solving jigsaw puzzles. In Bas-
tian Leibe, Jiri Matas, Nicu Sebe, and Max Welling, editors,
Computer Vision – ECCV 2016, pages 69–84, Cham, 2016.
Springer International Publishing. 2
[54] Omkar M Parkhi, Andrea Vedaldi, Andrew Zisserman, and
CV Jawahar. Cats and dogs. In 2012 IEEE conference on
computer vision and pattern recognition, pages 3498–3505.
IEEE, 2012. 4, 5, 8
[55] Deepak Pathak, Philipp Krahenbuhl, Jeff Donahue, Trevor
Darrell, and Alexei A. Efros.
Context encoders: Feature
learning by inpainting. In Proceedings of the IEEE Confer-
ence on Computer Vision and Pattern Recognition (CVPR),
June 2016. 2
[56] Sarah Pratt, Rosanne Liu, and Ali Farhadi.
What does a
platypus look like? generating customized prompts for zero-
shot image classiﬁcation. arXiv preprint arXiv:2209.03320,
2022. 2
[57] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya
Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry,
Amanda Askell, Pamela Mishkin, Jack Clark, et al. Learn-
ing transferable visual models from natural language super-
vision. In International Conference on Machine Learning,
pages 8748–8763. PMLR, 2021. 1, 2, 3, 4, 5, 6
[58] Aditya Ramesh, Mikhail Pavlov, Gabriel Goh, Scott Gray,
Chelsea Voss, Alec Radford, Mark Chen, and Ilya Sutskever.
Zero-shot text-to-image generation.
In Marina Meila and
Tong Zhang, editors, Proceedings of the 38th International
Conference on Machine Learning, volume 139 of Pro-
ceedings of Machine Learning Research, pages 8821–8831.
PMLR, 18–24 Jul 2021. 2, 4, 5
[59] Cornelius Rampf, Barbara Villone, and Uriel Frisch. How
smooth are particle trajectories in a cdm universe? 2015. 2
[60] Yongming Rao, Wenliang Zhao, Guangyi Chen, Yansong
Tang, Zheng Zhu, Guan Huang, Jie Zhou, and Jiwen Lu.
Denseclip: Language-guided dense prediction with context-
aware prompting.
In Proceedings of the IEEE/CVF Con-
ference on Computer Vision and Pattern Recognition, pages
18082–18091, 2022. 2
[61] Benjamin Recht, Rebecca Roelofs, Ludwig Schmidt, and
Vaishaal Shankar. Do imagenet classiﬁers generalize to im-
agenet? In International Conference on Machine Learning,
pages 5389–5400. PMLR, 2019. 6
[62] Piyush Sharma, Nan Ding, Sebastian Goodman, and Radu
Soricut. Conceptual captions: A cleaned, hypernymed, im-
age alt-text dataset for automatic image captioning. In Pro-
ceedings of the 56th Annual Meeting of the Association for
Computational Linguistics (Volume 1: Long Papers), pages
2556–2565, Melbourne, Australia, July 2018. Association
for Computational Linguistics. 2
[63] Jake Snell, Kevin Swersky, and Richard Zemel. Prototypical
networks for few-shot learning. Advances in neural informa-
tion processing systems, 30, 2017. 1, 3
[64] Khurram Soomro, Amir Roshan Zamir, and Mubarak Shah.
Ucf101: A dataset of 101 human actions classes from videos
in the wild. arXiv preprint arXiv:1212.0402, 2012. 5
[65] Flood Sung,
Yongxin Yang,
Li Zhang,
Tao Xiang,
Philip H.S. Torr, and Timothy M. Hospedales. Learning to
compare: Relation network for few-shot learning. In Pro-
ceedings of the IEEE Conference on Computer Vision and
Pattern Recognition (CVPR), June 2018. 3
[66] Vishaal Udandarao, Ankush Gupta, and Samuel Albanie.
Sus-x: Training-free name-only transfer of vision-language
models. arXiv preprint arXiv:2211.16198, 2022. 3
[67] Aaron van den Oord, Yazhe Li, and Oriol Vinyals. Repre-
sentation learning with contrastive predictive coding. 2018.
2
[68] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszko-
reit, Llion Jones, Aidan N Gomez, Ł ukasz Kaiser, and Il-
lia Polosukhin.
Attention is all you need.
In I. Guyon,
U. Von Luxburg, S. Bengio, H. Wallach, R. Fergus, S. Vish-
wanathan, and R. Garnett, editors, Advances in Neural Infor-
mation Processing Systems, volume 30. Curran Associates,
Inc., 2017. 1
[69] Pascal Vincent, Hugo Larochelle, Yoshua Bengio, and
Pierre-Antoine Manzagol. Extracting and composing robust
features with denoising autoencoders. In Proceedings of the
25th International Conference on Machine Learning, ICML
’08, page 1096–1103, New York, NY, USA, 2008. Associa-
tion for Computing Machinery. 2
[70] Oriol Vinyals, Charles Blundell, Timothy Lillicrap, koray
kavukcuoglu, and Daan Wierstra.
Matching networks for
one shot learning. In D. Lee, M. Sugiyama, U. Luxburg, I.
Guyon, and R. Garnett, editors, Advances in Neural Infor-
mation Processing Systems, volume 29. Curran Associates,
Inc., 2016. 1, 3
[71] Yu-Xiong Wang and Martial Hebert.
Learning to learn:
Model regression networks for easy small sample learning.
In ECCV, pages 616–634, 2016. 1
[72] Jianxiong Xiao, James Hays, Krista A Ehinger, Aude Oliva,
and Antonio Torralba.
Sun database: Large-scale scene
recognition from abbey to zoo. In 2010 IEEE computer so-
ciety conference on computer vision and pattern recognition,
pages 3485–3492. IEEE, 2010. 5
[73] Shuo Yang, Lu Liu, and Min Xu.
Free lunch for few-
shot learning:
Distribution calibration.
arXiv preprint
arXiv:2101.06395, 2021. 1
[74] Chi Zhang, Yujun Cai, Guosheng Lin, and Chunhua Shen.
Deepemd: Few-shot image classiﬁcation with differentiable
15221
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. 

## [第 12 页]

earth mover’s distance and structured classiﬁers. In Proceed-
ings of the IEEE/CVF conference on computer vision and
pattern recognition, pages 12203–12213, 2020. 1
[75] Renrui Zhang, Hanqiu Deng, Bohao Li, Wei Zhang, Hao
Dong, Hongsheng Li, Peng Gao, and Yu Qiao. Collaboration
of pre-trained models makes better few-shot learner. arXiv
preprint arXiv:2209.12255, 2022. 3
[76] Renrui Zhang, Rongyao Fang, Peng Gao, Wei Zhang,
Kunchang Li, Jifeng Dai, Yu Qiao, and Hongsheng Li.
Tip-adapter:
Training-free clip-adapter for better vision-
language modeling. arXiv preprint arXiv:2111.03930, 2021.
1, 2, 3, 4, 5, 6
[77] Renrui Zhang, Ziyu Guo, Peng Gao, Rongyao Fang, Bin
Zhao, Dong Wang, Yu Qiao, and Hongsheng Li. Point-m2ae:
multi-scale masked autoencoders for hierarchical point cloud
pre-training. arXiv preprint arXiv:2205.14401, 2022. 2
[78] Renrui Zhang, Ziyu Guo, Wei Zhang, Kunchang Li, Xu-
peng Miao, Bin Cui, Yu Qiao, Peng Gao, and Hongsheng
Li. Pointclip: Point cloud understanding by clip. In Pro-
ceedings of the IEEE/CVF Conference on Computer Vision
and Pattern Recognition, pages 8552–8562, 2022. 3
[79] Renrui Zhang, Longtian Qiu, Wei Zhang, and Ziyao Zeng.
Vt-clip:
Enhancing vision-language models with visual-
guided texts.
arXiv preprint arXiv:2112.02399, 2021.
2,
3
[80] Renrui Zhang, Liuhui Wang, Yu Qiao, Peng Gao, and Hong-
sheng Li. Learning 3d representations from 2d pre-trained
models via image-to-point masked autoencoders.
arXiv
preprint arXiv:2212.06785, 2022. 2, 8
[81] Renrui Zhang, Liuhui Wang, Yali Wang, Peng Gao, Hong-
sheng Li, and Jianbo Shi.
Parameter is not all you need:
Starting from non-parametric networks for 3d point cloud
analysis. arXiv preprint arXiv:2303.08134, 2023. 2
[82] Renrui Zhang, Ziyao Zeng, Ziyu Guo, and Yafeng Li. Can
language understand depth? In Proceedings of the 30th ACM
International Conference on Multimedia, pages 6868–6874,
2022. 3
[83] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and Ziwei
Liu. Learning to prompt for vision-language models. 2021.
1, 3, 6
[84] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and Ziwei
Liu. Learning to prompt for vision-language models. arXiv
preprint arXiv:2109.01134, 2021. 2
[85] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and Ziwei
Liu. Conditional prompt learning for vision-language mod-
els. In Proceedings of the IEEE/CVF Conference on Com-
puter Vision and Pattern Recognition (CVPR), pages 16816–
16825, June 2022. 3
[86] Xiangyang Zhu, Renrui Zhang, Bowei He, Ziyao Zeng,
Shanghang Zhang, and Peng Gao. Pointclip v2: Adapting
clip for powerful 3d open-world learning.
arXiv preprint
arXiv:2211.11682, 2022. 3
15222
Authorized licensed use limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply.