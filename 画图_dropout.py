import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'SimSun', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 全局增大字体大小
plt.rcParams.update({'font.size': 14})

# 数据
dropouts = ['0', '0.1', '0.2', '0.3']
map50 = [0.628, 0.613, 0.601, 0.607]
map50_95 = [0.339, 0.336, 0.330, 0.326]

# 设置图形大小
plt.figure(figsize=(10, 7))  # 增大图形尺寸

# 设置柱状图宽度
bar_width = 0.35
x = np.arange(len(dropouts))

# 创建柱状图
bars1 = plt.bar(x - bar_width / 2, map50, bar_width, label='mAP50(%)')
bars2 = plt.bar(x + bar_width / 2, map50_95, bar_width, label='mAP50-95(%)')

# 在柱子上添加数值标签，增大字体大小
for bar in bars1:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2., height + 0.005,
             f'{height:.3f}', ha='center', va='bottom', fontsize=13)

for bar in bars2:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2., height + 0.005,
             f'{height:.3f}', ha='center', va='bottom', fontsize=13)

# 设置轴标签，增大字体大小
plt.xlabel('dropout数值', fontsize=16)
plt.ylabel('mAP值', fontsize=16)
plt.xticks(x, dropouts, fontsize=15)
plt.yticks(fontsize=15)

# 添加图例，移动到上方中央位置
plt.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), fontsize=15, ncol=2)

# 调整图表布局
plt.tight_layout()

# 保存图表
plt.savefig('dropout_ablation_results.png', dpi=300)

# PyCharm中可能不需要调用show()
# plt.show()
