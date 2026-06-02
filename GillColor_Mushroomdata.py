import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import seaborn as sns

from sourcecode.Checkmushroom import mushroomdata

gill_colors = mushroomdata['gill-color'].value_counts()
m_height = gill_colors.values.tolist()
gill_colors.axes
gill_color_labels = gill_colors.axes[0].tolist()
print(m_height)
print(gill_color_labels)
def autolabel(rects,fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height,'%d' % int(height),ha='center', va='bottom',fontsize=fontsize)

ind = np.arange(12)
width = 0.5

colors = ['#DEB887', '#FFC0CB', '#FFFFFF', '#A52A2A', '#808080', '#D2691E', '#800080', '#000000', '#FF0000', '#FFFF00', '#FFA500', '#008000']
fig, ax = plt.subplots(figsize=(10, 7))
gill_colors_bars = ax.bar(ind, m_height, width, color=colors)

ax.set_xlabel("Gill Color（鳃-颜色）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Gill Color Number（蘑菇鳃-颜色的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('buff', 'pink', 'white', 'brown', 'gray', 'chocolate', 'purple', 'black', 'red', 'yellow', 'orange', 'green'),fontsize=12)
autolabel(gill_colors_bars)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#有无毒对比
gill_colors = mushroomdata['gill-color'].value_counts() #计算各种蘑菇鳃-颜色的数量
m_height = gill_colors.values.tolist()
gill_colors.axes
gill_color_labels = gill_colors.axes[0].tolist()
print(m_height)
print(gill_color_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(12)
width = 0.7
# 创建两个列表，分别为各鳃-颜色有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for gill_color in gill_color_labels:
    size = len(mushroomdata[mushroomdata['gill-color'] == gill_color].index)  # 各鳃-颜色蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['gill-color'] == gill_color) & (mushroomdata['classes'] == 'e')].index)  # 各鳃-颜色可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Gill-Color（鳃-颜色）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Gill-Color（基于鳃-颜色的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('buff', 'pink', 'white', 'brown', 'gray', 'chocolate', 'purple', 'black', 'red', 'yellow', 'orange', 'green'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

