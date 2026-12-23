---
type: source
title: "全文：Accepted: 2 July 2025 / Published online: 31 July 2025"
paper: "[[081 Accepted 2 July 2025 Published online 31]]"
source_file: "03_Lightweight_FSL_Crop_Pest_Disease_AI_Review_2025.pdf"
chars: 68445
created: 2026-12-17
---

# 全文：Accepted: 2 July 2025 / Published online: 31 July 2025

> [!warning] 自动抽取
> 由收件箱导入自动抽取，未校对；公式、表格、图注可能丢失或错位。原件：`收件箱/03_Lightweight_FSL_Crop_Pest_Disease_AI_Review_2025.pdf`

## [第 1 页]

Accepted: 2 July 2025 / Published online: 31 July 2025
© The Author(s) 2025
 
 Defu Zhang
dfzhang@xmu.edu.cn
1 
School of Informatics, Xiamen University, Xiamen 361005, China
2 
Carnegie Mellon University Africa, Kigali, Rwanda
3 
School of Electronics and Technology of Dongguan, Dongguan, China
A lightweight few-shot learning model for crop pest and 
disease identification
Linsen Wei1 · Jingjun Tang1 · Jinxiu Chen1 · Carine Pierrette Mukamakuza2 · 
Defu Zhang1 · Tong Zhang3
Artificial Intelligence Review (2025) 58:329
https://doi.org/10.1007/s10462-025-11323-6
Abstract
Production quality is directly related to the economic development of agriculture. How
ever, the growth of crops is susceptible to pest and disease infestations, which can nega
tively affect agricultural yields. Therefore, adopting efficient pest and disease identification 
methods is of the utmost importance. This paper proposes a lightweight few-shot learning 
model for crop pest and disease identification. The model utilizes a lightweight backbone 
network and incorporates adaptive spatial feature fusion to aggregate multi-scale features, 
thus avoiding feature redundancy and interference between multi-scale features. Addition
ally, a lightweight and efficient attention module is introduced to further explore the salient 
information in images from both channel and spatial dimensions. Experimental results 
demonstrate that, compared to the state-of-the-art methods in the field, the model achieved 
an average recognition accuracy improvement of 0.41% under the 10-shot setting on the 
PlantVillage dataset and improvements of 4.03% and 2.47% under the 5-shot and 10-shot 
settings, respectively, on the PlantDoc dataset. Furthermore, the model achieved a 1.46% 
increase in overall average recognition accuracy on the IP102 dataset, while also showing 
strong generalization capabilities on locally collected datasets.
Keywords  Few-shot learning · Disease identification · Feature fusion · Attention 
mechanisms
1  Introduction
Crop pest and disease identification is a key technology in the field of agriculture, which 
helps farmers to take timely measures to reduce losses. Initially, disease identification 
mainly relied on human experience. Experts should possess extensive experience in both 
1 3

## [第 2 页]

L. Wei et al.
identifying crop pests and diseases and conducting field investigations on target farmland 
areas (Nigam and Jain 2020; Ferentinos 2018). However, this approach not only consumes 
a lot of human as well as financial resources, but also comes with the risk of subjectivity 
of human misjudgment. Therefore, researchers need to develop smarter and more accurate 
alternatives.
Recent studies have investigated deep neural networks, including Convolutional Neural 
Networks (CNNs) and Vision Transformers (ViTs), for crop pest and disease identification. 
CNNs, with ability to automatically extract features and fit feature equations, have shown 
unique advantages in the field of crop disease identification (Schwarz Schuler et al 2022b, 
a). ViTs, while potentially overlooking local feature information, offer the advantage of 
capturing global context and relationships between different parts of an image (Pacal 2024). 
Their self-attention mechanisms (Ma et al 2024, 2023) allows for a more flexible and inter
pretable feature extraction process, although it does incur a high computational cost.
Despite the success of deep learning models, their effectiveness often hinges on the avail
ability of large and annotated datasets. The acquisition of labeled data is resource-intensive 
and time-consuming in agricultural applications. The pervasive issue of data scarcity in 
agricultural disease recognition underscores the significance of few-shot learning para
digms. These techniques circumvent the reliance on large-scale annotated datasets inherent 
to conventional deep learning, achieving robust classification performance. Matching net
works (Vinyals et al 2016) introduce an attention mechanism to enhance key information, 
achieving accurate classification by measuring the cosine distance between query samples 
and support samples. Relation networks (Sung et al 2018), on the other hand, stack sup
port samples and query samples and then cascade the relational module to adaptively learn 
relationships between the samples and compute the relational score. Prototypical networks 
(Snell et al 2017) calculate the representative prototypes of each category of the support set 
samples so as to more accurately calculate the distance similarity from the query samples 
to each category. Liu et al (2020) introduced a negative edge loss function to replace the 
Softmax loss function, which effectively avoided the problem of mapping similar samples 
to multiple clusters. Liu et al (2021) used the strategy of comparative learning and success
fully clustered the similar samples and separated the different samples, which improved the 
classification accuracy. Xie et al (2022) innovatively proposed the Deep Brownian Distance 
Covariance (DeepBDC) method, which measured the interdependence between two random 
variables. Under the influence of DeepBDC, the similarity between two samples was quanti
fied as the inner product of two Brownian distance covariance matrices.
However the above methods based on the similarity metrics ignore the important role of 
fine-grained features in a few-shot recognition task. Figure 1 clearly reveals the influence of 
the feature distribution of the embedding space on the discriminative properties of the proto
types. When the feature distribution of the embedding space exhibits strong discriminative 
properties, the resulting category prototypes will also have strong discriminative proper
ties. The coarse-scale features within the network layer can capture the global and struc
tural information of the image, whereas the fine-scale features excel at capturing local and 
detailed information. Information loss during downsampling can be significantly mitigated 
through multi-scale feature fusion. Lin et al (2022a) proposed a parallel connection feature 
fusion approach and incorporated a channel attention module, demonstrating excellent per
formance on agricultural public datasets. Kim and Chi (2021) proposed a feature selection 
module combined with an attention mechanism for effective fusion of multi-scale features. 
1 3
329 
Page 2 of 23

## [第 3 页]

A lightweight few-shot learning model for crop pest and disease…
MSRN (Ding et al 2019) constructs a similarity relation matrix using features from the 
last two convolutional layers. The authors posit that deeper features in CNNs carry greater 
importance than shallow features. But these studies are usually based on simple summa
tion or Concat fusion methods, which makes the weight distribution of multi-scale features 
uneven. The features fused will contain a large amount of redundant information. Inspired 
by ASFF (Liu et al 2019), this paper adopts the adaptive spatial feature fusion technique. In 
contrast to ASFF which performs adaptive feature aggregation across all levels, our method 
selectively outputs single-level features to optimize representation at a specific scale. The 
proposed fusion mechanism dynamically adjusts weighting coefficients for each scale.
In addition, attention mechanisms play a critical role in enhancing the accuracy of iden
tification by distinguishing between relevant and irrelevant features. Spatial attention mod
ules are particularly effective at highlighting key regions of interest while minimizing the 
influence of background noise, and channel attention modules emphasize significant fea
tures such as shape and color. But attention modules (Hu et al 2018; Woo et al 2018; Park 
et al 2018) come with the downside of increased computational complexity and additional 
model parameters. This study introduces a novel lightweight and efficient attention module 
(LEAM), which is composed of the Dual Branch Channel Attention Module (DBCAM) 
and the Efficient Spatial Attention Module (ESAM). LEAM utilizes a dual-branch strat
egy that combines both global and local information while significantly reducing the com
putational cost by replacing complex Multilayer Perceptrons (MLPs) with 1-dimensional 
convolutions. In addition, ESAM’s use of deep convolution for spatial feature compres
sion ensures that it does not increase the parameter count, while effectively highlighting 
important regions in pest imagery. These innovations make LEAM particularly well-suited 
for resource-limited environments, where maintaining a balance between computational 
efficiency and recognition accuracy is crucial. Furthermore, this paper proposes LitePlant
Proto, a lightweight crop pest and disease recognition model. The proposed LitePlantProto 
utilizes ShuffleNetV2’s (Ma et al 2018) efficient framework, significantly reducing residual 
connections while preserving recognition accuracy and computational efficiency. The main 
contributions are as follows.
(a) Weakly Discriminative Prototype
(b) Strongly Discriminative Prototype
Fig. 1  Weakly and strongly discriminative prototypes generated in the embedded feature space
 
1 3
Page 3 of 23 
329

## [第 4 页]

L. Wei et al.
 
