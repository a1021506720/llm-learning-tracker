# 大模型知识点清单

本清单涵盖从工程基础到前沿进展的完整知识体系。随着学习进展，逐步勾选已掌握的知识点。

**图例**：
- `[ ]` 未学习
- `[~]` 学习中
- `[x]` 已掌握

---

## 第一层：工程基础

### 1.1 Prompt Engineering

#### 基础技巧
- [ ] Few-shot Learning（少样本学习）
- [ ] Zero-shot Learning（零样本学习）
- [ ] Chain-of-Thought (CoT)（思维链）
- [ ] ReAct（推理+行动）
- [ ] Role Prompting（角色提示）

#### 进阶技巧
- [ ] Self-Consistency（自洽性）
- [ ] Tree of Thoughts (ToT)（思维树）
- [ ] Graph of Thoughts (GoT)（思维图）
- [ ] Prompt Chaining（提示链）
- [ ] Automatic Prompt Engineering

#### 工具链
- [ ] DSPy框架
- [ ] LangChain Prompt Templates
- [ ] Prompt优化工具

---

### 1.2 RAG架构

#### 基础组件
- [ ] Embedding模型（文本向量化）
- [ ] Vector Database（向量数据库）
  - [ ] Milvus
  - [ ] Weaviate
  - [ ] Chroma
  - [ ] FAISS
- [ ] Chunking策略（文档分块）
- [ ] 检索策略（相似度搜索）

#### 进阶技术
- [ ] Hybrid Search（混合检索：向量+关键词）
- [ ] Reranking（重排序）
- [ ] Query Rewriting（查询重写）
- [ ] Query Expansion（查询扩展）
- [ ] Hypothetical Document Embeddings (HyDE)
- [ ] Parent Document Retrieval

#### 系统优化
- [ ] 检索性能优化
- [ ] 向量索引策略
- [ ] 缓存机制设计

#### 工具链
- [ ] LangChain RAG模块
- [ ] LlamaIndex
- [ ] Haystack

---

### 1.3 Agent架构

#### 基础概念
- [ ] Agent定义与分类
- [ ] Tool Use（工具使用）
- [ ] ReAct框架
- [ ] Function Calling
- [ ] Multi-Agent系统

#### 进阶能力
- [ ] Planning（规划能力）
  - [ ] Task Decomposition
  - [ ] Plan-and-Execute
- [ ] Memory（记忆机制）
  - [ ] Short-term Memory
  - [ ] Long-term Memory
- [ ] Reflection（反思机制）
- [ ] Self-correction（自我纠正）

#### 工具链
- [ ] LangChain Agent
- [ ] AutoGPT
- [ ] MetaGPT
- [ ] AgentGPT

---

### 1.4 LLM API与部署

#### API调用
- [ ] OpenAI API（GPT系列）
- [ ] Anthropic API（Claude系列）
- [ ] 国产模型API
  - [ ] 智谱清言（GLM）
  - [ ] 百川智能
  - [ ] 通义千问
  - [ ] 文心一言

#### 模型部署
- [ ] vLLM（高性能推理引擎）
- [ ] Text Generation Inference (TGI)
- [ ] TensorRT-LLM
- [ ] FastChat
- [ ] Ollama（本地部署）

#### 推理优化
- [ ] 量化技术
  - [ ] INT8量化
  - [ ] INT4量化
  - [ ] GPTQ
  - [ ] AWQ
- [ ] KV Cache优化
- [ ] Continuous Batching
- [ ] PagedAttention
- [ ] Flash Attention

---

## 第二层：算法核心

### 2.1 Transformer基础

#### 核心组件
- [ ] Self-Attention机制
  - [ ] Q、K、V计算
  - [ ] Attention Score计算
  - [ ] Softmax归一化
  - [ ] 计算复杂度分析
- [ ] Multi-Head Attention（多头注意力）
  - [ ] 为什么需要多头
  - [ ] 并行计算机制
- [ ] Feed-Forward Network（前馈网络）
- [ ] Layer Normalization（层归一化）
- [ ] Residual Connection（残差连接）

#### 位置编码
- [ ] Absolute Position Encoding（绝对位置编码）
- [ ] Sinusoidal Position Encoding
- [ ] Learnable Position Encoding
- [ ] RoPE (Rotary Position Embedding)
- [ ] ALiBi (Attention with Linear Biases)

#### 架构演进
- [ ] Encoder-Decoder架构（原始Transformer）
- [ ] Encoder-only（BERT系列）
- [ ] Decoder-only（GPT系列）
- [ ] 三种架构的对比与适用场景

#### 关键论文
- [ ] Attention is All You Need（2017）
- [ ] BERT论文（2018）
- [ ] GPT系列论文

---

### 2.2 预训练（Pre-training）

