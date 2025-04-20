import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

# 设置中文字体支持
# 方法1：尝试使用系统中已有的中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'SimSun', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 数据
numheads = ['4', '8', '16', '32']
map50 = [0.606, 0.631, 0.618, 0.610]
map50_95 = [0.329, 0.343, 0.332, 0.328]

# 设置图形大小
plt.figure(figsize=(8, 5))

# 设置柱状图宽度
bar_width = 0.35
x = np.arange(len(numheads))

# 创建柱状图
bars1 = plt.bar(x - bar_width/2, map50, bar_width, label='mAP50(%)')
bars2 = plt.bar(x + bar_width/2, map50_95, bar_width, label='mAP50-95(%)')

# 在柱子上添加数值标签
for bar in bars1:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.005,
            f'{height:.3f}', ha='center', va='bottom', fontsize=9)
            
for bar in bars2:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.005,
            f'{height:.3f}', ha='center', va='bottom', fontsize=9)

# 设置图表标题和轴标签
# plt.title('不同numhead数量的消融实验结果')
plt.xlabel('numhead数量', fontsize=16)
plt.ylabel('mAP值', fontsize=16)
plt.xticks(x, numheads)

# 添加图例，并移动到上方中央位置，不会挡住柱子
plt.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), ncol=2)

# 保存图表
plt.savefig('numhead_ablation_results.png', dpi=300)

# PyCharm中可能不需要调用show()
# plt.show()