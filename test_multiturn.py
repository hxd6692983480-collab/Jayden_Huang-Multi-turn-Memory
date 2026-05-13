import os
import sys
import io
from dotenv import load_dotenv # 导入加载工具
from openai import OpenAI

# 【核心步骤 A】修复 Windows 终端中文乱码
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 【核心步骤 B】读取 .env 文件里的 API Key
load_dotenv("api_key.env") 

# 初始化客户端
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"), # 从系统环境变量里拿 Key
    base_url="https://dashscope.aliyuncs.com/api/v2/apps/protocols/compatible-mode/v1",
)
# 是否启用思考模式（True 会输出推理过程，False 只输出最终答案）
ENABLE_THINKING = False

# 初始化对话历史（可添加 system 消息设定角色）
messages = [
    {"role": "system", "content": "你是一个有帮助的助手。"}
]

print("多轮对话已启动，输入 exit 或 quit 退出。\n")

while True:
    user_input = input("用户: ")
    if user_input.lower() in ("exit", "quit"):
        print("对话结束。")
        break
    # 将用户消息加入历史
    messages.append({"role": "user", "content": user_input})
    # 调用模型
    response =client.responses.create(
        model="qwen3.5-35b-a3b",
        input=messages,
        extra_body={
            "enable_thinking": ENABLE_THINKING
        }
    )

    # 获取回复内容
    assistant_content = response.output[0].content[0].text
 
 
    print(assistant_content)

    # 将助手回复加入历史
    messages.append({"role": "assistant", "content": assistant_content})
    print()  # 空行分隔