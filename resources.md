# 学习资源汇总

## 在线课程

### 基础课程
- **Stanford CS224N**: Natural Language Processing with Deep Learning
  - 链接：http://web.stanford.edu/class/cs224n/
  - 难度：中级
  - 说明：斯坦福大学NLP课程，系统讲解NLP和深度学习

- **Coursera - Deep Learning Specialization**
  - 讲师：Andrew Ng
  - 难度：入门
  - 说明：深度学习入门必修课程

- **动手学深度学习**
  - 链接：https://zh.d2l.ai/
  - 难度：入门到中级
  - 说明：中文教材，理论与代码结合，PyTorch/TensorFlow实现

### 进阶课程
- **CS324 - Large Language Models**
  - 链接：https://stanford-cs324.github.io/winter2022/
  - 难度：高级
  - 说明：斯坦福大学大语言模型专题课程

- **Hugging Face Course**
  - 链接：https://huggingface.co/course
  - 难度：中级
  - 说明：Transformers库官方教程

---

## 经典论文

### 必读论文

#### Transformer及注意力机制
- **Attention Is All You Need** (2017)
  - 作者：Vaswani et al.
  - 说明：Transformer架构开山之作

#### 预训练模型
- **BERT: Pre-training of Deep Bidirectional Transformers** (2018)
  - 说明：双向预训练语言模型

- **GPT-3: Language Models are Few-Shot Learners** (2020)
  - 说明：大规模语言模型和少样本学习

- **GPT-4 Technical Report** (2023)
  - 说明：多模态大模型

#### 训练技术
- **LoRA: Low-Rank Adaptation of Large Language Models** (2021)
  - 说明：参数高效微调方法

- **Training language models to follow instructions with human feedback** (2022)
  - 说明：InstructGPT，RLHF方法

#### 高效推理
- **FlashAttention: Fast and Memory-Efficient Exact Attention** (2022)
  - 说明：高效注意力机制实现

---

## 书籍推荐

### 入门书籍
- 《深度学习》（Deep Learning）- Goodfellow, Bengio, Courville
- 《动手学深度学习》- 李沐等
- 《Python深度学习》- Francois Chollet

### 进阶书籍
- 《自然语言处理综论》（Speech and Language Processing）- Jurafsky & Martin
- 《神经网络与深度学习》- 邱锡鹏

---

## 技术博客

### 个人博客
- **Jay Alammar's Blog**
  - 链接：https://jalammar.github.io/
  - 说明：可视化解释Transformer、BERT等模型

- **Lil'Log**
  - 链接：https://lilianweng.github.io/
  - 说明：深度学习和强化学习高质量文章

- **The Illustrated Transformer**
  - 说明：图文并茂讲解Transformer

### 公司技术博客
- **OpenAI Blog**: https://openai.com/blog
- **Google AI Blog**: https://ai.googleblog.com/
- **Meta AI Blog**: https://ai.facebook.com/blog
- **Anthropic Blog**: https://www.anthropic.com/news
- **Hugging Face Blog**: https://huggingface.co/blog

---

## 开源项目与工具

### 核心框架
- **PyTorch**: https://pytorch.org/
- **TensorFlow**: https://www.tensorflow.org/
- **Hugging Face Transformers**: https://github.com/huggingface/transformers
- **LangChain**: https://github.com/langchain-ai/langchain

### 模型训练
- **DeepSpeed**: https://github.com/microsoft/DeepSpeed
- **Megatron-LM**: https://github.com/NVIDIA/Megatron-LM
- **ColossalAI**: https://github.com/hpcaitech/ColossalAI

### 模型部署
- **vLLM**: https://github.com/vllm-project/vllm
- **Text Generation Inference**: https://github.com/huggingface/text-generation-inference
- **FastChat**: https://github.com/lm-sys/FastChat

### 评估工具
- **lm-evaluation-harness**: https://github.com/EleutherAI/lm-evaluation-harness

---

## 数据集

### 预训练数据集
- **The Pile**: 大规模多样化文本数据集
- **C4**: Common Crawl清洗后的数据集
- **Wikipedia**: 维基百科数据

### 指令微调数据集
- **Alpaca**: 斯坦福指令数据集
- **ShareGPT**: 真实对话数据
- **FLAN**: Google的指令微调数据集

### 评估基准
- **GLUE/SuperGLUE**: 语言理解基准
- **MMLU**: 多任务语言理解
- **HumanEval**: 代码生成评估

---

## 社区资源

### 论坛与社区
- **Hugging Face Forums**: https://discuss.huggingface.co/
- **Reddit r/MachineLearning**: https://www.reddit.com/r/MachineLearning/
- **Stack Overflow**: AI/ML相关问题

### 会议与期刊
- **NeurIPS**: 神经信息处理系统大会
- **ICML**: 国际机器学习大会
- **ACL**: 计算语言学协会年会
- **EMNLP**: 自然语言处理经验方法会议

### 论文预印本
- **arXiv**: https://arxiv.org/ (cs.CL, cs.LG分类)
- **Papers with Code**: https://paperswithcode.com/

---

## YouTube频道

- **3Blue1Brown**: 数学和深度学习可视化
- **Andrej Karpathy**: LLM从零实现教程
- **Two Minute Papers**: 最新AI研究速览
- **StatQuest**: 机器学习概念讲解

---

## 工具与平台

### 开发平台
- **Google Colab**: 免费GPU/TPU环境
- **Kaggle**: 数据集和竞赛平台
- **Paperspace Gradient**: GPU云服务

### API服务
- **OpenAI API**: GPT系列模型API
- **Anthropic Claude**: Claude模型API
- **Google PaLM API**: Google大模型API
- **Azure OpenAI**: 企业级OpenAI服务

### 模型托管
- **Hugging Face Hub**: 模型和数据集托管
- **ModelScope**: 阿里达摩院模型库

---

## 实用技巧

### 保持更新
- 订阅相关技术博客
- 关注顶会论文
- 加入学习社群
- 定期查看Hugging Face和GitHub趋势

### 学习建议
1. 理论与实践结合
2. 从复现经典论文开始
3. 参与开源项目
4. 记录学习笔记
5. 与他人交流讨论

---

## 自定义资源

在下方添加你发现的优质资源：

### 我的收藏
- 待添加...
