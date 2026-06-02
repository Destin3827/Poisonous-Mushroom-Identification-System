import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import seaborn as sns

from sourcecode.Checkmushroom import mushroomdata
#  1、Cap-Shape（菌盖-形状）：bell=b（铃形）,conical=c（圆锥形）,convex=x（凸面形）,flat=f（水平形）, knobbed=k（有节的）,sunken=s（凹陷的）
cap_shapes = mushroomdata['cap-shape'].value_counts()
m_height = cap_shapes.values.tolist()
cap_shapes.axes
cap_shape_labels = cap_shapes.axes[0].tolist()
print(m_height)
print(cap_shape_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(6)    #因为该特征属性有六个，所以设置6个颜色
width = 0.5         #设置bar的宽度

colors = ['#A52A2A', '#808080', '#FF0000', '#FFFF00', '#F5F5F5', '#0000FF']          #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))                   #设置画布大小
cap_shapes_bars = ax.bar(ind, m_height, width, color=colors)       #设置bar的具体参数

#  设置横纵坐标轴和标题
ax.set_xlabel("Cap-Shape（菌盖-形状）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Cap-Shape Number（蘑菇菌盖-形状的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('convex（凸面形）', 'flat（水平形）', 'knobbed（有节的）', 'bell（铃形）', 'sunken（凹陷的）', 'conical（圆锥形）'), fontsize=12)
autolabel(cap_shapes_bars)      #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#1、Cap-Shape（菌盖-形状）：bell=b（铃形）,conical=c（圆锥形）,convex=x（凸面形）,flat=f（水平形）, knobbed=k（有节的）,sunken=s（凹陷的）
cap_shapes = mushroomdata['cap-shape'].value_counts() #计算各种菌盖-形状的数量
m_height = cap_shapes.values.tolist()
cap_shapes.axes
cap_shape_labels = cap_shapes.axes[0].tolist()
print(m_height)
print(cap_shape_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(6)
width = 0.7
# 创建两个列表，分别为各菌盖-形状有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for capShape in cap_shape_labels:
    size = len(mushroomdata[mushroomdata['cap-shape'] == capShape].index)  # 各菌盖-形状蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['cap-shape'] == capShape) & (mushroomdata['classes'] == 'e')].index)  # 各菌盖-形状可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(12, 6))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Cap-Shape(菌盖-形状)", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Cap-Shape（基于菌盖-形状的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('convex（凸面形）', 'flat（水平形）', 'knobbed（有节的）', 'bell（铃形）', 'sunken（凹陷的）', 'conical（圆锥形）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()