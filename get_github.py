import requests
from pydantic import BaseModel
from typing import List

# --- 1. 定义数据的“模具” ---
class Repo(BaseModel):
    name: str           # 仓库名字
    description: str | None = None # 仓库描述 (可能没有)
    stargazers_count: int # 获得了多少个星星

# --- 2. 核心侦探函数 ---
def get_my_repos(username: str):
    print(f"🕵️‍♂️ 正在扫描 {username} 的所有仓库清单...")
    
    # 注意：这里的网址变了，后面加了 /repos
    url = f"https://api.github.com/users/{username}/repos"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        raw_list = response.json() # 这次拿到的是一个列表(List)，不是单个字典
        print(f"✅ 扫描成功！共发现 {len(raw_list)} 个项目。")
        
        # --- 关键点：用循环处理列表 ---
        # 就像老师批改作业，一本一本看
        for item in raw_list:
            repo = Repo(**item) # 把数据塞进模具
            print("-" * 20)
            print(f"📂 项目名: {repo.name}")
            print(f"⭐ 星星数: {repo.stargazers_count}")
            if repo.description:
                print(f"📝 描  述: {repo.description}")
    else:
        print(f"❌ 扫描失败，状态码: {response.status_code}")

# --- 主程序 ---
if __name__ == "__main__":
    # 你的真名
    my_name = "lin-jingzhi"
    get_my_repos(my_name)