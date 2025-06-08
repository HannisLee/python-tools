import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.colors import LinearSegmentedColormap

# 设置中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 假设的先验分布数据 - 在实际应用中应替换为真实数据
# 不同模型的y_hat先验分布特性
# 创建更精确的模拟数据
np.random.seed(42)  # 确保结果可重现

# 设置分布参数
models = ['Factorized', 'Hyperprior', 'Joint', 'Cheng2020']
n_samples = 100000  # 使用大量样本获得平滑分布

# 生成示例数据
data = {}
data['Factorized'] = np.random.laplace(0, 1, n_samples)  # 拉普拉斯分布
data['Hyperprior'] = np.random.normal(0, 0.8, n_samples)  # 高斯分布
# Joint模型 - 混合分布
data['Joint'] = np.concatenate([
    np.random.normal(-0.5, 0.5, int(n_samples * 0.3)),
    np.random.normal(0, 0.3, int(n_samples * 0.4)),
    np.random.normal(0.5, 0.5, int(n_samples * 0.3))
])
# Cheng2020模型 - 更复杂的混合分布
data['Cheng2020'] = np.concatenate([
    np.random.normal(-1, 0.3, int(n_samples * 0.2)),
    np.random.normal(0, 0.2, int(n_samples * 0.6)),
    np.random.normal(1, 0.3, int(n_samples * 0.2))
])

# 设置bins，根据数据范围合理划分
bins = np.linspace(-3, 3, 25)  # 更细粒度的bin划分

# 创建图表
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
axes = axes.flatten()

# 颜色映射
colors = ['#4C72B0', '#55A868', '#C44E52', '#8172B3']

# 绘制直方图并计算分布数据
table_data = []
bin_labels = []

for i in range(len(bins) - 1):
    bin_labels.append(f'[{bins[i]:.2f}, {bins[i + 1]:.2f})')

# 创建表格的DataFrame
df = pd.DataFrame(index=bin_labels)

for i, model in enumerate(models):
    # 计算直方图
    hist, bin_edges = np.histogram(data[model], bins=bins, density=True)
    # 将密度值转换为百分比
    percentages = hist * np.diff(bin_edges) * 100

    # 绘制直方图
    axes[i].hist(data[model], bins=bins, density=True, alpha=0.7,
                 color=colors[i], edgecolor='black', linewidth=0.5)

    # 添加KDE曲线
    sns.kdeplot(data[model], ax=axes[i], color='black', linewidth=2)

    # 设置图表属性
    axes[i].set_title(f'{model}模型的y_hat先验分布', fontsize=12)
    axes[i].set_xlabel('y_hat值', fontsize=10)
    axes[i].set_ylabel('概率密度', fontsize=10)
    axes[i].grid(alpha=0.3)
    axes[i].set_xlim([-3, 3])

    # 将数据添加到DataFrame
    df[model] = [f'{p:.2f}%' for p in percentages]

plt.tight_layout()
plt.savefig('prior_distributions_histogram.png', dpi=300, bbox_inches='tight')

# 创建热力图表格
plt.figure(figsize=(12, 14))
# 将百分比转换为浮点数以用于热力图
heat_data = df.copy()
for model in models:
    heat_data[model] = heat_data[model].str.rstrip('%').astype(float)

# 自定义颜色映射
cmap = LinearSegmentedColormap.from_list('custom_cmap', ['#f7fbff', '#08306b'])

# 绘制热力图
ax = sns.heatmap(heat_data, annot=df.values, fmt='', cmap=cmap,
                 linewidths=0.5, cbar_kws={'label': '百分比 (%)'})

# 设置标题和标签
plt.title('不同模型的y_hat先验分布表', fontsize=14, pad=20)
plt.ylabel('y_hat区间', fontsize=12)
plt.xticks(rotation=0)
plt.yticks(rotation=0)

# 保存图表
plt.tight_layout()
plt.savefig('prior_distributions_table.png', dpi=300, bbox_inches='tight')

# 另外创建一个直接比较所有模型的图表
plt.figure(figsize=(10, 6))
for i, model in enumerate(models):
    sns.kdeplot(data[model], label=model, color=colors[i], linewidth=2)

plt.title('所有模型y_hat先验分布比较', fontsize=14)
plt.xlabel('y_hat值', fontsize=12)
plt.ylabel('概率密度', fontsize=12)
plt.grid(alpha=0.3)
plt.legend()
plt.xlim([-3, 3])
plt.tight_layout()
plt.savefig('prior_distributions_comparison.png', dpi=300, bbox_inches='tight')

print("完成绘制y_hat先验分布可视化")