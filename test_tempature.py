import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows 常用黑体，macOS/Linux 请按需修改
plt.rcParams['axes.unicode_minus'] = False

def softmax(logits):
    exp_logits = np.exp(logits - np.max(logits))
    return exp_logits / np.sum(exp_logits)

# 原始概率和反推 logits
probs = np.array([0.7, 0.15, 0.10, 0.05])
classes = ['饭', '面', '饺子', '其他']
logits = np.log(probs)

# 定义要绘制的温度列表（包含原始温度 T=1.0）
temperatures = [1.0,0.5,1.5,2.0]

# 创建 2x2 的子图布局
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
axes = axes.flatten()  # 扁平化便于索引

for i, T in enumerate(temperatures):
    # 计算该温度下的概率
    new_logits = logits / T
    new_probs = softmax(new_logits)
    
    # 绘制条形图
    ax = axes[i]
    bars = ax.bar(classes, new_probs, color='steelblue')
    ax.set_ylim(0, 1)
    ax.set_ylabel('概率')
    ax.set_title(f'温度 T = {T}')
    
    # 在柱子上方标注数值
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.02,
                f'{height:.3f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.show()