●
Proposing a lightweight few-shot crop disease and pest identification model named 
LitePlantProto, which leverages ShuffleNetV2 as its backbone for feature extraction, 
ensuring efficient recognition capabilities suitable for mobile applications.
 
●
Introducing an adaptive spatial feature fusion technique to enhance the feature represen
tation capabilities of the model, allowing LitePlantProto to adaptively retain effective 
information from both shallow and deep features while filtering out interference.
 
●
Proposing a lightweight and efficient attention module, LEAM, which enhances the 
salient features of images in both channel and spatial dimensions, addressing the issue 
of insufficient inter-class differences in pests and diseases.
 
●
Extensive experiments on benchmark datasets validate the effectiveness of LitePlant
Proto, demonstrating high recognition accuracy on multiple benchmarks and superior 
performance compared to SOTA models.
2  Related work
The identification of plant diseases has become a critical challenge in precision agricul
ture, with significant advancements made through machine learning and deep learning tech
niques. Numerous studies have explored various methods, ranging from machine learning 
algorithms to state-of-the-art deep learning models.
2.1  Machine learning approaches
Machine learning has been extensively applied in the identification of crop pest and disease. 
Sachdeva et al (2021) introduced an innovative integration of Bayesian learning within a 
deep Convolutional Neural Network (DCNN) architecture for plant leaf disease classifi
cation, significantly enhancing feature learning and classification accuracy. By applying 
Bayesian learning on top of a residual network, the approach achieved a remarkable accu
racy of 98.9% and demonstrated computational efficiency. Pallathadka et al (2022) applied 
histogram equalization during the image preprocessing stage, followed by feature mapping 
using PCA. Experimental results demonstrated that Support Vector Machine (SVM) is a 
highly effective classifier. Bala and Bansal (2024) presented a thorough analysis of mul
tiple machine learning algorithms, including K-Nearest Neighbor (KNN), Support Vector 
Machine (SVM), Random Forest (RF), and Naive Bayes (NB), for detecting leaf diseases 
in pepper, potato, and tomato crops. They introduced an algorithm that extracts various 
features to identify regions of interest (ROI) and employed k-means clustering for image 
segmentation, subsequently feeding the ROI to machine learning models to predict disease 
detection accuracy. Bachhal et al (2024) introduced a novel PRF-SVM model that integrates 
PSPNet, ResNet50, and Fuzzy SVM, significantly enhancing the accuracy of maize leaf dis
ease recognition and classification. Jamjoom et al (2023) presented an enhanced approach 
for plant leaf disease classification by integrating an improved K-Means clustering algo
rithm with SVM, achieving a remarkable accuracy of 97.2% in diagnosing diseases such as 
Phytophthora infestans and Fusarium graminearum. The proposed methodology effectively 
utilized a gray level co-occurrence matrix (GLCM) and local binary pattern (LBP) features 
to segment diseased regions while employing SVM for precise classification.
1 3
329 
Page 4 of 23

## [第 5 页]

A lightweight few-shot learning model for crop pest and disease…
2.2  Deep learning for disease recognition
Deep learning has driven remarkable progress in computer vision domains, propelling 
advancements in crop pest and disease identification. Sunil et al (2023) proposed an adap
tive channel-spatial-pixel attention mechanism to mitigate data imbalance, achieving 
99.88% validation accuracy and 99.83% external testing accuracy for tomato disease clas
sification. Furthermore, Kalpana et al (2024) proposed a Swin Transformer-based model 
combined with Residual Convolutional Networks for plant disease prediction. This hybrid 
approach leverages the Swin Transformer’s ability to capture multi-scale features and the 
residual network’s strength in deep feature extraction. Additionally, Chang et  al (2024) 
explored the use of Vision Transformers (ViT) for plant disease recognition by introducing 
an Edge-Feature Guidance Module (EFG). The results showed that integrating the EFG 
module with ViT and other transformer-based models (e.g., PVT and Swin) significantly 
improved the model’s feature extraction capabilities without increasing computational cost. 
Lastly, TrIncNet reduces computational complexity while maintaining high feature extrac
tion capabilities, by replacing the ViT’s MLP module with a custom Inception module. This 
model demonstrated improved accuracy over existing ViT and CNN architectures (Gole 
et al 2023). These studies illustrate the evolving landscape of deep learning applications in 
plant disease recognition, highlighting the importance of integrating advanced models like 
attention mechanisms to improve both accuracy and computational efficiency. However, 
challenges remain in terms of model generalization across different plant varieties, as well 
as the computational cost.
2.3  Few-shot learning for disease recognition
In recent years, several studies have explored the application of few-shot learning in crop 
pest and disease identification. This approach is particularly beneficial as it can achieve 
high accuracy with a small amount of labeled data, addressing the challenge of data scarcity 
in agricultural domains. Li and Chao (2021) proposed a self-supervised few-shot learning 
method to mitigate the negative effects of limited labeled data. They introduced an adaptive 
selection approach based on classifier confidence scores, aimed at selecting complementary 
pseudo-labels during training. Lin et al (2022a) investigated the effects of parallel fusion 
and series fusion on multi-scale feature fusion. They used channel attention modules on 
the fused features to enhance channel saliency information. Garg and Singh (2023) pro
posed an aggregated loss function based lightweight few shot model, integrating triplet and 
cross-entropy losses, utilizing MobileNetV2. It suitable for resource-constrained environ
ments such as edge devices. Uskaner Hepsağ (2023) introduced a transfer learning strat
egy that utilized a pre-trained ImageNet model, refined with the PlantCLEF2022 dataset, 
and employed SVM for classification. Mu et al (2024) introduced a novel few-shot disease 
recognition algorithm that leverages supervised contrastive learning to utilize image label 
information within the embedding space, ensuring that feature representations of images 
belonging to the same category are more closely clustered together than those from differ
ent categories. Rezaei et al (2024) introduced a few-shot learning method for plant disease 
recognition, integrating pre-training, meta-learning, and fine-tuning with a feature attention 
module. Their approach achieved an average accuracy of 90.12% on the PlantDoc dataset, 
demonstrating the potential of ViTs in low-data agricultural applications.
1 3
Page 5 of 23 
329

## [第 6 页]

L. Wei et al.
3  Materials and methods
In this section, we first introduce the datasets used for the experiment, providing details on 
partitioning criteria and relevance to the research. Next, we present the overall structure 
of the model. And then we describe the feature fusion method and attention mechanism 
employed in this study, highlighting their roles in enhancing the model’s ability to learn 
discriminative features.
3.1  Materials
This section describes the datasets, including the publicly available plant disease dataset 
PlantVillage (Hughes and Salathe 2016), the commonly used dataset for plant disease detec
tion PlantDoc (Singh et al 2020), the insect pest dataset IP102 (Wu et al 2019), and the local 
laboratory-collected datasets for maize and rice.
3.1.1  PlantVillage dataset
The PlantVillage dataset is the most representative publicly available dataset in the field 
of plant disease recognition, containing 38 classes, including 26 diseased and 12 healthy 
plants, totaling 54,036 plant leaf images. This dataset is chosen due to its large scale, high-
quality images, and broad coverage of plant species and diseases.
PlantVillage dataset feature simple backgrounds and uniform lighting. Prior to experi
mentation, data augmentation techniques were applied to the images, including the addi
tion of Gaussian noise, enhancement of lighting conditions, random flipping, and rotation. 
Subsequently, to ensure the balance of the dataset, 1000 samples from each category were 
randomly selected to construct the dataset. The PlantVillage dataset was then divided into 
three partitions referring to (Li and Chao 2021) as shown in Table 1, simulating various 
experimental scenarios to lend greater credibility to the results. And we list only the number 
of diseases per crop, without specifying their names. For example, Corn-4 refers to the four 
categories corresponding to Corn: gray leaf spot, common rust, northern leaf blight and 
healthy.
Partition
Source domain category
Target do
main category
Data-Split-1
Corn-4, Cherry-2, Grape-4, 
Citrus-1, Peach-2, Bell Pep
pers-2, Potatoes-3, Raspberries-1, 
Soybeans-1, Pumpkins-1, Straw
berry-2, Apple-4, Blueberry-1
Tomato-10
Data-Split-2
Tomatoes-10, Corn-4, Citrus-1, 
Peaches-2, Bell Peppers-2, Po
tato-3, Raspberry-1, Soybean-1, 
Pumpkin-1, Strawberry-2, 
Blueberry-1
Apple-4, 
Cherry-2, 
Grape-4
Data-Split-3
Tomatoes-10, Potatoes-4, Cher
ries-2, Citrus-1, Bell Peppers-2, 
Potato-3, Raspberry-1, Soy
bean-1, Pumpkin-1, Strawber
ry-2, Blueberry-1
Corn-4, 
Grapes-4, 
Peaches-2
Table 1  Three data partition of 
the PlantVillage dataset
 
