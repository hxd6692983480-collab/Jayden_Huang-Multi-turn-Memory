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
#全量输出
stream = client.responses.create(
    model="qwen3.5-35b-a3b",
    input="9.9和9.11哪个大？",
    extra_body={
        "enable_thinking": True  # 启用思考模式
    },
    stream=True
)
for event in stream:
    if event.type == 'response.reasoning_summary_text.delta':
        # 实时打印增量文本
        print(event.delta, end='', flush=True)
    if event.type == 'response.output_text.delta':
        # 实时打印增量文本
        print(event.delta, end='', flush=True)
    elif event.type == 'response.completed':
        print("\n流式输出完成")
print(f"总 Token 数: {event.response.usage.total_tokens}")