#### 训练目标
- [ ] Causal Language Modeling (CLM)
- [ ] Masked Language Modeling (MLM)
- [ ] Prefix Language Modeling
- [ ] Span Corruption（T5的训练目标）
- [ ] Next Sentence Prediction (NSP)

#### 数据处理
- [ ] 数据收集与爬取
- [ ] 去重（Deduplication）
- [ ] 过滤（质量筛选）
- [ ] 去毒（Toxicity Filtering）
- [ ] 数据配比策略

#### 训练技巧
- [ ] 学习率调度（Warmup + Decay）
- [ ] 梯度裁剪（Gradient Clipping）
- [ ] 混合精度训练（Mixed Precision）
- [ ] 梯度累积（Gradient Accumulation）
- [ ] 梯度检查点（Gradient Checkpointing）

#### 分布式训练
- [ ] 数据并行（Data Parallelism）
- [ ] 模型并行（Model Parallelism）
  - [ ] 张量并行（Tensor Parallelism）
  - [ ] 流水线并行（Pipeline Parallelism）
- [ ] ZeRO优化器（Zero Redundancy Optimizer）
  - [ ] ZeRO-1/2/3的区别
- [ ] DeepSpeed框架
- [ ] Megatron-LM

#### 扩展定律
- [ ] Scaling Laws（Kaplan et al., 2020）
- [ ] Chinchilla定律（训练数据量的重要性）
- [ ] Emergent Abilities（涌现能力）

---

### 2.3 中期训练（Mid-training）

- [ ] 概念：Domain Adaptation
- [ ] Continual Pre-training
- [ ] 为什么需要Mid-training
  - [ ] 数据分布对齐
  - [ ] 弥合Pre-training和RL的gap
- [ ] OpenAI的Instruction Pre-training
- [ ] 论文：《On the Interplay of Pre-Training, Mid-training, and RL》

---

### 2.4 指令微调（Instruction Tuning）

#### 数据构造
- [ ] Self-Instruct（自指令生成）
- [ ] Evol-Instruct（进化式指令）
- [ ] Alpaca数据集
- [ ] ShareGPT数据
- [ ] FLAN数据集

#### 训练方法
- [ ] Full Fine-tuning（全参数微调）
- [ ] Parameter-Efficient Fine-Tuning (PEFT)
  - [ ] LoRA (Low-Rank Adaptation)
    - [ ] 原理：低秩矩阵分解
    - [ ] 实现细节
    - [ ] 超参数选择
  - [ ] QLoRA（量化+LoRA）
  - [ ] Prefix Tuning
  - [ ] P-tuning / P-tuning v2
  - [ ] Adapter
  - [ ] (IA)³

#### 多任务学习
- [ ] FLAN (Fine-tuned LAnguage Net)
- [ ] T0系列
- [ ] 多任务学习的优势

#### 实践技巧
- [ ] 学习率设置
- [ ] 训练轮数选择
- [ ] 过拟合防范
- [ ] 数据质量的重要性

---

### 2.5 强化学习后训练（RLHF/RLAIF）

#### 奖励建模
- [ ] Reward Model训练
  - [ ] 偏好数据收集
  - [ ] Bradley-Terry模型
  - [ ] 奖励模型架构
- [ ] 奖励信号设计
- [ ] 奖励黑客（Reward Hacking）识别与防范

#### RL算法
- [ ] PPO (Proximal Policy Optimization)
  - [ ] PPO算法原理
  - [ ] KL散度约束
  - [ ] Clipping机制
- [ ] DPO (Direct Preference Optimization)
  - [ ] 无需Reward Model
  - [ ] 直接优化偏好
- [ ] GRPO (Group Relative Policy Optimization)
- [ ] IPO / KTO等变体
- [ ] RLAIF (RL from AI Feedback)

#### 过程级奖励
- [ ] Outcome Reward vs Process Reward
- [ ] Process Reward Models (PRM)
- [ ] 数学推理中的应用

#### 实践挑战
- [ ] 训练不稳定性
- [ ] 模式崩溃（Mode Collapse）
- [ ] 超参数敏感性

---

### 2.6 对齐技术（Alignment）

#### RLHF流程
- [ ] Stage 1: Supervised Fine-Tuning (SFT)
- [ ] Stage 2: Reward Model Training
- [ ] Stage 3: PPO强化学习
- [ ] 三阶段的协同作用

#### DPO及变体
- [ ] DPO原理与优势
- [ ] IPO (Identity Preference Optimization)
- [ ] SimPO等简化方法

#### Constitutional AI
- [ ] 基于规则的对齐
- [ ] Self-critique机制
- [ ] Anthropic的方法论

#### 安全性
- [ ] Red Teaming（对抗测试）
- [ ] Jailbreak攻击与防御
- [ ] Bias检测与缓解
- [ ] Toxicity过滤

---