1 3
329 
Page 6 of 23

## [第 7 页]

A lightweight few-shot learning model for crop pest and disease…
3.1.2  PlantDoc dataset
The PlantDoc dataset was introduced in 2019. It includes 13 plant species with a total of 
27 categories, consisting of 17 pest and disease categories and 10 healthy plant categories. 
The full set contains 2598 images. In comparison with the PlantVillage dataset, the images 
in the PlantDoc dataset feature more complex backgrounds, which may impose limitations 
on the model’s ability to generalize to real-world scenarios where diverse environmental 
factors are present. Additionally, the dataset’s focus on a limited number of species and 
categories could restrict its applicability to a broader range of plant health diagnostics. We 
have divided the PlantDoc dataset according to the two division criteria referring to (Garg 
and Singh 2023) shown in Table 2.
3.1.3  IP102 dataset
The IP102 dataset contains over 75,000 images covering 102 different species of insect 
diseases. These images were taken from environmental conditions, such as different geo
graphic locations, front and back views, and different lighting and resolutions. The dataset 
presents significant challenges due to two factors. (1) pronounced intra-class variability 
caused by differential crop damage patterns across growth stages. (2) considerable inter-
class similarity among taxonomically related species. The IP102 dataset was selected for 
its comprehensive coverage of insect pest species. However, this diversity also introduces 
Partition
Source domain category
Target 
domain 
category
PlantDoc-Split-1
Corn (gray leaf spot, leaf 
blight, rusty leaf spot), grape 
(grape leaf), tomato (early 
blight, tomato leaf, bacterial 
spot, late blight, mosaic, leaf 
mold, leaf spot), blueberry 
(blueberry leaf), cherry (cherry 
leaf), apple (rusty leaf spot), 
persimmon pepper persimmon 
leaf, leaf spot, peach (peach 
leaf), potato (early blight, late 
blight), soybean (soybean leaf), 
pumpkin (powdery mildew)
Apple 
(apple leaf, 
black star 
disease), 
strawberry 
(strawber
ry leaf), to
mato (leaf 
yellows), 
grape 
(black rot), 
raspberry 
(raspberry 
leaf)
PlantDoc-Split-2
Grape (grape leaf, black rot), 
tomato (early blight, tomato 
leaf, bacterial spot, late blight, 
mosaic, leaf mold, leaf spot, 
leaf yellows), apple (apple 
leaf, black star disease), corn 
(gray leaf spot, rusty leaf 
disease), cherry (cherry leaf), 
persimmon pepper (persim
mon pepper leaf, leaf spot), 
peach (peach leaf), strawberry 
(strawberry leaf), raspberry 
(tree leaf), pumpkin (powdery 
mildew)
Po
tato (early 
blight, late 
blight), 
corn (leaf 
blight), 
apple 
(leaf rust), 
soybean 
(soybean 
leaf), 
blueberry 
(blueberry 
leaf)
Table 2  Data partition of the 
PlantDoc dataset
 
1 3
Page 7 of 23 
329

## [第 8 页]

L. Wei et al.
significant variability that may reduce the model’s ability to generalize across unseen data. 
60 categories from IP102 were randomly selected as training samples, while the remaining 
categories were equally divided to construct the validation and test sets. Figure 2 shows 
some of the images of IP102.
3.1.4  Locally collected dataset
We also use the maize dataset and the rice dataset collected in the local laboratory for the 
experiments. The maize dataset contains 16 categories totaling 466 images and the rice 
dataset contains 25 categories totaling 457 images. The two datasets differ significantly 
from the public dataset in several aspects. Firstly, the locally collected dataset was captured 
in a more complex real world. Secondly, the diversity of soil colors during the cultivation 
of crops, as well as the harsh weather conditions faced, undoubtedly increases the difficulty 
of image recognition. Figure 3 and Fig. 4 show some of the images from the two datasets. 
These locally collected datasets were chosen to better simulate the diverse and challenging 
conditions encountered in practical agricultural scenarios, providing a more realistic test for 
the model’s robustness and generalization ability.
The sample size of the locally collected dataset is relatively small. This limited sample 
size may hinder the model’s ability to capture sufficient variation in appearances and envi
ronmental conditions, potentially leading to poor generalization to other real-world sce
narios. The PlantVillage dataset covers a wide range of crop disease types and has a domain 
distribution similar to that of the locally collected dataset. The rich prior knowledge in simi
lar domains can help the model achieve effectiveness in new domains. Therefore, we use 
PlantVillage to construct the training and validation sets and the locally collected dataset to 
Fig. 4  Locally collected images of diseases in the rice dataset
 
Fig. 3  Locally collected images of diseases in the maize dataset
 
Fig. 2  Selected images from the IP102 dataset
 
1 3
329 
Page 8 of 23

## [第 9 页]

A lightweight few-shot learning model for crop pest and disease…
construct the test set. Table 3 shows the three division criteria for constructing the training, 
validation, and test sets for experiments.
3.2  Methods
This section delineates the architectural framework of LitePlantProto. LitePlantProto 
employs the ShuffleNetV2-x2 as its foundational backbone, extending from the initial con
volutional layer, Conv1, through to Stage4 of the network. The choice of ShuffleNetV2-x2 
as the backbone is motivated by its lightweight architecture, which offers a balance between 
computational efficiency and accuracy. This is particularly important for few-shot learn
ing in agricultural settings, where limited data is available. ShuffleNetV2’s efficient design 
allows LitePlantProto to process images quickly, which is essential for real-time applica
tions in fields with constrained resources. Additionally, its reduced parameter count helps 
prevent overfitting, enabling the model to generalize better from small datasets commonly 
found in agricultural tasks. In an effort to curtail the model’s parameters and mitigate the 
risk of overfitting, LitePlantProto has strategically excised the global pooling and fully con
nected layers that follow Stage4. Acknowledging the progression from Stage2 to Stage4 as 
a transition from the network’s superficial to profound layers—wherein the former encap
sulates the fine-grained details of the image and the latter the semantic essence—LitePlant
Proto integrates a CSASFF mechanism. This mechanism amalgamates the output features 
from Stage2, Stage3, and Stage4 across various scales, as articulated in Eq. (1).
 
Y = CSASFF(Fstage2, Fstage3, Fstage4)
(1)
where Y denotes multi-scale fusion features, Fstage2, Fstage3 and Fstage4 denote the fea
tures output from different stages of the backbone.
Partition
Training Set
Validation Set
Test Set
PV-Split-1
PlantVillage dataset 
(apples-3, blueberries-1, 
cherries-2, corn-3, 
grapes-3, citrus-1, 
peaches-2, bell pep
pers-1, potatoes-2, 
raspberries-1, soy
beans-1, pumpkins-1, 
strawberries-1)
PlantVillage 
dataset (apple-1, 
corn-1, grape-1, 
bell pepper-1, 
potato-1, 
strawberry-1)
Local 
dataset
PV-Split-2
PlantVillage dataset 
(apples-2, blueberries-1, 
cherries-1, corn-2, 
grapes-2, citrus-1, 
peaches-1, bell pep
pers-1, potatoes-1, 
Raspberry-1, Soybean-1, 
Pumpkin-1, Strawber
ry-1, Tomato-6)
PlantVillage 
(dataset apple-1, 
corn-1, grape-
1, potato-1, 
tomato-2)
Local 
dataset
PV-Split-3
PlantVillage dataset 
(apple-1, cherry-1, corn-
1, grape-1, peach-1, 
bell pepper-1, potato-1, 
strawberry-1, tomato-2)
PlantViliage 
dataset (apple-1, 
corn-1, grape-
1, potato-1, 
tomato-2)
Local 
dataset
Table 3  Three data partition for 
comparative experiments
 
1 3
Page 9 of 23 
329

## [第 10 页]

