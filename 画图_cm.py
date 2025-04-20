import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'SimSun', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 全局增大字体大小
plt.rcParams.update({'font.size': 14})

# 数据
channels = ['1024', '2048', '4096']
map50 = [0.628, 0.628, 0.604]
map50_95 = [0.339, 0.344, 0.329]

# 创建两个子图
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 9), sharex=True, gridspec_kw={'height_ratios': [1, 1]})

# 上半部分 - mAP50
x = np.arange(len(channels))
ax1.plot(x, map50, 'o-', linewidth=2.5, markersize=10, color='tab:blue', label='mAP50(%)')

# 在数据点上添加数值标签
for i, v in enumerate(map50):
    ax1.text(i, v + 0.002, f'{v:.3f}', ha='center', va='bottom', fontsize=13)

# 高亮最佳值的点
best_map50_idx = map50.index(max(map50))
ax1.plot(best_map50_idx, map50[best_map50_idx], 'o', markersize=14, markerfacecolor='none', 
         markeredgecolor='darkred', markeredgewidth=2)

# 设置上半部分的y轴范围
ax1.set_ylim(0.600, 0.630)
ax1.set_ylabel('mAP50值', fontsize=16)
ax1.tick_params(axis='y', labelsize=15)
ax1.legend(loc='lower right', fontsize=15)

# 下半部分 - mAP50-95
ax2.plot(x, map50_95, 's-', linewidth=2.5, markersize=10, color='tab:orange', label='mAP50-95(%)')

# 在数据点上添加数值标签
for i, v in enumerate(map50_95):
    ax2.text(i, v + 0.002, f'{v:.3f}', ha='center', va='bottom', fontsize=13)

# 高亮最佳值的点
best_map50_95_idx = map50_95.index(max(map50_95))
ax2.plot(best_map50_95_idx, map50_95[best_map50_95_idx], 's', markersize=14, markerfacecolor='none', 
         markeredgecolor='darkred', markeredgewidth=2)

# 设置下半部分的y轴范围
ax2.set_ylim(0.320, 0.350)
ax2.set_xlabel('中间通道数', fontsize=16)
ax2.set_ylabel('mAP50-95值', fontsize=16)
ax2.tick_params(axis='both', labelsize=15)
ax2.legend(loc='lower right', fontsize=15)

# 设置x轴刻度
ax2.set_xticks(x)
ax2.set_xticklabels(channels)

# 设置总标题
# fig.suptitle('不同中间通道数值的消融实验结果', fontsize=18, y=0.98)

# 调整布局
plt.tight_layout()
plt.subplots_adjust(top=0.93)

# 保存图片
plt.savefig('channel_ablation_results_split_y.png', dpi=300, bbox_inches='tight')

# 显示图片
# plt.show()