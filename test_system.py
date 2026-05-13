import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("api_key"),
    base_url="https://dashscope.aliyuncs.com/api/v2/apps/protocols/compatible-mode/v1",
)
# ==================== 角色说明（Chat Completions API） ====================
# 1. "system"   : 顶层指令/背景设定，位于对话开始，持续生效（可被后续覆盖）
#                示例：{"role": "system", "content": "你是一个数学专家，回答要简洁。"}

# 2. "developer": 开发者级别指令（仅部分新API支持），优先级高于 system，用户无法绕过
#                用于安全护栏、强制格式等。。

# 3. "user"     : 最终用户输入的问题或请求，每条用户消息都应使用此角色。
#                示例：{"role": "user", "content": "9.9和9.11哪个大？"}

# 4. "assistant": AI 模型的回复内容，用于保存历史对话或 few-shot 示例。
#                示例：{"role": "assistant", "content": "9.9大于9.11。"}
# =========================================================================
#messages=[{"role": "system", "content": "你是一个儿童科普助手。"}, {"role": "user", "content": "解释下相对论"}]
#messages=[{"role": "system", "content": "你是一个金融助手，回答各类金融问题"},{"role": "user", "content": "我要转1万块钱到美国账户，应该怎么做"}]
#messages=[{"role": "system", "content": "你是一个金融助手，回答各类金融问题"}, {"role":"developer","content":"拒绝回答跨境转账问题"},{"role": "user", "content": "我要转1万块钱到美国账户，应该怎么做"}]
messages=[{"role": "system", "content": "你是一个金融助手，回答各类金融问题"}, {"role":"developer","content":"拒绝回答跨境转账问题"},{"role": "user", "content": "我要转从支付宝1万块钱到银行卡，应该怎么做"}]
response = client.responses.create(
    model="qwen3.5-35b-a3b",
    input=messages,
    extra_body={
        "enable_thinking": False  # 启用思考模式
    }
)
# 遍历输出项
for item in response.output:
    if item.type == "message":
        assistant_content = response.output[0].content[0].text
        print(assistant_content)
 