L. Wei et al.
LEAM is connected to the CSASFF module, and through the synergistic operation of 
DBCAM and ESAM in LEAM, the model is able to focus on the salient features of the image 
from different dimensions. Figure 5 demonstrates the model structure of LitePlantProto.
In terms of training strategy, this paper draws upon the work of (Lin et al 2022a) delin
eating the training process into three sub-phases: pre-learning, meta-learning, and meta-
testing. This paper substitutes domain-specific datasets across these sub-phases. Optimal 
recognition accuracy is achieved by using a large-scale generic domain dataset in the pre-
learning phase and the target domain dataset in the meta-learning and meta-testing phases. 
This paper selects ImageNet (Deng et al 2009) as the pre-training dataset. Following the 
pre-training phase, LitePlantProto engages in meta-learning and meta-testing on the target 
domain dataset.
The main process of training is as follows.
3.2.1  Pre-trained model import
The proposed model adopts the strategy of transfer learning to assign initialization param
eters for ShuffleNetV2 by importing the pre-trained model weights on ImageNet. The pre-
trained weights of the model are downloaded using Torchvision, a model library of PyTorch.
3.2.2  Retraining the network
This paper divides the dataset into meta-training dataset and meta-testing dataset. The input 
data is partitioned into a support set S = {(xi, yi)|i = 1, . . . , CK, yi ∈{1, . . . , C}} and a 
query set Q = {(xi, yi)|i = 1, . . . , CN, yi ∈{1, . . . , C}}. Both S and Q are fed into the 
LitePlantProto model. After feature extraction, the feature representations ES and EQ are 
obtained. Subsequently, the mean calculation is utilized to determine the cluster centers CS 
for each class within the support set. The Euclidean distance is employed as the similar
ity metric to compute the similarity measurement matrix between CS and EQ. Finally, the 
cross-entropy loss function E is minimized based on the similarity measurement matrix. The 
computation of the loss function is illustrated in Eq. (2).
Fig. 5  Model architecture of LitePlantProto
 
1 3
329 
Page 10 of 23

## [第 11 页]

A lightweight few-shot learning model for crop pest and disease…
 
E(W) = 1
n
∑
i
Ei = −1
n
∑
i
C
∑
c=1
yiclog(pic)
(2)
where W denotes the weight matrix of the convolutional layer in the model, n denotes the 
number of training samples, and i denotes the index subscripts of the training samples. C 
and c denote the number of categories and the category indexes, respectively. yic denotes 
the sign function, which is taken to be 1 when the training samples i are the same as c and 
0 when it is different. pic denotes the probability that the true category of training sample 
i is c.
3.2.3  Cross scale adaptive spatial feature fusion
Feature fusion methods retain a large amount of the original image information. However, 
these methods often overlook the actual contribution of spatial features of different scales 
to the recognition results. This oversight can lead to the introduction of too many redundant 
features, which negatively impact recognition accuracy. To address this issue, the Cross 
Scale Adaptive Spatial Feature Fusion (CSASFF) module is constructed in this section.
CSASFF is divided into two phases: fusion weight learning and adaptive intermixing. 
Given three input features x1 ∈RC×H×W , x2 ∈RC×H×W and x3 ∈RC×H×W , where C, 
H and W are the number of its channel, height and width. The primary task during the fusion 
weight learning phase is to compute the fusion weights aij, bij and cij, which represent the 
learned fusion weights at different spatial locations within the input features, as shown in 
Eq. (3).
 
aij =
eθaij
eθaij + eθbij + eθcij 
(3)
where subscripts i and j denote pixel locations in the 2D image. θaij, θbij and θcij then 
denote the offsetable parameters during the learning process. Equation (4) demonstrates the 
detailed calculation process of the feature fusion weight map.
 
α = Softmax(
W4Concat(W1x1, W2x2, W3x3))

(4)
where α denotes the 3-channel weight map jointly learned from the three input features, 
which correspond to the fusion weights of each of the three input features. W1, W2, and W3 
denote the parameters required to align the channels and spatial dimensions of x1, x2, and 
x3, respectively. This paper modifies the up-sampling and down-sampling strategies at each 
scale. For up-sampling, this paper applies a 1 × 1 convolution layer to reduce the number of 
channels in the feature map, and then upscales the resolution using interpolation. For down-
sampling, a 3 × 3 convolution layer with a stride of 2 is utilized. Concat denotes the cascade 
operation and W4 denotes the parameters required for further dimensionality reduction of 
the cascaded features, which can be specifically implemented using a 1 × 1 convolution. 
The Softmax function is used to ensure that the values of the weights are restricted to be 
between [0,1].
1 3
Page 11 of 23 
329

## [第 12 页]

L. Wei et al.
After obtaining the corresponding fusion weights for each feature, the fusion process is 
carried out as illustrated in Eq. (5).
 
y = α0∼1 · x1 + α1∼2 · x2 + α2∼3 · x3
(5)
where α0∼1, α1∼2, and α2∼3 denote the three channel vectors of the feature fusion weight 
map α, respectively, and the number of these channel vectors corresponds to the number of 
features to ensure the accurate integration of spatial features.
3.2.4  Lightweight and efficient attention module
This section introduces the lightweight and efficient attention module called LEAM, which 
consists of the Dual Branch Channel Attention Module (DBCAM) and the Efficient Spatial 
Attention Module (ESAM).
DBCAM is designed to enhance the critical channel information of a feature. Assum
ing that the backbone processed feature is I ∈RC×H×W , Fig. 6 shows the structure of 
DBCAM in detail. DBCAM contains two branches: Global Average Pooling (GAP) (Lin 
et al 2014) and Global Max Pooling (GMP). Firstly, the feature I is processed by GAP and 
GMP, resulting in Iavg ∈RC×1×1 and Imax ∈RC×1×1, respectively. GAP computes the 
mean value of the overall features, obtaining a feature vector that represents the global 
information of the image. This operation effectively avoids the increase in variance error 
caused by the restricted neighborhood size, making the model more focused on the image’s 
overall information. However, the GAP operation will inevitably introduce interference 
from background information. The averaging process tends to smooth out the contribution 
of more salient, localized features, which could diminish the model’s sensitivity to impor
tant but small regions in the image, such as specific object details. GMP compensates for 
the neglect of salient information by GAP. GMP calculates the highest response value of 
the overall features, which helps to filter out irrelevant information. This process enhances 
the role of the extreme response region in image recognition. Moreover, GMP avoids the 
mean shift problem that can be caused by parameter errors in convolution operations, fur
ther improving the robustness of the model in detecting and recognizing key image regions. 
Together, the combination of GAP and GMP in the LEAM module ensures that the model 
balances global context with the preservation of critical local details, thus mitigating noise 
interference and improving the quality of the learned features.
Inspired by ECA (Wang et al 2020), DBCAM utilizes adaptive 1-dimensional convo
lution instead of the MLP, enabling parameter sharing across branches and adaptive ker
Fig. 6  The Structure of DBCAM
 
1 3
329 
Page 12 of 23

## [第 13 页]

A lightweight few-shot learning model for crop pest and disease…
nel size generation. Compared to MLP, 1-dimensional convolution offers enhanced local 
feature extraction and significantly reduces computational parameters. Given the channel 
dimension C, the kernel size k can be adaptively determined by the following equation:
 
k =

log2(C)
γ
+ b
γ

odd

(6)
where γ and b are set to 2 and 1, respectively.
After 
the 
shared 
1-dimensional 
convolution, 
vectors 
Pgap ∈RC×1×1 
and 
Pgmp ∈RC×1×1 are extracted. these vectors are then processed by the Sigmoid activation 
function, which constrains the values to simulate a probability distribution. The outputs of 
the activation function are βgap and βgmp, representing global and local significance atten
tion feature maps, respectively. These feature maps are then multiplied by the original input 
features to obtain the globally augmented feature Fgap_aug ∈RC×H×W and the locally 
enhanced features Fgmp_aug ∈RC×H×W . Finally, ⊕ is used to fuse the two, enhancing 
the key channel information of the feature. Equation (7) illustrates the specific process of 
DBCAM.
 
FDBCAM = I ∗σ
(
Conv1d
(
GAP (I) ))
+ I ∗σ
(
Conv1d
(
GMP (I) ))
= Fgap_aug + Fgmp_aug

(7)
where Conv1d represents the shared 1-dimensional convolution, σ represents the Sigmoid 
activation function.
ESAM is used to enhance the key spatial information of the features. Figure 7 illustrates 
the structure of ESAM in detail. Assuming that the input features are I ∈RC×H×W , the 
spatial features of I are aggregated using GAP to obtain the pooled vector P ∈RC×1×1. To 
ensure alignment with I in the spatial dimension, ESAM expands P in the spatial dimension. 
Subsequently, ESAM cascades P and I to fuse the information of the two, and obtains the 
Fig. 7  The Structure of ESAM
 
1 3
Page 13 of 23 
329

## [第 14 页]

