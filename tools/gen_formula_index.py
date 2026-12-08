# -*- coding: utf-8 -*-
import re,os,glob,io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')

# ---- 1. 从词典抓 F 编号 -> (文件名, 完整标题) ----
anchors={}
for p in sorted(glob.glob('📐 公式词典/*.md')):
    fn=os.path.basename(p)[:-3]
    s=open(p,encoding='utf-8').read()
    for m in re.finditer(r'^### (F-\d{2})\s+(.+)$',s,re.M):
        anchors[m.group(1)]=(fn,(m.group(1)+" "+m.group(2)).strip())
print('词典条目数',len(anchors))

D={
'01 Good Enough Embedding':[('F-06','$\\exp(-d/\\tau)$ 加权投票','替代原型，零训练分类器'),('F-02','$\\cos=\\hat a^\\top\\hat b$','算样本间相似度'),('F-36','$\\Sigma=V\\Lambda V^\\top$','PCA 降维 / 白化去噪')],
'02 FewMMBench':[('F-61','$\\mathrm{Acc}=\\frac1N\\sum\\mathbb{1}$','主指标'),('F-45','$\\Delta=\\mathrm{Acc}(c_2)-\\mathrm{Acc}(c_1)$','增益的定义')],
'03 FLARE':[('F-53','$p\\propto\\exp(\\cos(f(x),\\mathbf{w}_c)/T)$','提示决定分类器'),('F-63','$I^\\star=\\arg\\max$ 验证集表现','用验证集选提示')],
'04 Cross-Modal Flows':[('F-47','$\\dot{\\mathbf{z}}=v_\\theta(\\mathbf{z},t)$','视觉→语义的连续搬运'),('F-48','$\\mathbf{z}_t=(1-t)\\mathbf{z}_0+t\\mathbf{z}_1$','流匹配回归目标'),('F-47','$\\mathbf{z}_{t+\\Delta t}=\\mathbf{z}_t+\\Delta t\\,v$','欧拉法推理')],
'05 MPA':[('F-25','$\\mathbf{p}_c=\\frac{1}{K\'}\\sum E_T(d_c^k)$','语义原型'),('F-25','$\\mathbf{p}^*=\\alpha\\mathbf{p}+(1-\\alpha)\\mathbf{v}$','语义与视觉融合'),('F-23','$\\mathbf{v}_c=\\frac{1}{KV}\\sum\\sum f(A_j(x_i))$','多视图均值'),('F-37','$\\mathbf{p}_{\\text{unc}}\\sim\\mathcal{N}(\\mu,\\sigma^2 I)$','不确定类吸收器')],
'06 VISION':[('F-09','$p=\\mathrm{softmax}(\\mathbf{W}\\mathbf{h}_q)$','输出层'),('F-59','$\\mathbf{h}_q^{local}=\\mathrm{AGG}(\\mathcal{N}(q))$','双上下文聚合')],
'07 IMPRESS':[('F-04','$d_{\\mathbb{H}}=\\mathrm{arcosh}(1+2\\frac{\\Vert x-y\\Vert^2}{(1-\\Vert x\\Vert^2)(1-\\Vert y\\Vert^2)})$','双曲距离'),('F-49','$\\mathbf{z}_t=\\sqrt{\\bar\\alpha_t}\\mathbf{z}_0+\\sqrt{1-\\bar\\alpha_t}\\epsilon$','扩散加噪'),('F-50','$\\Vert\\epsilon-\\epsilon_\\theta(\\mathbf{z}_t,t)\\Vert^2$','去噪损失')],
'08 Neural Force Field':[('F-47','$\\frac{d\\mathbf{s}}{dt}=\\mathbf{f}_\\theta(\\mathbf{s},t)$','神经常微分方程'),('F-47','$\\mathbf{s}(T)=\\mathbf{s}(0)+\\int_0^T\\mathbf{f}\\,dt$','积分求解'),('F-47','$\\mathbf{f}=\\mathbf{g}+\\sum\\mathbf{f}_{\\text{rep}}$','物理分解→少样本可学')],
'09 NeuFS':[('F-02','$\\mathrm{Sim}=\\sum_l\\cos(a^{(l)},a^{(l)})$','神经元级相似度'),('F-63','$\\text{nov}(x)=1-\\max\\mathrm{Sim}$','新颖度（选样本）')],
'10 ACSESS':[('F-21','$s(\\mathcal{D})=\\sum_m w_m s_m(\\mathcal{D})$','多打分器加权组合'),('F-21','$\\max_{\\mathbf{w}}\\mathbb{E}[\\mathcal{U}(\\sum w_m s_m)]$','学组合权重')],
'11 Compositional CFSL':[('F-14','$\\mathcal{L}_{\\text{cls}}=-\\sum\\log p$','第一阶段分类'),('F-20','$\\Vert\\mathbf{U}^\\top\\mathbf{U}-\\mathbf{I}\\Vert_F^2$','槽位正交约束'),('F-19','InfoNCE','第二阶段对比')],
'12 Hebbian Memory Routing':[('F-60','$\\mathbf{M}_{t+1}=\\mathbf{M}_t+\\eta\\mathbf{x}\\mathbf{y}^\\top$','外积写入记忆'),('F-60','$\\mathbf{M}\\mathbf{q}=\\sum_s\\eta_s\\mathbf{x}_s(\\mathbf{y}_s^\\top\\mathbf{q})$','内容寻址读出')],
'13 IPEC':[('F-23','$\\mathbf{p}_c^{(0)}=\\frac1{|\\mathcal{S}_c|}\\sum f_\\phi(x_i)$','初始原型（只用支持集）'),('F-24','$\\mathbf{p}^{(t+1)}=\\frac{|\\mathcal{S}|\\mathbf{p}^{(0)}+\\lambda\\sum w\\mathbf{z}}{|\\mathcal{S}|+\\lambda\\sum w}$','用查询样本迭代修正原型'),('F-24','$\\Vert\\mathbf{p}^{(t+1)}-\\mathbf{p}^{(t)}\\Vert\\propto\\frac{1}{|\\mathcal{S}|+\\lambda|\\mathcal{M}|}$','收敛速度从哪来')],
'14 SWIFT':[('F-10','$p=\\frac{\\exp(z/T)}{\\sum\\exp(z/T)}$','温度锐化'),('F-63','$\\max_c p>\\tau$','伪标签筛选'),('F-21','$\\mathcal{L}_{\\text{sup}}+\\lambda\\mathcal{L}_{\\text{unsup}}$','半监督总目标')],
'15 Pain Assessment':[('F-31','$\\theta_s=\\theta_0+\\Delta_s$','任务内适应'),('F-61','$\\mathrm{Acc}=\\frac{TP+TN}{N}$','评价')],
'16 Federated Seizure':[('F-23','$\\theta_{\\text{global}}=\\sum\\frac{n_k}{n}\\theta_k$','联邦加权平均'),('F-61','$\\mathrm{BA}=\\frac12(\\frac{TP}{TP+FN}+\\frac{TN}{TN+FP})$','不平衡下的指标')],
'17 SetFit Bug Report':[('F-19','$\\mathcal{L}=-\\log\\frac{e^{s_p/\\tau}}{\\sum e^{s/\\tau}}$','对比学习目标'),('F-11','$\\hat p=\\sigma(\\mathbf{w}^\\top\\mathbf{h}+b)$','极简线性头'),('F-62','$\\mathrm{AUC}=\\mathbb{P}(s_+>s_-)$','排序质量')],
'18 SAMPLE-SELECT':[('F-63','$s(\\mathbf{z})=g_\\psi(\\mathbf{z})$','学一个"值不值得标"的打分器'),('F-63','$\\frac{\\partial\\mathcal{L}}{\\partial\\mathbf{s}}\\approx\\frac{\\partial\\mathcal{L}}{\\partial\\mathbf{z}\'}\\odot\\mathbf{z}$','直通估计器')],
'19 PointRFT':[('F-22','$\\nabla J=\\mathbb{E}[R\\nabla\\log\\pi]$','策略梯度'),('F-15','$R_{\\text{div}}\\propto-\\sum p\\log p$','多样性奖励'),('F-16','$\\beta D_{\\mathrm{KL}}(\\pi\\Vert\\pi_{\\text{ref}})$','别跑太远')],
'20 Skeleton GenAug':[('F-51','$\\min_G\\max_D\\mathbb{E}\\log D+\\mathbb{E}\\log(1-D(G))$','条件 GAN'),('F-21','$\\mathcal{L}_G=\\mathbb{E}\\log D+\\lambda\\mathcal{L}_{\\text{phys}}$','物理一致性约束')],
'21 MobileVISTA':[('F-52','$R(\\tilde o)=\\mathbb{E}_{\\delta\\sim p(\\delta)}[\\ell]$','扰动增广 = 分布鲁棒'),('F-52','$\\min_\\pi\\sup_P\\mathbb{E}_P[\\ell]$','最坏情况优化')],
'22 Accident Anticipation':[('F-60','$\\mathbf{h}^{(l+1)}=\\sigma(\\sum\\alpha\\mathbf{W}\\mathbf{h})$','图注意力聚合'),('F-11','$\\hat y_t=\\sigma(\\mathbf{w}^\\top\\mathbf{h})$','逐帧概率'),('F-21','$\\mathcal{L}_{\\text{stat}}=\\Vert\\mathbb{E}\\phi(\\hat v)-\\mathbb{E}\\phi(v)\\Vert^2$','生成路径的统计对齐')],
'23 Less is More':[('F-16','$\\min\\mathbb{E}[\\ell]\\ \\text{s.t.}\\ I(X;E(X))\\le R$','约束形式（信息瓶颈）'),('F-16','$\\min\\mathbb{E}[\\ell]+\\beta I(X;E(X))$','拉格朗日形式'),('F-20','$\\beta$ 项 = 正则','约束转惩罚')],
'24 ICL as Bayesian':[('F-44','$\\mathcal{R}_{\\text{ICL}}=\\mathcal{R}_{\\text{Bayes}}+\\mathrm{PostVar}$','把 ICL 精确分解'),('F-39','$p(y|x,\\mathcal{D})=\\int p(y|x,\\mathbf{w})p(\\mathbf{w}|\\mathcal{D})d\\mathbf{w}$','贝叶斯预测')],
'25 Meta-Sel':[('F-63','$s_\\phi(d)=g_\\phi(\\phi_1,\\phi_2)$','学习型选择打分'),('F-02','$\\phi_1=\\cos(\\mathrm{tfidf}(d),\\mathrm{tfidf}(q))$','文本相似度特征')],
'26 FairTPT':[('F-15','$\\mathcal{H}(Y|\\hat Y)$ 与 $\\mathcal{H}(A|\\hat Y)$','准 + 公平两个熵'),('F-15','$\\mathcal{L}=\\mathcal{H}(Y|\\hat Y)-\\lambda\\mathcal{H}(A|\\hat Y)$','最大化属性熵 = 去偏')],
'27 Clean-Label Backdoor':[('F-52','$\\mathbf{z}\'=\\mathbf{z}+\\delta$','潜空间扰动'),('F-65','$\\mathrm{ASR}(\\rho)\\approx1-e^{-c\\rho}$','投毒比例→成功率')],
'003 基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型':[('F-15','$P=\\sum_l\\frac{e^{w_l}}{\\sum e^{w_{l\'}}}P_l$','按熵加权的特征金字塔'),('F-11','$\\mathbf{s}=\\sigma(\\mathrm{FC}(\\cdot))$','动态特征优化')],
'004 大模型参数高效微调方法综述技术趋势与挑战':[('F-56','$\\Delta\\Theta=\\Phi\\Psi,\\ \\Phi\\in\\mathbb{R}^{d\\times r}$','低秩增量（LoRA）'),('F-56','$\\Vert\\Delta\\Theta-\\Delta\\Theta_r\\Vert_F\\le\\sqrt{\\sum_{i>r}\\sigma_i^2}$','低秩近似的误差上界')],
'005 Matching Networks for One Shot Learning':[('F-59','$a(x,x_i)=\\mathrm{softmax}(c(f(x),g(x_i)))$','注意力核'),('F-05','$\\hat y=\\sum a(x,x_i)y_i$','加权投票预测'),('F-14','$\\mathcal{L}=-\\mathbb{E}_{\\mathcal{T}}\\sum\\log\\hat y_{y_q}$','episode 上的 CE')],
'012 （中译）Prompt_Generate_Then_Cache_Cascade_o':[('F-25','$\\mathbf{p}_c^{\\text{text}}=\\frac1M\\sum E_T(t_c)$','语义原型'),('F-57','$z=z_0+\\alpha z_{\\text{cache}}$','缓存融合')],
'017 人脸识别中的特征提取与度量学习算法研究':[('F-02','$\\hat{\\mathbf{z}}=\\mathbf{z}/\\Vert\\mathbf{z}\\Vert$','先归一化再算距离'),('F-17','$[\\Vert z_a-z_p\\Vert^2-\\Vert z_a-z_n\\Vert^2+m]_+$','三元组损失'),('F-02','$s_c=\\cos\\theta_c$','ArcFace 的角度间隔')],
'023 基于元学习的小样本漏洞检测模型':[('F-31','$\\theta\'=\\theta-\\alpha\\nabla_\\theta\\mathcal{L}_{\\mathcal{T}}$','内层适应'),('F-32','$\\theta\\leftarrow\\theta-\\beta\\nabla\\sum\\mathcal{L}_{\\mathcal{T}}$','外层元更新'),('F-14','$\\mathcal{L}_{\\mathcal{T}}=-\\frac1{|Q|}\\sum y\\log\\hat y$','任务损失')],
'024 基于图的元学习的小样本虚假评论检测算法':[('F-60','$\\mathbf{h}_v^{(l+1)}=\\sigma(\\sum_r\\sum_u\\alpha\\mathbf{W}_r\\mathbf{h}_u)$','多关系聚合'),('F-31','$\\theta_r\'=\\theta-\\alpha\\nabla\\mathcal{L}_{\\text{sup}}(r)$','按关系类型适应'),('F-01','$s(v)=\\min_c d(\\mathbf{h}_v,\\mathbf{p}_c)$','异常敏感度')],
'027 基于小样本数据增强的科技文档不平衡分类研究':[('F-46','$\\mathcal{L}=\\sum_c n_c\\cdot(-\\overline{\\log p_c})$','不平衡的根源'),('F-52','$\\mathrm{Var}(\\frac{e_1+e_2}{2})=\\frac14(\\sigma_1^2+\\sigma_2^2+2\\rho\\sigma_1\\sigma_2)$','增强为何降方差'),('F-35','$\\hat p_c(x)=\\frac1{n_c}\\sum K(x-x_i)$','少数类分布估计')],
'028 基于度量元学习的小样本绝缘子缺陷图像分类':[('F-29','$\\mathcal{T}=(\\mathcal{S},\\mathcal{Q})$','episode 采样'),('F-23','$\\mathbf{p}_c=\\frac1K\\sum\\mathbf{z}_i$','原型'),('F-03','$d_{\\mathbf{M}}^2=\\delta^\\top\\mathbf{M}\\delta$','马氏距离'),('F-05','$\\mathbf{z}=\\sum\\alpha_u\\mathbf{z}_u$','注意力加权')],
'029 基于度量学习的小样本零器件表面缺陷检测':[('F-11','$s_k=\\sigma(\\mathbf{w}_{\\text{obj}}^\\top\\mathbf{z})$','RPN 目标性打分'),('F-13','$p(y=c|\\mathbf{z}_k)=\\frac{\\exp(-\\Vert\\mathbf{z}-\\mathbf{p}_c\\Vert)}{\\sum}$','检测头变比距离')],
'030 基于度量的小样本分类方法研究综述':[('F-13','$p(y=c|x)=\\frac{\\exp(-d_\\theta)}{\\sum\\exp(-d_\\theta)}$','统一框架（全综述就这一个式子）'),('F-37','$\\mathbf{z}|y=c\\sim\\mathcal{N}(\\mu_c,\\cdot)$','类表示的四种形态'),('F-07','$d_\\theta=\\mathrm{MLP}$','度量的三个层次')],
'031 基于深度元学习的小样本图像分类研究综述':[('F-30','$\\min_\\omega\\mathbb{E}_{\\mathcal{T}}\\mathbb{E}_{\\mathcal{Q}}\\ell$','元目标'),('F-34','三条线各自的 $f_\\omega(\\cdot;\\mathcal{S})$','优化式/度量式/模型式'),('F-42','$\\mathcal{R}\\le\\mathcal{R}_{\\text{tr}}+O(\\sqrt{C/n})$','泛化界')],
'032 基于距离度量学习的SAR图像识别方法':[('F-03','$d_{\\mathbf{M}}^2=(z-r)^\\top\\mathbf{M}(z-r)$','马氏距离'),('F-36','$\\mathbf{M}=\\hat\\Sigma^{-1}$，$\\mathbf{M}=\\mathbf{L}\\mathbf{L}^\\top$','协方差逆 + 分解'),('F-17','$\\mathcal{L}=\\sum[\\Vert\\mathbf{L}^\\top(z_a-z_p)\\Vert^2-\\cdots+m]_+$','三元组 + 马氏')],
'049 （中译）译文_Dual Adaptive Representation Alig':[('F-26','$\\mathbf{A}^\\star=\\mathbf{Z}_q\\mathbf{Z}_s^\\top(\\mathbf{Z}_s\\mathbf{Z}_s^\\top)^{-1}$','原型重投影'),('F-36','$\\mathbf{z}\'=\\frac{\\mathbf{z}-\\mu_s}{\\sigma_s}\\sigma_q+\\mu_q$','一阶+二阶矩对齐')],
'052 基于匹配网络模型的小样本机器学习方法研究':[('F-59','$f(x,\\mathcal{S})=g(x,\\mathcal{S})$','全上下文嵌入'),('F-59','$a(x,x_i)=\\mathrm{softmax}(c(f,g))$','注意力核'),('F-05','$\\hat y=\\sum a\\,y_i$','加权预测')],
'053 基于度量学习的小样本学习研究':[('F-34','$f_\\phi://mathcal{X}//to//mathbb{R}^d$ 三段拆解','映射-损失-泛化'),('F-18','$\\mathcal{L}=\\sum[y(m-d)_+^2+(1-y)d_+^2]$','配对损失'),('F-42','$\\text{测试}\\le\\text{训练}+O(\\sqrt{\\text{复杂度}/n})$','泛化界')],
'054 基于深度网络的快速少样本学习算法':[('F-35','$\\hat p(x)=\\frac1{nh}\\sum K(\\frac{x-x_i}{h})$','核密度估计'),('F-35','$h^\\star=0.9\\min(\\hat\\sigma,\\mathrm{IQR}/1.34)n^{-1/5}$','带宽选择'),('F-35','$x^\\star=x_i+h\\epsilon$','从 $\\hat p$ 采样造样本')],
'055 基于贝叶斯脉冲神经网络的小样本图像分类算法研究':[('F-39','$p(y|x,\\mathcal{D})=\\int p(y|x,\\mathbf{w})p(\\mathbf{w}|\\mathcal{D})d\\mathbf{w}$','贝叶斯预测'),('F-16','$D_{\\mathrm{KL}}(q_\\phi(\\mathbf{w})\\Vert p(\\mathbf{w}|\\mathcal{D}))$','变分后验'),('F-39','$\\max_c p<\\tau\\Rightarrow$ 拒识','不确定就转人工')],
'056 基于马氏距离的度量学习算法研究及应用':[('F-03','$d_{\\mathbf{M}}^2=\\delta^\\top\\mathbf{M}\\delta,\\ \\mathbf{M}\\succeq0$','马氏距离 + 半正定'),('F-03','$\\mathbf{M}=\\mathbf{u}\\mathbf{u}^\\top+0.1\\mathbf{I}$','秩 1 + 阻尼'),('F-03','$\\min\\mathrm{tr}(\\mathbf{M}\\mathbf{M}_0^{-1})-\\log\\det\\mathbf{M}$','log-det 正则')],
'057 基于高斯混合模型的变分自动编码器':[('F-38','$p(\\mathbf{z})=\\sum\\pi_k\\mathcal{N}(\\mu_k,\\Sigma_k)$','高斯混合先验'),('F-40','ELBO $=\\mathbb{E}_q\\log p- D_{\\mathrm{KL}}(q\\Vert p)$','变分下界'),('F-16','$D_{\\mathrm{KL}}(q\\Vert p_{\\text{GMM}})\\ll D_{\\mathrm{KL}}(q\\Vert\\mathcal{N}(0,I))$','混合先验为何更好')],
'058 有监督的距离度量学习算法研究进展':[('F-17','$\\mathcal{L}_{\\text{tri}}=\\sum[d_{ap}^2-d_{an}^2+m]_+$','三元组'),('F-18','$\\mathcal{L}_{\\text{pair}}=\\sum[d_{ij}^2-\\cdots]$','配对'),('F-16','$\\mathrm{tr}(\\mathbf{M}\\mathbf{M}_0^{-1})-\\log\\det\\mathbf{M}$','矩阵版 KL'),('F-41','$\\mathcal{R}_{\\text{te}}$ 与训练分布不同','度量会过时')],
'059 采用概率密度比值估计的距离度量学习':[('F-41','$w(x)=p_{\\text{te}}/p_{\\text{tr}}$','重要性权重'),('F-41','$w(x)=\\frac{D(x)}{1-D(x)}$','用分类器估权重'),('F-41','$\\mathcal{L}=\\sum w_iw_j\\ell(d_{\\mathbf{M}})$','加权度量学习')],
'060 面向多类别分类问题的子抽样主动学习方法':[('F-15','$H(x)=-\\sum p\\log p$','选最不确定的样本'),('F-64','$\\binom{|\\mathcal{U}|}{m}\\approx\\frac{|\\mathcal{U}|^m}{m!}$','组合爆炸'),('F-64','$\\min\\sum_j\\sum_{x\\in\\mathcal{G}_j}\\Vert x-\\mu_j\\Vert^2$','k-means 分块降复杂度')],
'061 面向异构人脸识别的跨模态度量学习研究':[('F-03','$d^2=\\Vert\\mathbf{W}_v^\\top x^v-\\mathbf{W}_n^\\top x^n\\Vert^2$','两个投影 = 分块马氏'),('F-17','$m_{ij}=m_0+\\alpha(1-\\cos\\theta_{ij})$','自适应 margin')],
'062 Dual Adaptive Representation Alignment f':[('F-23','$\\mathbf{p}_c=\\frac1K\\sum f_\\phi(x_i)$','原型'),('F-26','$\\tilde{\\mathbf{p}}_c=\\mathbf{p}_c+\\Delta\\mathbf{p}_c$','原型重投影'),('F-36','$\\tilde{\\mathbf{z}}=\\frac{\\mathbf{z}-\\mu_{\\mathcal{S}}}{\\sigma_{\\mathcal{S}}}$','分布对齐'),('F-08','$p\\propto\\exp(-d)$','距离转概率')],
'063 Prompt, Generate, Then Cache Cascade of':[('F-25','$\\mathbf{p}_c^{\\text{text}}=\\frac1M\\sum E_T(t_c)$','语义原型'),('F-49','$\\mathbf{z}_t=\\sqrt{\\bar\\alpha_t}\\mathbf{z}_0+\\sqrt{1-\\bar\\alpha_t}\\epsilon$','扩散生成图像'),('F-57','$z=z_0+\\alpha z_{\\text{cache}}$','缓存融合'),('F-52','$\\mathrm{Var}(\\frac{e_1+e_2}{2})=\\frac{\\sigma^2(1+\\rho)}{2}$','多样性为何有用')],
'064 Revisiting Logistic-softmax Likelihood i':[('F-09','$p_c=e^{f_c}/\\sum e^{f_k}$','softmax'),('F-12','$p(y=c)=\\sigma(f_c)\\prod_{k<c}(1-\\sigma(f_k))$','logistic-softmax'),('F-10','$\\sigma_T(u)=\\sigma(u/T)$','温度旋钮')],
'065 （中译）2310.10379v2的全文翻译':[('F-12','logistic-softmax 似然','中译术语对应'),('F-10','温度 $T$ 控制先验置信','易误读：这里"先验"是分类先验'),('F-09','softmax 族','$T\\to0$ 的极限')],
'066 Understanding Cross-Domain Few-Shot Lear':[('F-19','$\\mathcal{L}_{\\text{pre}}=\\mathcal{L}_{\\text{sup}}(\\mathcal{D}_{\\text{te}})+\\mathcal{L}_{\\text{ssl}}$','目标域自监督预训练'),('F-45','$\\mathcal{R}_{\\text{tgt}}=\\mathcal{R}_{\\text{src}}+d_{\\mathcal{H}}+\\lambda^\\star$','跨域误差分解')],
'067 Angular Isotonic Loss Guided Multi-Layer':[('F-14','$\\mathcal{L}_{\\text{CE}}=-\\log\\frac{e^{s_y}}{\\sum e^{s_c}}$','回归'),('F-02','$s_c=\\cos\\theta_c,\\ \\theta_c\\in[0,\\pi]$','换到角度空间'),('F-17','$\\mathcal{L}_{\\text{ang}}=\\sum\\max(0,\\theta_y-\\theta_c+m)$','等向约束 = 角度版三元组')],
'068 Few-Shot Object Detection via Knowledge':[('F-28','$\\mathbf{w}_c=\\sum\\alpha_{c,c\'}\\mathbf{w}_{c\'}$','语义合成新类权重'),('F-28','$\\mathcal{L}_{\\text{align}}=\\Vert\\mu_{\\text{novel}}-\\mu_{\\text{base}}\\Vert^2$','特征均值对齐'),('F-02','$\\hat{\\mathbf{z}}=\\mathbf{z}/\\Vert\\mathbf{z}\\Vert$','余弦 + 归一化')],
'070 Meta R-CNN Towards General Solver for In':[('F-23','$\\mathbf{v}_c=\\frac1K\\sum\\mathbf{z}_i^c$','类注意向量'),('F-05','$\\mathbf{z}_q^c=\\mathbf{z}_q\\odot\\sigma(\\mathbf{W}[\\mathbf{z}_c;\\mathbf{z}_q])$','通道级重加权'),('F-13','$p(y=c|\\mathbf{z}_q)=\\mathrm{softmax}(\\mathbf{w}_c^\\top\\mathbf{z}_q^c)$','分类输出')],
'071 Task-Adaptive Prompted Transformer for C':[('F-54','$\\mathbf{P}=G_\\psi(\\mathrm{Agg}(\\{f(x_i)\\}))$','由任务生成提示'),('F-59','$[\\mathbf{z}_l\']=[\\mathbf{P}_l;\\mathbf{z}_l]$','提示注入 ViT'),('F-30','$\\min_{\\psi,\\phi}\\mathbb{E}_{\\mathcal{T}}[-\\sum\\log p]$','元学习目标')],
'072 Model-Agnostic Meta-Learning for Fast Ad':[('F-31','$\\theta_i\'=\\theta-\\alpha\\nabla_\\theta\\mathcal{L}_{\\mathcal{T}_i}$','内层适应'),('F-32','$\\nabla_\\theta\\mathcal{L}=\\nabla_{\\theta\'}\\mathcal{L}(\\mathbf{I}-\\alpha\\nabla^2\\mathcal{L})$','外层元梯度（含 Hessian）'),('F-33','$\\nabla_\\theta\\approx\\nabla_{\\theta\'}$','一阶近似 FOMAML')],
'073 Prototypical Networks for Few-shot Learn':[('F-23','$\\mathbf{p}_c=\\frac1K\\sum\\mathbf{z}_i$','原型（均值降噪）'),('F-01','$d_c=\\Vert\\mathbf{z}-\\mathbf{p}_c\\Vert^2$','距离'),('F-13','$p\\propto\\exp(-d_c)$','距离转概率'),('F-14','$\\frac{\\partial\\mathcal{L}}{\\partial d_c}=p_c-\\mathbb{1}[c=y]$','梯度在拉谁推谁'),('F-29','$\\mathcal{T}=(\\mathcal{S},\\mathcal{Q})$','episode 设定')],
'074 A CLOSER LOOK AT FEW-SHOT CLASSIFICATION':[('F-26','$\\mathbf{W}=(\\mathbf{Y}^\\top\\mathbf{Y}+\\lambda I)^{-1}\\mathbf{Y}^\\top\\mathbf{X}$','岭回归闭式解分类器'),('F-02','$\\hat y=\\arg\\max\\cos(f(x),\\mathbf{p}_c)$','余弦最近类均值'),('F-42','$\\mathcal{R}\\le\\mathcal{R}_{\\text{approx}}+O(\\sqrt{\\cdot})$','泛化界'),('F-45','$\\Delta_{\\text{total}}=\\Delta_{\\text{method}}+\\Delta_{\\text{backbone}}+\\Delta_{\\text{trick}}$','提升来源的分解')],
'075 Task-Adaptive Prompted Transformer for C':[('F-54','$\\mathbf{P}=G_\\psi(\\mathrm{Agg}(\\{f(x_i)\\}))$','任务条件提示'),('F-30','元学习目标','内外层联合优化')],
'076 Conditional Prompt Learning':[('F-54','$\\mathbf{P}(x)=\\pi_\\theta(f(x))=\\mathbf{P}_0+\\Delta\\mathbf{P}$','实例条件提示'),('F-02','$p\\propto\\exp(\\cos(\\mathbf{v}(x),\\mathbf{w}_c(x))/T)$','余弦 + 温度')],
'077 Tip-Adapter Training-free Adaption of CLIP':[('F-57','$z_{\\text{cache}}=\\exp(-\\beta(1-xS^\\top))L$','缓存预测（零训练）'),('F-02','$1-\\cos$ 当距离','RBF 核的来源')],
'078 MaPLe Multi-modal Prompt Learning':[('F-55','$\\mathbf{P}^V_i=\\mathbf{W}_i\\mathbf{P}^T_i+\\mathbf{b}_i$','跨模态提示耦合'),('F-53','$\\mathbf{P}^T$ 可学上下文','文本端提示'),('F-21','$\\min\\mathcal{L}_{\\text{stage1}}$ 再 $\\min\\mathcal{L}_{\\text{stage2}}$','分阶段训练')],
'079 Learning to Prompt for Vision-Language':[('F-53','$\\mathbf{t}_c=[\\mathbf{v}_1,\\dots,\\mathbf{v}_M,\\mathrm{cls}_c]$','可学上下文'),('F-53','$\\mathbf{w}_c=E_T(\\mathbf{t}_c)$','文本分类器')],
'080 ProKeR A Kernel Perspective on Few-Shot':[('F-58','$\\phi(x)=f(x)+\\varphi(x)^\\top(\\mathbf{I}+\\frac1\\lambda K)^{-1}(L-f)$','核岭回归（贝叶斯解释）'),('F-57','$z_{\\text{cache}}=\\frac{\\sum k(x,S_i)L_i}{\\sum k(x,S_i)}$','归一化缓存')],
}