### 2.7 推理与泛化

#### 推理能力
- [ ] Chain-of-Thought (CoT)
- [ ] Self-Consistency
- [ ] Least-to-Most Prompting
- [ ] Program-of-Thoughts

#### 评测基准
- [ ] GSM8K（小学数学）
- [ ] MATH（高中数学）
- [ ] HumanEval（代码生成）
- [ ] MMLU（多任务语言理解）
- [ ] BBH (Big-Bench Hard)

#### In-context Learning
- [ ] ICL的机制研究
- [ ] 示例选择策略
- [ ] 示例顺序的影响
- [ ] 为什么Few-shot能work

#### 外推与泛化
- [ ] 长度外推（Length Extrapolation）
- [ ] 分布外泛化（Out-of-Distribution）

---

## 第三层：前沿进展

### 3.1 架构创新

#### 长文本处理
- [ ] 位置外推技术
  - [ ] LongLoRA
  - [ ] YaRN
  - [ ] Position Interpolation
- [ ] StreamingLLM
- [ ] Landmark Attention
- [ ] 长文本基准测试

#### 混合专家模型（MoE）
- [ ] MoE基本原理
- [ ] Sparse MoE vs Dense Model
- [ ] Mixtral架构
- [ ] Switch Transformer
- [ ] 路由策略（Router）

#### State Space Models
- [ ] Mamba架构
- [ ] Jamba（Mamba + Transformer）
- [ ] 与Transformer的对比

#### 其他架构
- [ ] Retentive Networks
- [ ] RWKV

---

### 3.2 多模态

#### Vision-Language
- [ ] CLIP（对比学习）
- [ ] LLaVA（视觉指令微调）
- [ ] GPT-4V / GPT-4o
- [ ] Gemini多模态
- [ ] Qwen-VL

#### 音频
- [ ] Whisper（语音识别）
- [ ] AudioLM
- [ ] Speech-to-Speech模型

#### 统一架构
- [ ] Any-to-Any模型
- [ ] Perceiver系列

---

### 3.3 推理优化

#### 推测解码
- [ ] Speculative Decoding原理
- [ ] Draft Model + Verify
- [ ] Medusa等变体

#### 模型压缩
- [ ] 知识蒸馏（Knowledge Distillation）
- [ ] 剪枝（Pruning）
- [ ] 稀疏化（Sparsification）

#### 量化技术
- [ ] GPTQ（后训练量化）
- [ ] AWQ (Activation-aware Weight Quantization)
- [ ] QuIP / QuIP#
- [ ] SmoothQuant

---

### 3.4 应用创新

#### 代码生成
- [ ] CodeLlama
- [ ] StarCoder / StarCoder2
- [ ] Copilot原理
- [ ] Cursor的实现方式
- [ ] 代码补全 vs 代码生成

#### 知识图谱结合
- [ ] GraphRAG
- [ ] 结构化知识注入

#### 垂直领域模型
- [ ] Medical LLM（医疗）
- [ ] Legal LLM（法律）
- [ ] Finance LLM（金融）
- [ ] Domain Adaptation策略

#### 后训练自动化
- [ ] 数据飞轮（Data Flywheel）
- [ ] Auto-RL
- [ ] Self-improving系统

---

## 学习进度总览

### 完成度统计

- **第一层：工程基础** - 0/60 (0%)
  - Prompt Engineering: 0/15
  - RAG架构: 0/20
  - Agent架构: 0/15
  - API与部署: 0/10

- **第二层：算法核心** - 0/120 (0%)
  - Transformer基础: 0/20
  - 预训练: 0/25
  - 中期训练: 0/5
  - 指令微调: 0/20
  - RLHF/RLAIF: 0/25
  - 对齐技术: 0/15
  - 推理与泛化: 0/10

- **第三层：前沿进展** - 0/40 (0%)
  - 架构创新: 0/15
  - 多模态: 0/10
  - 推理优化: 0/8
  - 应用创新: 0/7

**总计**：0/220 (0%)

---

## 阶段性里程碑

- [ ] **里程碑1**：完成工程基础（60个知识点）
- [ ] **里程碑2**：掌握Transformer核心（20个知识点）
- [ ] **里程碑3**：理解训练全流程（50个知识点）
- [ ] **里程碑4**：跟进前沿技术（40个知识点）
- [ ] **里程碑5**：完整知识体系（220个知识点）

---

## 更新说明

- 每完成一个知识点的学习，将 `[ ]` 改为 `[x]`
- 如果正在学习某个知识点，可标记为 `[~]`
- 导师会根据每日练习的表现，建议更新相应知识点的状态
- 定期（每周/每月）回顾完成度统计，了解学习进展

---

## 更新日志

| 日期 | 更新内容 |
|------|----------|
| 2025-12-15 | 创建知识点清单体系 |
|  |  |