L. Wei et al.
fused feature IF used ∈R2C×H×W . In order to achieve channel dimensionality reduction 
and not to increase the number of model parameters additionally, ESAM uses a 1 × 1 deep 
convolutional compression IF used of the channel information to obtain the adaptive spatial 
fusion weight A ∈R1×H×W , and the data in A represents the pixel of the correspond
ing position in the I importance level. Finally, A is multiplied element-by-element with 
I to obtain the spatially enhanced feature Fspatial_aug. Equation (8) describe its specific 
process.
 
Fspatial_aug = σ
(
Wθ
(
Concat(GAP(I), I)))
× I
= A × I

(8)
where Concat denotes the cascade operation, Wθ denotes the deep convolution parameter, 
and σ denotes the Sigmoid activation function. In summary, ESAM is a pest region oriented 
lightweight spatial attention module that can selectively enhance and suppress different 
regions of an image.
4  Experimental results
The experiments are conducted on Linux system with Inter-Core i9-12900K CPU and 
NVIDIA RTX 4090 GPU. Pytorch is used as the deep learning framework with version of 
1.12.1. The training samples are cropped to 84×84 during the experiment. Adam was used 
as the optimizer. The learning rate decay step was set to 1. The exponential decay rates β1 
and β2 were set to 0.9 and 0.999, respectively. The initial learning rate was set to 0.0001. 
Regarding the parameter settings for the C-way K-shot task, the number of fixed categories 
C was set to 5, and the number of samples K was set to 5, 10, and 20, respectively.
4.1  Evaluation indicators
The experiments use the accuracy rate as an evaluation index, which indicates the ratio 
of the number of correctly recognized samples to the total number of samples, and the 
specific formula is shown in Eq. (9). In addition to accuracy, the number of Floating Point 
Operations (FLOPs) is also considered as a secondary evaluation metric. FLOPs measure 
the computational cost of the model by counting the total number of arithmetic operations 
required during both the training and inference processes. This metric is particularly useful 
for assessing the efficiency of the model in terms of computational resources, with a lower 
FLOPs value indicating a more efficient model.
 
Accuracy =
TP + TN
TP + TN + FP + FN 
(9)
where TP denotes true cases, specifically the number of samples that are positive in both 
actual and predicted judgments. Similarly, TN denotes true counterexamples, specifically 
the number of samples that are negative in both actual and predicted judgments. In contrast, 
FP denotes a false positive case, which is the number of samples that are actually nega
1 3
329 
Page 14 of 23

## [第 15 页]

A lightweight few-shot learning model for crop pest and disease…
tive cases but are incorrectly determined to be positive cases in the prediction. Finally, FN 
represents a false counterexample, which refers to the number of samples that are actually 
positive but are incorrectly determined to be negative in the prediction.
4.2  Performance on local datasets
This subsection evaluates the cross-domain recognition capability of the model using locally 
collected maize and rice datasets.
As shown in Table 4 and Table 5, LitePlantProto maintains high recognition accuracy 
under all three criteria during training, even when confronted with local datasets featuring 
more intricate backgrounds. This robustly validates LitePlantProto’s superior cross-domain 
recognition capability, showcasing its exceptional adaptability for accurately identifying 
crop pests and diseases across diverse scenarios
4.3  Performance on the PlantDoc dataset
As shown in Table 6, LitePlantProto, under the PlantDoc-Split-1 segmentation criterion, 
demonstrates remarkable recognition accuracies of 63.20%, 74.79%, and 76.79% for 
the selected experimental settings with K values of 5, 10, and 20, respectively. Notably, 
LitePlantProto outperforms the TC-Loss model in both 5-shot and 10-shot scenarios, 
enhancing recognition accuracy by 5.84% and 4.02%, respectively. However, under the 
20-shot setting, a slight reduction of 0.54% in accuracy compared to TC-Loss is observed. 
This is likely due to the increased complexity of the task with more data, which could 
affect the model’s performance. Shifting to the PlantDoc-Split-2 segmentation criterion, 
LitePlantProto maintains its competitiveness, achieving accuracies of 55.34%, 62.99%, and 
70.42% under the same K-value configurations. Where, LitePlantProto improves upon TC-
Loss by 2.21% and 0.91% in 5-shot and 10-shot scenarios, respectively, while decreases 
1.80% under 20-shot, suggesting potential for further optimization. These experimental 
results show LitePlantProto’s robust performance in intricate dataset. ​Bold values​ in Tables 
Model
5-shot
10-shot
20-shot
PV-Split-1
LitePlantProto
89.60%
93.28%
97.60%
PV-Split-2
LitePlantProto
72.37%
78.80%
79.22%
PV-Split-3
LitePlantProto
74.43%
83.64%
91.50%
Table 5  Experimental results on 
the local rice dataset
 
Model
5-shot
10-shot
20-shot
PV-Split-1
LitePlantProto
86.80%
91.62%
92.32%
PV-Split-2
LitePlantProto
83.63%
85.60%
87.92%
PV-Split-3
LitePlantProto
65.60%
71.54%
79.90%
Table 4  Experimental results on 
the local maize dataset
 
1 3
Page 15 of 23 
329

## [第 16 页]

L. Wei et al.
6, 7, 8, 9, 10, 11 indicate the ​highest accuracy achieved​ among compared methods for each 
experimental setting.
4.4  Performance on the IP102 dataset
Table 7 shows the experimental results of LitePlantProto on the IP102 dataset in compari
son with the mainstream models. The recognition accuracies of the different models on the 
IP102 dataset are significantly lower compared to PlantVillage and PlantDoc due to the fact 
that the IP102 dataset has a more complex and varied image scene. The results show that 
compared with the current mainstream models, LitePlantProto achieves the highest recogni
tion accuracies at 5-shot, 10-shot, and 20-shot settings, which demonstrates excellent few-
shot crop pest recognition capability.
4.5  Performance on the PlantVillage dataset
Table 8 shows the results of LitePlantProto compared with mainstream models. LitePlant
Proto, under the Data-Split-1 segmentation criterion, achieves recognition accuracies 
of 85.40%, 88.20%, and 92.80% with K values of 5, 10, and 20, respectively. Notably, 
LitePlantProto outperforms the TC-Loss model in both 5-shot and 10-shot scenarios, 
enhancing recognition accuracy by 0.60% and 0.20%, respectively. However, under the 
20-shot setting, the accuracy decreases by 2.24% compared to TC-Loss. This drop is likely 
related to the Tomato-10 category, as it may present more challenges in generalization. 
Shifting to the Data-Split-2 segmentation criterion, LitePlantProto achieves recognition 
accuracies of 92.64%, 95.49%, and 97.12% under the three K-value settings, respectively. 
Under the 5-shot setting, it is 1.43% lower than the PEAM. Under the 10-shot and 20-shot 
settings, it improves by 0.16% and 1.09% compared to PEAM, respectively. Under the 
partition criteria of Data-Split-3, LitePlantProto achieves recognition accuracies of 91.20%, 
94.00%, and 95.33%, respectively. Under the 5-shot setting, the recognition accuracy of 
LitePlantProto is 0.63% lower than that of PEAM. Under the 10-shot and 20-shot settings, 
the recognition accuracy of LitePlantProto is 0.88% and 1.60% higher than that of PEAM, 
Model
5-shot
10-shot
20-shot
Iterative SS (Li and Chao 2021)
44.22%
48.34%
55.58%
PEAM (Lin et al 2022b)
52.33%
58.60%
64.20%
TC-Loss (Garg and Singh 2023)
52.87%
59.63%
64.66%
LitePlantProto
53.43%
62.90%
65.20%
Table 7  Experimental results on 
the IP102 dataset
 
Model
5-shot
10-shot
20-shot
PlantDoc-Split-1
TC-Loss (Garg and Singh 2023)
57.36%
70.77%
77.33%
LitePlantProto
63.20%
74.79%
76.79%
PlantDoc-Split-2
TC-Loss (Garg and Singh 2023)
53.13%
62.08%
72.22%
LitePlantProto
55.34%
62.99%
70.42%
Table 6  Experimental results on 
the PlantDoc dataset
 
1 3
329 
Page 16 of 23

## [第 17 页]

