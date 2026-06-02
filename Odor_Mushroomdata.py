import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import seaborn as sns

from sourcecode.Checkmushroom import mushroomdata

odors = mushroomdata['odor'].value_counts()
m_height = odors.values.tolist()
odors.axes
smell_labels = odors.axes[0].tolist()
print(m_height)
print(smell_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height,'%d' % int(height),ha='center', va='bottom',fontsize=fontsize)

ind = np.arange(9)
width = 0.5

colors = ['#DEB887', '#778899', '#DC143C', '#FFFF00', '#f8f8ff', '#F0DC82', '#FF69B4', '#D22D1E', '#008000']
fig, ax = plt.subplots(figsize=(10, 7))
odors_bars = ax.bar(ind, m_height, width, color=colors)

ax.set_xlabel("Odor（气味）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Odor Number（蘑菇气味的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('none', 'foul\n（臭味）', 'fishy\n（鱼腥味）', 'spicy\n（辣味）', 'almond\n（杏仁味）', 'anise\n（茴香味）', 'pungent\n（刺鼻味）', 'creosote\n（杂酚油味）', 'musty\n（霉味）'), fontsize=12)
autolabel(odors_bars)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  5、Odor（气味）: almond=a（杏仁味）,anise=l（茴香味）,creosote=c（杂酚油味）,fishy=y（鱼腥味）,foul=f（臭味）, musty=m（霉味）,none=n（无味）,pungent=p（刺鼻味）,spicy=s（辣味）
odors = mushroomdata['odor'].value_counts() #计算各种蘑菇气味的数量
m_height = odors.values.tolist()
odors.axes
smell_labels = odors.axes[0].tolist()
print(m_height)
print(smell_labels)
def autolabel(rects,fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height,'%d' % int(height),ha='center', va='bottom',fontsize=fontsize)

ind = np.arange(9)
width = 0.7
# 创建两个列表，分别为各气味有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for odor in smell_labels:
    size = len(mushroomdata[mushroomdata['odor'] == odor].index)  # 各气味蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['odor'] == odor) & (mushroomdata['classes'] == 'e')].index)  # 各气味可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Odor（气味）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Odor（基于气味的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('none', 'foul\n（臭味）', 'fishy\n（鱼腥味）', 'spicy\n（辣味）', 'almond\n（杏仁味）', 'anise\n（茴香味）', 'pungent\n（刺鼻味）', 'creosote\n（杂酚油味）', 'musty\n（霉味）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()