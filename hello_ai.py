from openai import OpenAI

# 1. 填入你刚才复制的那个 API-KEY
my_api_key = "sk-9c6ad45879ac4f848c2bbc4bb7852bf5" 

client = OpenAI(
    api_key=my_api_key, 
    base_url="https://api.deepseek.com"
)

print("🤖 正在呼叫 AI 大脑为你定制 GitHub 简历文案...")

try:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是一位专业的职业规划师，擅长为程序员编写精美的 GitHub 个人简介。"},
            {"role": "user", "content": """
                请为我生成一份 GitHub 个人主页的 README 文案。
                我的情况：
                1. 坐标：江苏无锡。
                2. 身份：大四学生，正在冲击 AI/Python 相关 Offer。
                3. 技能：刚刚入门 Python，已经能熟练调用 GitHub API 和 DeepSeek API。
                4. 风格：专业、有潜力、积极向上。
                请用 Markdown 格式输出，包含：一句 Slogan、关于我、当前学习计划、联系方式。
            """}
        ]
    )
    
    # 获取 AI 生成的内容
    content = response.choices[0].message.content
    
    print("\n" + "="*50)
    print("✨ DeepSeek 为你定制的 GitHub 主页文案：")
    print(content)
    print("="*50 + "\n")
    
    # 自动帮你把文案保存成一个本地文件，方便你复制
    with open("my_github_readme.md", "w", encoding="utf-8") as f:
        f.write(content)
    print("📝 文案已同步保存到左侧文件：my_github_readme.md")

except Exception as e:
    print(f"❌ 出错了: {e}")