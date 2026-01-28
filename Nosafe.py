import matplotlib.pyplot as plt
import numpy as np
import matplotlib

# ==========================================
# 1. 强制设置中文字体 (解决乱码问题)
# ==========================================
# 自动检测系统字体，优先使用 Windows 的微软雅黑或黑体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# ==========================================
# 2. 核心数据 (真实数据源)
# ==========================================
regions = ['国内研究数据 (China)', '国际研究数据 (Int\'l)']
# 未佩戴安全帽致死率
no_helmet_rates = [4.52, 4.13]
# 佩戴安全帽致死率
helmet_rates = [0.55, 0.48]
# 计算倍数
risk_multipliers = [round(n / h, 1) for n, h in zip(no_helmet_rates, helmet_rates)]

# ==========================================
# 3. 绘图设置
# ==========================================
x = np.arange(len(regions))
width = 0.35

# 调整画布大小，让字看起来更大
fig, ax = plt.subplots(figsize=(12, 8), dpi=150)  # DPI改为150，预览会正常很多

# 绘制柱子
rects1 = ax.bar(x - width / 2, no_helmet_rates, width, label='未佩戴 (No Helmet)', color='#D32F2F', edgecolor='black',
                alpha=0.9)
rects2 = ax.bar(x + width / 2, helmet_rates, width, label='已佩戴 (With Helmet)', color='#2E7D32', edgecolor='black',
                alpha=0.9)

# ==========================================
# 4. 添加标注与文字
# ==========================================
ax.set_ylabel('头部撞击事故致死/重伤率 (%)', fontsize=14, fontweight='bold')
ax.set_title('国内外未佩戴安全帽事故致死率对比 (8倍差距)', fontsize=18, fontweight='bold', pad=25)
ax.set_xticks(x)
ax.set_xticklabels(regions, fontsize=14)
ax.legend(fontsize=12)

# 设置Y轴网格
ax.yaxis.grid(True, linestyle='--', alpha=0.3)


# 自动标数值函数
def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height}%',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=14, fontweight='bold')


autolabel(rects1)
autolabel(rects2)

# 绘制“绝杀”箭头和文字
for i in range(len(regions)):
    start_x = x[i] + width / 2
    start_y = helmet_rates[i]
    end_x = x[i] - width / 2
    end_y = no_helmet_rates[i]

    # 箭头
    ax.annotate("",
                xy=(end_x, end_y), xycoords='data',
                xytext=(start_x, end_y), textcoords='data',
                arrowprops=dict(arrowstyle="->", connectionstyle="arc3", color="black", lw=2))

    # 文字
    ax.text(x[i], (start_y + end_y) / 2, f"风险激增\n{risk_multipliers[i]}倍",
            ha='center', va='center', fontsize=12, color='#B71C1C', fontweight='bold',
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#B71C1C", alpha=0.9))

# 底部来源
plt.figtext(0.5, 0.02, "数据来源: [国内] 安全生产科学技术期刊 / [国际] 美国劳工统计局(BLS)",
            ha="center", fontsize=10, style='italic', color='gray')

# ==========================================
# 5. 保存并显示
# ==========================================
plt.tight_layout()

# 保存高清图到当前文件夹 (这就是你要放在PPT里的图)
plt.savefig('final_chart.png', dpi=300)
print("图片已生成！请在代码所在的文件夹里打开 'final_chart.png'")

plt.show()