def build(card,items):
    rows=["> | # | 公式 | 在这篇里干什么 | 详解 |","> | :-- | :-- | :-- | :-- |"]
    miss=[]
    for i,(fid,formula,role) in enumerate(items,1):
        if fid not in anchors: miss.append(fid); continue
        fn,hd=anchors[fid]
        rows.append(f"> | {i} | {formula} | {role} | [[{fn}#{hd}\\|{fid}]] |")
    head=("> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改\n"
          "> 本篇共 %d 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。\n>\n"%len(items))
    block=head+"\n".join(rows)+"\n"
    return block,miss

cards=sorted(glob.glob('10 Papers/*.md'))+sorted(glob.glob('11 Imported Papers/*.md'))
done=0;problems=[]
for p in cards:
    name=os.path.basename(p)[:-3]
    if name not in D: problems.append(('NO-MAP',name)); continue
    s=open(p,encoding='utf-8').read()
    # 删除旧块（逐行，遇另一 callout 即停）
    lines=s.split('\n'); out=[]; skip=False
    for l in lines:
        if l.startswith('> [!tip]- 📇 公式索引'):
            skip=True; continue
        if skip:
            if l.startswith('> [!') and '📇' not in l:
                skip=False
            elif l.startswith('>') or l.strip()=='':
                continue
            else:
                skip=False
        out.append(l)
    s='\n'.join(out)
    block,miss=build(name,D[name])
    for m in miss: problems.append(('MISS-F',name,m))
    marker='\n## 数学推导\n'
    if marker not in s:
        problems.append(('NO-SEC',name)); continue
    idx=s.index(marker)+len(marker)
    s=s[:idx]+'\n'+block+s[idx:]
    open(p,'w',encoding='utf-8').write(s)
    done+=1
print('已处理',done,'篇')
for x in problems: print(x)