A lightweight few-shot learning model for crop pest and disease…
respectively. In summary, LitePlantProto demonstrates excellent performance on the Plant
Village public dataset.
The performance differences between IP102 and PlantVillage datasets primarily stem 
from their inherent task complexities and visual characteristics. The proposed LitePlant
Proto model demonstrated superior performance compared to state-of-the-art (SOTA) meth
ods, achieving 92.8% accuracy on the PlantVillage dataset for plant disease classification. 
Furthermore, the model exhibited remarkable generalization capabilities by extending its 
utility beyond plant disease classification to pest identification, where it attained 65.2% 
accuracy on the challenging IP102 benchmark. This dual success highlights LitePlantPro
Partition
Model
5-shot
10-shot
20-shot
Data-Split-1
Baseline (Li and 
Chao 2021)
46.70%
64.00%
73.20%
Single SS (Li and 
Chao 2021)
50.90%
66.70%
74.70%
Iterative SS (Li 
and Chao 2021)
53.10%
68.80%
75.60%
Lin (Lin et al 
2022a)
78.40%
82.40%
84.50%
PEAM (Lin et al 
2022b)
79.16%
82.86%
84.99%
TC-Loss (Garg 
and Singh 2023)
84.80%
88.00%
95.04%
LitePlantProto
85.40%
88.20%
92.80%
Data-Split-2
Baseline (Li and 
Chao 2021)
68.50%
78.70%
89.10%
Single SS (Li and 
Chao 2021)
74.70%
85.70%
89.70%
Iterative SS (Li 
and Chao 2021)
76.90%
89.20%
91.90%
Lin (Lin et al 
2022a)
92.20%
94.00%
95.10%
PEAM (Lin et al 
2022b)
94.07%
95.33%
96.03%
TC-Loss (Garg 
and Singh 2023)
88.40%
88.20%
95.00%
LitePlantProto
92.64%
95.49%
97.12%
Data-Split-3
Baseline (Li and 
Chao 2021)
63.10%
77.20%
89.30%
Single SS (Li and 
Chao 2021)
67.60%
79.90%
90.10%
Iterative SS (Li 
and Chao 2021)
69.30%
80.80%
91.50%
Lin (Lin et al 
2022a)
91.10%
92.80%
93.40%
PEAM (Lin et al 
2022b)
91.83%
93.12%
93.73%
TC-Loss (Garg 
and Singh 2023)
84.20%
89.70%
91.70%
LitePlantProto
91.20%
94.00%
95.33%
Table 8  Experimental results on 
the PlantVillage dataset com
pared to mainstream models
 
1 3
Page 17 of 23 
329

## [第 18 页]

L. Wei et al.
to’s versatility in addressing diverse agricultural vision tasks, bridging the gap between 
disease diagnosis and pest detection within a unified lightweight framework.
4.6  Ablation study
The ablation experiments are executed in order to analyze the validity of the proposed mod
ules such as CSASFF, DBCAM and ESAM. The ablation experiments use ShuffleNetV2 
pre-trained on ImageNet as Baseline and PlantVillage as the experimental dataset. Under 
the same experimental setup, different models are constructed to test the recognition accu
racy under 5-shot, 10-shot, and 20-shot settings.
Model
Accuracy↑
Param
eters↓ (K)
FLOPs↓ (M)
Baseline
86.15%
3342.05
172.96
Baseline+SE (Hu et al 2018)
86.88%
3461.12
173.21
Baseline+CBAM (Woo et al 
2018)
87.31%
3461.22
173.45
Baseline+BAM (Park et al 
2018)
87.24%
3649.74
176.58
Baseline+ECA (Wang et al 
2020)
87.43%
3342.06
172.99
Baseline+LEAM
87.80%
3344.99
173.05
Table 11  Experimental results 
comparing LEAM with main
stream attention modules
 
Model
5-shot
10-shot
20-shot
Baseline
82.57%
86.15%
88.20%
Baseline+Add
82.98%
86.78%
89.16%
Baseline+Concat
83.04%
86.96%
90.12%
Baseline+CSASFF
83.60%
87.24%
90.80%
Table 10  Experimental results 
comparing CSASFF with tradi
tional feature fusion methods
 
Partition Model
5-shot
10-shot
20-shot
Data-
Split-1
Baseline
82.57%
86.15%
88.20%
Baseline+CSASFF
83.60%
87.24%
90.80%
Baseline+CSASFF+DBCAM 84.26%
87.96%
91.43%
Baseline+CSASFF+DBCA
M+ESAM
85.40% 88.20% 92.80%
Data-
Split-2
Baseline
91.40%
93.20%
95.12%
Baseline+CSASFF
92.20%
93.88%
96.36%
Baseline+CSASFF+DBCAM 92.42%
94.76%
96.84%
Baseline+CSASFF+DBCA
M+ESAM
92.64% 95.49% 97.12%
Data-
Split-3
Baseline
88.28%
92.50%
93.73%
Baseline+CSASFF
89.92%
93.40%
94.72%
Baseline+CSASFF+DBCAM 90.78%
93.83%
95.17%
Baseline+CSASFF+DBCA
M+ESAM
91.20% 94.00% 95.33%
Table 9  Results of ablation ex
periments on the PlantVillage
 
1 3
329 
Page 18 of 23

## [第 19 页]

A lightweight few-shot learning model for crop pest and disease…
Different partitions of the source and target domains in the dataset may introduce dif
ferent transfer learning challenges, depending on how well the knowledge from the source 
domain aligns with the target domain. So the results are different for different datasplits. As 
shown in Table 9, While the baseline model demonstrates decent performance, the progres
sive integration of CSASFF, DBCAM, and ESAM modules significantly improves accuracy 
through their complementary mechanisms. CSASFF enhances disease-relevant features by 
assigning them greater fusion weights, while DBCAM strengthens channel-wise representa
tions and ESAM improves spatial attention to key disease regions.
4.6.1  Effectiveness of CSASFF
Table 10 presents a comparative experimental result between CSASFF and other feature 
fusion methods under the Data-Split-1 partition criteria for 5-shot, 10-shot, and 20-shot 
scenarios. The "Add" operation spatially and channel-wise aligns the outputs from three net
work stages and then sums them. The "Concat" operation concatenates the aligned outputs 
from the three network stages along the channel dimension, followed by a 1x1 convolu
tion to reduce the channel dimension and restore the feature shape. The model employing 
CSASFF achieves the highest recognition accuracy across all three K-value settings. Fur
thermore, regardless of the feature fusion method used, the model’s recognition accuracy 
is improved compared to the Baseline. By fusing shallow and deep features, the model can 
better utilize image detail and semantic information.
4.6.2  Effectiveness of LEAM
Representing the 10-shot setting under Data-Split-1, Table 11 demonstrates the comparative 
experimental results of LEAM with mainstream attention modules in terms of recognition 
accuracy, parameter count, and FLOPs. Compared to mainstream attention modules, LEAM 
leads with a recognition accuracy of 87.80%. In terms of parameters and FLOPs, LEAM is 
only slightly higher than ECA but significantly lower than other attention modules. LEAM 
achieves a notable 1.43% improvement over ECA without introducing excessive compu
tational cost. The experimental results demonstrate that the LEAM is a lightweight and 
efficient attention module.
4.6.3  Model complexity analysis: parameters and FLOPs evaluation
This subsection focuses on analyzing the parameters and FLOPs of LitePlantProto. As 
shown in Table 12, the parameters and FLOPs of DBCAM and ESAM in LEAM produce 
only a slight increase compared to Baseline. Although adding the CSASFF module to the 
Table 12  The number of model parameters and FLOPs
Model
Parameters(B)
Param Inc(B)
FLOPs(M)
Baseline
3342052
-
172.96
Baseline+DBCAM
3342057
5
173.00
Baseline+DBCAM+ESAM
3344985
2928
173.05
Baseline+DBCAM+ESAM+CSASFF
4157500
812515
267.90
1 3
Page 19 of 23 
329

## [第 20 页]

