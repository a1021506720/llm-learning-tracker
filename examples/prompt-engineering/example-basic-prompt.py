"""
基础提示工程示例
演示如何使用不同的提示词技巧与LLM交互
"""

# 示例1：基础提示
basic_prompt = """
请解释什么是Transformer架构。
"""

# 示例2：结构化提示
structured_prompt = """
任务：解释Transformer架构
要求：
1. 用简单的语言解释
2. 包含主要组件
3. 说明其优势
4. 不超过300字
"""

# 示例3：Few-shot学习
few_shot_prompt = """
请根据以下示例，提取文本中的情感：

示例1：
文本："这部电影太棒了！"
情感：积极

示例2：
文本："我不太喜欢这个产品。"
情感：消极

示例3：
文本："今天天气不错。"
情感：中性

现在请分析：
文本："这个功能真是太有用了！"
情感：
"""

# 示例4：Chain-of-Thought（思维链）
cot_prompt = """
问题：一个班级有30个学生，其中60%是女生。如果又有5个男生加入，现在女生占班级的百分比是多少？

请一步步思考：
1. 首先计算原来有多少女生
2. 计算原来有多少男生
3. 计算加入新男生后的总人数
4. 计算女生的新百分比

让我们开始：
"""

# 示例5：角色扮演
role_play_prompt = """
你是一位经验丰富的机器学习工程师。一位初学者问你：
"我应该先学PyTorch还是TensorFlow？"

请以专业且友好的方式回答，并给出你的建议和理由。
"""

# 示例6：限制输出格式
format_prompt = """
请用JSON格式总结以下信息：
- 模型名称：GPT-3
- 发布年份：2020
- 参数量：175B
- 主要特点：少样本学习能力强

输出格式：
{
  "model_name": "",
  "year": ,
  "parameters": "",
  "key_feature": ""
}
"""

def main():
    """
    主函数 - 演示如何使用这些提示词

    在实际应用中，你需要：
    1. 安装OpenAI或其他LLM的Python客户端
    2. 配置API密钥
    3. 调用API发送提示词
    """
    print("提示工程示例")
    print("=" * 50)

    prompts = {
        "基础提示": basic_prompt,
        "结构化提示": structured_prompt,
        "Few-shot学习": few_shot_prompt,
        "思维链": cot_prompt,
        "角色扮演": role_play_prompt,
        "格式限制": format_prompt,
    }

    for name, prompt in prompts.items():
        print(f"\n{name}:")
        print("-" * 50)
        print(prompt)

    # TODO: 添加实际的API调用代码
    # 示例：
    # from openai import OpenAI
    # client = OpenAI(api_key="your-api-key")
    # response = client.chat.completions.create(
    #     model="gpt-3.5-turbo",
    #     messages=[{"role": "user", "content": basic_prompt}]
    # )
    # print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
