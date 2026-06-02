import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import seaborn as sns

from sourcecode.Checkmushroom import mushroomdata

mushroom_population = mushroomdata['population'].value_counts()
m_height = mushroom_population.values.tolist()
mushroom_population.axes
community_labels = mushroom_population.axes[0].tolist()
print(m_height)
print(community_labels)
def autolabel(rects,fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height,'%d' % int(height),ha='center', va='bottom',fontsize=fontsize)

ind = np.arange(6)
width = 0.5

colors = ['#808080',  '#FFFF00', '#0000FF', '#FFC0CB', '#D22D1E', '#008000']
fig, ax = plt.subplots(figsize=(10, 7))
mushroom_population_bars = ax.bar(ind, m_height, width, color=colors)

ax.set_xlabel("Population（种群数目）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Population Number（蘑菇种群数目的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('several（各自）', 'solitary（独自）', 'scattered（分散）', 'numerous（众多）', 'abundant（丰富）', 'clustered（聚集）'), fontsize=12)
autolabel(mushroom_population_bars)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

mushroom_population = mushroomdata['population'].value_counts() #计算各种蘑菇种群的数量
m_height = mushroom_population.values.tolist()
mushroom_population.axes
community_labels = mushroom_population.axes[0].tolist()
print(m_height)
print(community_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(6)
width = 0.7
# 创建两个列表，分别为各种群有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for population in community_labels:
    size = len(mushroomdata[mushroomdata['population'] == population].index)  # 各种群蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['population'] == population) & (mushroomdata['classes'] == 'e')].index)  # 各种群可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Population（种群数目）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Population（基于种群数目的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('several（各自）', 'solitary（独自）', 'scattered（分散）', 'numerous（众多）', 'abundant（丰富）', 'clustered（聚集）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（无毒）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 6)
autolabel(poison_bars, 6)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()