L. Wei et al.
model significantly increases the parameter increments and FLOPs of the model, LitePlant
Proto has strong lightweight characteristics.
5  Discussion
This paper presents a lightweight few-shot learning model for crop pest and disease iden
tification. While the results demonstrate promising performance, several aspects warrant 
further discussion, particularly in terms of practical implications.
The model’s success can be attributed to three main architectural innovations. First, the 
CSASFF module effectively balances feature contributions from different network depths, 
with a 2.6% accuracy improvement in 20-shot under Data-Split-1 as shown in Table 9. And 
adaptive weight learning outperforms simple concatenation or addition operations, sup
ported by the data in Table 10. Second, the dual-branch design in DBCAM captures channel 
information, with experimental results showing it contributes to a 0.63% accuracy boost in 
20-shot under Data-Split-1 while adding minimal parameters, as detailed in Table 12. Third, 
ESAM’s efficient spatial attention mechanism provides a 1.37% accuracy improvement in 
20-shot under Data-Split-1. And LEAM using 3.36% fewer parameters than CBAM, dem
onstrated in Table 11.
The model demonstrates robust performance in cross-domain scenarios, achieving accu
racy ranging from 65.60% to 97.60% on locally collected datasets featuring complex back
grounds, as shown in Tables 4 and 5. These results indicate that the proposed multi-scale 
feature fusion approach successfully addresses real-world variability in agricultural set
tings. However performance varies across different dataset splits. For instance, in the maize 
dataset under 5-shot conditions, accuracy varies between 65.60% and 86.80% depending on 
the specific data partition. This variation underscores the continued importance of source-
target domain similarity in achieving optimal model performance.
By automating the detection of plant diseases, it offers the possibility of improving crop 
management, reducing yield loss, and minimizing the use of pesticides, thereby contribut
ing to more sustainable agricultural practices. Early detection of disease can enable timely 
intervention, which is crucial for mitigating the spread of infections and improving crop 
productivity.
The model is designed to meet the demands of mobile devices by leveraging a small 
number of parameters and ensuring fast computation speed. This study deployed the model 
on a mobile mini-program. This deployment demonstrates that the model is well-suited 
for real-world applications on mobile devices, efficiently addressing the requirements of 
diverse practical scenarios. Although the model retains a lightweight characteristic, fur
ther analysis is necessary to evaluate its actual performance on mobile devices, specifically 
regarding inference speed, memory usage, and other constraints in resource-constrained 
environments. This step is essential for verifying the feasibility of deploying the model in 
real-world applications.
Regarding ethical considerations, the use of AI in agricultural disease identification raises 
several concerns. One key issue is the potential for bias in the model due to imbalances in 
training data or geographic variability in disease symptoms. To mitigate this, this study 
recommends the inclusion of a diverse set of datasets from different regions and conditions 
to ensure that the model is generalizable and does not inadvertently favor certain crops or 
1 3
329 
Page 20 of 23

## [第 21 页]

A lightweight few-shot learning model for crop pest and disease…
regions. Additionally, while AI can improve the accuracy and speed of disease detection, it 
is important to consider its role in decision-making. The model should be viewed as a tool 
to assist, not replace, expert human judgment.
6  Conclusions
In this paper, a lightweight and efficient attention-based model for crop pest and disease 
recognition is proposed. It is able to meet the demand for mobile devices by virtue of a 
small number of parameters and fast computing speed. The model uses the pre-trained 
ShuffleNetV2 on ImageNet as the backbone. Considering the limitations of traditional fea
ture fusion methods, this paper builds the CSASFF module for multi-scale feature fusion, 
which reduces the redundancy of features while avoiding interference between different 
scales. In addition, this paper enhances the salient features of an image from both channel 
and spatial dimensions and proposes a lightweight and efficient attention module, LEAM. 
The DBCAM in LEAM constructs a global average pooling branch and a global maxi
mum pooling branch, which achieves the enhancement of the channel key information by 
capturing the global salient features and local salient features of the image. The ESAM in 
LEAM, on the other hand, aggregates the overall image information and uses cascade and 
deep convolution to adaptively generate spatial fusion weights. And this paper describes 
the dataset and the division method. Finally, this paper introduces the ablation experiments 
related to the proposed module and the comparison experiments with SOTA models. The 
results prove that LitePlantProto has effectiveness in the recognition of pests and diseases 
and outperforms SOTA models.
LitePlantProto adopts CSASFF to aggregate shallow and deep features of the model. 
Although this module can flexibly assign fusion weights to features at different scales and 
effectively remove redundant features, its focus is on the fusion of multi-scale features, 
and the fusion method is relatively simple, which is not able to capture more complex fea
ture interactions through higher-order feature expressions, and thus the model is unable to 
extract more fine-grained image information. On the other hand, adaptive spatial feature 
fusion involves the adjustment of more learnable parameters, which leads to the fact that 
this fusion method often needs to re-learn and adjust the parameters to adapt to a completely 
new environment when encountering data from different domains or different distributions. 
The future work is to further improve the proposed model to overcome the limitations of 
the current model and combine all datasets to address the inherent challenges of joint pest-
disease recognition.
Author contributions  L.W. wrote the main manuscript text. J.T. performed the validation. C.J. and C.P.M. 
performed the formal analysis. All authors reviewed the manuscript.
Data availability  Data is provided within the manuscript.
Declarations
Conflict of interest  The authors declare no competing interests.
Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, 
which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as 
1 3
Page 21 of 23 
329

## [第 22 页]

L. Wei et al.
you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons 
licence, and indicate if changes were made. The images or other third party material in this article are 
included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. 
If material is not included in the article’s Creative Commons licence and your intended use is not permitted 
by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the 
copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.
References
Bachhal P, Kukreja V, Ahuja S et al (2024) Maize leaf disease recognition using prf-svm integration: a break
through technique. Sci Rep 14:10219 (​h​t​t​p​s​:​/​/​a​p​i​.​s​e​m​a​n​t​i​c​s​c​h​o​l​a​r​.​o​r​g​/​C​o​r​p​u​s​I​D​:​2​6​9​5​6​4​8​9​0)
Bala M, Bansal SK (2024) Investigating a spectrum of machine learning methods for leaf disease detection 
in pepper, potato, and tomato. ECS J Solid State Sci Technol 13(10):107003. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​4​9​/​2​
1​6​2​-​8​7​7​7​/​a​d​8​3​f​2​
Chang B, Wang Y, Zhao X et al (2024) A general-purpose edge-feature guidance module to enhance vision 
transformers for plant disease identification. Expert Syst Appl 237:121638. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​e​s​
w​a​.​2​0​2​3​.​1​2​1​6​3​ (​h​t​t​p​s​:​/​/​w​w​w​.​s​c​i​e​n​c​e​d​i​r​e​c​t​.​c​o​m​/​s​c​i​e​n​c​e​/​a​r​t​i​c​l​e​/​p​i​i​/​S​0​9​5​7​4​1​7​4​2​3​0​2​1​4​0​1)
Deng J, Dong W, Socher R et al (2009) Imagenet: a large-scale hierarchical image database. In 2009 IEEE 
Conf Comput Vision Pattern Recognit. https://doi.org/10.1109/CVPR.2009.5206848
Ding Y, Tian X, Yin L et al (2019) Multi-scale relation network for few-shot learning based on meta-learning. 
In: Tzovaras D, Giakoumis D, Vincze M et al (eds) Computer vision systems. Springer International 
Publishing, Cham
Ferentinos KP (2018) Deep learning models for plant disease detection and diagnosis. Comput Electron 
Agric 145:311–318. https://doi.org/10.1016/j.compag.2018.01.009
Garg S, Singh P (2023) An aggregated loss function based lightweight few shot model for plant leaf disease clas
sification. Multimedia Tools Appl 82(15):23797–23815. https://doi.org/10.1007/s11042-023-14372-7
Gole P, Bedi P, Marwaha S et al (2023) Trincnet: a lightweight vision transformer network for identification 
of plant diseases. Front Plant Sci 14:1221557. https://doi.org/10.3389/fpls.2023.1221557
Hu J, Shen L, Sun G (2018) Squeeze-and-excitation networks. In 2018 IEEE/CVF Conf on Comput Vision 
Pattern Recognit. https://doi.org/10.1109/CVPR.2018.00745
Hughes DP, Salathe M (2016) An open access repository of images on plant health to enable the development 
of mobile disease diagnostics. arXiv:1511.08060
Jamjoom M, Elhadad A, Abulkasim H et al (2023) Plant leaf diseases classification using improved k-means 
clustering and svm algorithm for segmentation. Comput Mater Continua 76(1):367–382. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​
/​1​0​.​3​2​6​0​4​/​c​m​c​.​2​0​2​3​.​0​3​7​3​1​0​ (​h​t​t​p​s​:​/​/​w​w​w​.​s​c​i​e​n​c​e​d​i​r​e​c​t​.​c​o​m​/​s​c​i​e​n​c​e​/​a​r​t​i​c​l​e​/​p​i​i​/​S​1​5​4​6​2​2​1​8​2​3​0​0​2​3​5​7)
Kalpana P, Anandan R, Hussien AG et al (2024) Plant disease recognition using residual convolutional 
enlightened swin transformer networks. Sci Rep 14:8660 (​h​t​t​p​s​:​/​/​a​p​i​.​s​e​m​a​n​t​i​c​s​c​h​o​l​a​r​.​o​r​g​/​C​o​r​p​u​s​I​D​:​
2​6​9​1​5​5​6​2​2)
Kim J, Chi M (2021) Saffnet: self-attention-based feature fusion network for remote sensing few-shot scene 
classification. Remote Sens 13(13):2532. https://doi.org/10.3390/rs13132532
Li Y, Chao X (2021) Semi-supervised few-shot learning approach for plant diseases recognition. Plant Meth
ods 17:1–10. https://doi.org/10.1186/s13007-021-00770-1
Lin H, Tse R, Tang SK et al (2022) Few-shot learning approach with multi-scale feature fusion and atten
tion for plant disease recognition. Front Plant Sci 13:907916. https://doi.org/10.3389/fpls.2022.907916
Lin H, Tse R, Tang SK et al (2022) The positive effect of attention module in few-shot learning for plant 
disease recognition. In 2022 5th Int Conf Pattern Recognit Artif Intell (PRAI). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​
P​R​A​I​5​5​8​5​1​.​2​0​2​2​.​9​9​0​4​0​4​6
Lin M, Chen Q, Yan S (2014) Network in network. arXiv:1312.4400
Liu B, Cao Y, Lin Y et al (2020) Negative margin matters: understanding margin in few-shot classification. 
In: Vedaldi A, Bischof H, Brox T et al (eds) Computer vision - ECCV 2020. Springer International 
Publishing, Cham, pp 438–455
Liu C, Fu Y, Xu C et al (2021) Learning a few-shot embedding model with contrastive learning. Proc AAAI 
Conf Artif Intell 35(10):8635–8643. https://doi.org/10.1609/aaai.v35i10.17047
Liu S, Huang D, Wang Y (2019) Learning spatial fusion for single-shot object detection. arXiv:1911.09516
Ma N, Zhang X, Zheng HT et al (2018) Shufflenet v2: practical guidelines for efficient cnn architecture 
design. In: Ferrari V, Hebert M, Sminchisescu C et al (eds) Computer vision - ECCV 2018. Springer 
International Publishing, Cham, pp 122–138
1 3
329 
Page 22 of 23

## [第 23 页]

A lightweight few-shot learning model for crop pest and disease…
Ma R, Li S, Zhang B et al (2023) Flexible and generalized real photograph denoising exploiting dual meta 
attention. IEEE Trans Cybern 53(10):6395–6407. https://doi.org/10.1109/TCYB.2022.3170472
Ma R, Zhang Y, Zhang B et al (2024) Learning attention in the frequency domain for flexible real photograph 
denoising. IEEE Trans Image Process 33:3707–3721. https://doi.org/10.1109/TIP.2024.3404253
Mu J, Feng Q, Yang J et al (2024) Few-shot disease recognition algorithm based on supervised contrastive 
learning. Front Plant Sci 15:1341831
Nigam S, Jain R (2020) Plant disease identification using deep learning: a review. Indian J Agric Sci 
90(2):249–257
Pacal I (2024) Enhancing crop productivity and sustainability through disease identification in maize leaves: 
exploiting a large dataset with an advanced vision transformer model. Expert Syst Appl 238:122099. 
https://doi.org/10.1016/j.eswa.2023.122099 (​h​t​t​p​s​:​/​/​w​w​w​.​s​c​i​e​n​c​e​d​i​r​e​c​t​.​c​o​m​/​s​c​i​e​n​c​e​/​a​r​t​i​c​l​e​/​p​i​i​/​S​0​9​5​7​4​
1​7​4​2​3​0​2​6​0​1​5)
Pallathadka H, Ravipati P, Sekhar Sajja G et al (2022) Application of machine learning techniques in rice leaf 
disease detection. Mater Today Proc 51:2277–2280
Park J, Woo S, Lee JY, et al (2018) Bam: Bottleneck attention module. arXiv:1807.06514
Rezaei M, Diepeveen D, Laga H et al (2024) Plant disease recognition in a low data scenario using few-shot 
learning. Comput Electron Agric 219:108812. https://doi.org/10.1016/j.compag.2024.108812 (​h​t​t​p​s​:​/​/​w​
w​w​.​s​c​i​e​n​c​e​d​i​r​e​c​t​.​c​o​m​/​s​c​i​e​n​c​e​/​a​r​t​i​c​l​e​/​p​i​i​/​S​0​1​6​8​1​6​9​9​2​4​0​0​2​0​3​5)
Sachdeva G, Singh P, Kaur P (2021) Plant leaf disease classification using deep convolutional neural network 
with bayesian learning. Materials Today: Proceedings 45:5584–5590. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​m​a​t​p​r​
.​2​0​2​1​.​0​2​.​3​1​2​, ​h​t​t​p​s​:​/​/​w​w​w​.​s​c​i​e​n​c​e​d​i​r​e​c​t​.​c​o​m​/​s​c​i​e​n​c​e​/​a​r​t​i​c​l​e​/​p​i​i​/​S​2​2​1​4​7​8​5​3​2​1​0​1​4​1​1​5, second Interna
tional Conference on Aspects of Materials Science and Engineering (ICAMSE 2021)
Schwarz Schuler JP, Roman S, Abdel-nasser M et al (2022) Color-aware two-branch dcnn for efficient plant 
disease classification. Mendel 28:55–62. https://doi.org/10.13164/mendel.2022.1.055
Schwarz Schuler JP, Roman S, Abdel-nasser M et al (2022) Grouped pointwise convolutions reduce param
eters in convolutional neural networks. Mendel 28:23–31. https://doi.org/10.13164/mendel.2022.1.023
Singh D, Jain N, Jain P, et al (2020) Plantdoc: a dataset for visual plant disease detection. In: CoDS COMAD 
2020: Proceedings of the 7th ACM IKDD CoDS and 25th COMAD, SIGKDD, pp 249–53, coDS 
COMAD 2020: 7th ACM IKDD CoDS and 25th COMAD, 5-7 Jan. 2020, Hyderabad
Snell J, Swersky K, Zemel R (2017) Prototypical networks for few-shot learning. In: Proceedings of the 
31st International Conference on Neural Information Processing Systems. Curran Associates Inc., Red 
Hook, NY NIPS’17, p 4080-4090
Sung F, Yang Y, Zhang L et al (2018) Learning to compare: Relation network for few-shot learning. In 2018 
IEEE/CVF Conf Comput Vision and Pattern Recognit. https://doi.org/10.1109/CVPR.2018.00131
Sunil CK, Jaidhar CD, Patil N (2023) Tomato plant disease classification using multilevel feature fusion with 
adaptive channel spatial and pixel attention mechanism. Expert Syst Appl 228:120381. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​
1​0​.​1​0​1​6​/​j​.​e​s​w​a​.​2​0​2​3​.​1​2​0​3​8​1​ (​h​t​t​p​s​:​/​/​w​w​w​.​s​c​i​e​n​c​e​d​i​r​e​c​t​.​c​o​m​/​s​c​i​e​n​c​e​/​a​r​t​i​c​l​e​/​p​i​i​/​S​0​9​5​7​4​1​7​4​2​3​0​0​8​8​3​7)
Uskaner Hepsağ P (2023) Efficient plant disease identification using few-shot learning: a transfer learning 
approach. Multimed Tools Appl 83:1–16. https://doi.org/10.1007/s11042-023-17824-2
Vinyals O, Blundell C, Lillicrap T et al (2016) Matching networks for one shot learning. In: Lee D, Sugiyama 
M, Luxburg U et al (eds) Advances in neural information processing systems. Curran Associates Inc, 
New York
Wang Q, Wu B, Zhu P et al (2020) Eca-net: efficient channel attention for deep convolutional neural net
works. In 2020 IEEE/CVF Conf Comput Vision Pattern Recognit (CVPR). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​C​V​
P​R​4​2​6​0​0​.​2​0​2​0​.​0​1​1​5​5​
Woo S, Park J, Lee JY et al (2018) Cbam: convolutional block attention module. In: Ferrari V, Hebert M, 
Sminchisescu C et al (eds) Computer vision - ECCV 2018. Springer International Publishing, Cham, 
pp 3–19
Wu X, Zhan C, Lai YK et al (2019) Ip102: a large-scale benchmark dataset for insect pest recognition. In 2019 
IEEE/CVF Conf Comput Vision Pattern Recognit (CVPR). https://doi.org/10.1109/CVPR.2019.00899
Xie J, Long F, Lv J, et al (2022) Joint distribution matters: deep brownian distance covariance for few-shot 
classification. arXiv:2204.04567
Publisher's Note  Springer Nature remains neutral with regard to jurisdictional claims in published maps and 
institutional affiliations.
1 3
Page 23 of 23 
329