import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import seaborn as sns

from sourcecode.Checkmushroom import mushroomdata

#  12、stalk-surface-above-ring（茎杆-表面-上环）: fibrous=f（纤维状）,scaly=y（鳞状）,silky=k（柔滑的）,smooth=s（光滑的）
stalk_surface_above_rings = mushroomdata['stalk-surface-above-ring'].value_counts() #计算各种茎杆-表面-上环的数量
m_height = stalk_surface_above_rings.values.tolist()
stalk_surface_above_rings.axes
stalk_surface_above_ring_labels = stalk_surface_above_rings.axes[0].tolist()
print(m_height)
print(stalk_surface_above_ring_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height,'%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(4)
width = 0.7
# 创建两个列表，分别为各茎杆-表面-上环有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for stalk_surface_above_ring in stalk_surface_above_ring_labels:
    size = len(mushroomdata[mushroomdata['stalk-surface-above-ring'] == stalk_surface_above_ring].index)  # 各茎杆-表面-上环蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['stalk-surface-above-ring'] == stalk_surface_above_ring) & (mushroomdata['classes'] == 'e')].index)  # 各茎杆-表面-上环可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Stalk-Surface-Above-Ring（茎杆-表面-上环）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Stalk-Surface-Above-Ring（茎-表-上的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('smooth（光滑的）', 'silky（柔滑的）', 'fibrous（纤维状）', 'scaly（鳞状）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  13、stalk-surface-below-ring（茎杆-表面-下环）: fibrous=f（纤维状）,scaly=y（鳞状）,silky=k（柔滑的）,smooth=s（光滑的）
stalk_surface_below_rings = mushroomdata['stalk-surface-below-ring'].value_counts() #计算各种茎杆-表面-下环的数量
m_height = stalk_surface_below_rings.values.tolist()
stalk_surface_below_rings.axes
stalk_surface_below_ring_labels = stalk_surface_below_rings.axes[0].tolist()
print(m_height)
print(stalk_surface_below_ring_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height,'%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(4)
width = 0.7
# 创建两个列表，分别为各茎杆-表面-下环有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for stalk_surface_below_ring in stalk_surface_below_ring_labels:
    size = len(mushroomdata[mushroomdata['stalk-surface-below-ring'] == stalk_surface_below_ring].index)  # 各茎杆-表面-下环蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['stalk-surface-below-ring'] == stalk_surface_below_ring) & (mushroomdata['classes'] == 'e')].index)  # 各茎杆-表面-下环可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Stalk-Surface-Below-Ring（茎杆-表面-下环）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Stalk-Surface-Below-Ring（茎-表-下的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('smooth（光滑的）', 'silky（柔滑的）', 'fibrous（纤维状）', 'scaly（鳞状）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#14、  stalk-color-above-ring（茎杆-颜色-上环）: brown=n（褐色）,buff=b（浅黄）,cinnamon=c（肉桂色）,gray=g（灰色）,orange=o（橙色）, pink=p（粉色）,red=e（红色）,white=w（白色）,yellow=y（黄色）
stalk_color_above_rings = mushroomdata['stalk-color-above-ring'].value_counts() #计算各种茎杆-颜色-上环的数量
m_height = stalk_color_above_rings.values.tolist()
stalk_color_above_rings.axes
stalk_color_above_ring_labels = stalk_color_above_rings.axes[0].tolist()
print(m_height)
print(stalk_color_above_ring_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height,'%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(9)
width = 0.7
# 创建两个列表，分别为各茎杆-颜色-上环有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for stalk_color_above_ring in stalk_color_above_ring_labels:
    size = len(mushroomdata[mushroomdata['stalk-color-above-ring'] == stalk_color_above_ring].index)  # 各茎杆-颜色-上环蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['stalk-color-above-ring'] == stalk_color_above_ring) & (mushroomdata['classes'] == 'e')].index)  # 各茎杆-颜色-上环可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Stalk-Color-Above-Ring（茎杆-颜色-上环）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Stalk-Color-Above-Ring（茎-颜-上的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('white', 'pink', 'gray', 'brown', 'buff', 'orange', 'red', 'cinnamon', 'yellow'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#15、  stalk-color-below-ring（茎杆-颜色-上环）: brown=n（褐色）,buff=b（浅黄）,cinnamon=c（肉桂色）,gray=g（灰色）,orange=o（橙色）, pink=p（粉色）,red=e（红色）,white=w（白色）,yellow=y（黄色）
stalk_color_below_rings = mushroomdata['stalk-color-below-ring'].value_counts() #计算各种茎杆-颜色-下环的数量
m_height = stalk_color_below_rings.values.tolist()
stalk_color_below_rings.axes
stalk_color_below_ring_labels = stalk_color_below_rings.axes[0].tolist()
print(m_height)
print(stalk_color_below_ring_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(9)
width = 0.7
# 创建两个列表，分别为各茎杆-颜色-下环有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for stalk_color_below_ring in stalk_color_below_ring_labels:
    size = len(mushroomdata[mushroomdata['stalk-color-below-ring'] == stalk_color_below_ring].index)  # 各茎杆-颜色-下环蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['stalk-color-below-ring'] == stalk_color_below_ring) & (mushroomdata['classes'] == 'e')].index)  # 各茎杆-颜色-下环可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Stalk-Color-Below-Ring（茎杆-表面-下环）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Stalk-Color-Below-Ring（茎-颜-下的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('white', 'pink', 'gray', 'brown', 'buff', 'orange', 'red', 'cinnamon', 'yellow'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()


#17、veil-color（菌幕-颜色）: brown=n（褐色）,orange=o（橙色）,white=w（白色）,yellow=y（黄色）
veil_colors = mushroomdata['veil-color'].value_counts() #计算各种菌幕-颜色的数量
m_height = veil_colors.values.tolist()
veil_colors.axes
veil_color_labels = veil_colors.axes[0].tolist()
print(m_height)
print(veil_color_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(4)
width = 0.7
# 创建两个列表，分别为各菌幕-颜色有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for veil_color in veil_color_labels:
    size = len(mushroomdata[mushroomdata['veil-color'] == veil_color].index)  # 各菌幕-类型蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['veil-color'] == veil_color) & (mushroomdata['classes'] == 'e')].index)  # 各菌幕-类型可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Veil-Color（菌幕-颜色）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based On Veil-Color（基于菌幕-颜色的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('white', 'brown', 'orange', 'yellow'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#18、 ring-number（环-数目）: none=n（无）,one=o（1个）,two=t（2个）
ring_numbers = mushroomdata['ring-number'].value_counts() #计算各种环-数目的数量
m_height = ring_numbers.values.tolist()
ring_numbers.axes
ring_number_labels = ring_numbers.axes[0].tolist()
print(m_height)
print(ring_number_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(3)
width = 0.7
# 创建两个列表，分别为各环-数目有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for ring_number in ring_number_labels:
    size = len(mushroomdata[mushroomdata['ring-number'] == ring_number].index)  # 各环-数目蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['ring-number'] == ring_number) & (mushroomdata['classes'] == 'e')].index)  # 各环-数目可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Ring-Number（环-数目）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based On Ring-Number（基于环-数目的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('one', 'two', 'none'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#19、  ring-type（环-类型）: cobwebby=c（蛛网状的）,evanescent=e（容易消散的）,flaring=f（喇叭状的）,large=l（大的）, none=n（无）,pendant=p（下垂的）,sheathing=s（覆盖的）,zone=z（环带）
ring_types = mushroomdata['ring-type'].value_counts() #计算各种环-类型的数量
m_height = ring_types.values.tolist()
ring_types.axes
ring_type_labels = ring_types.axes[0].tolist()
print(m_height)
print(ring_type_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(5)
width = 0.7
# 创建两个列表，分别为各环-类型有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for ring_type in ring_type_labels:
    size = len(mushroomdata[mushroomdata['ring-type'] == ring_type].index)  # 各环-数目蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['ring-type'] == ring_type) & (mushroomdata['classes'] == 'e')].index)  # 各环-数目可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Ring-Type（环-类型）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based On Ring-Type（基于环-类型的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('pendant', 'evanescent', 'large', 'flaring', 'none'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#20、  spore-print-color（孢子-印记-颜色）: black=k(黑色),brown=n（褐色）,buff=b（浅黄色）,chocolate=h（巧克力色）,green=r（绿色）, orange=o（橙色）,purple=u紫色,white=w（白色）,yellow=y（黄色）
spore_print_colors = mushroomdata['spore-print-color'].value_counts() #计算各种孢子-印记-颜色的数量
m_height = spore_print_colors.values.tolist()
spore_print_colors.axes
spore_print_color_labels = spore_print_colors.axes[0].tolist()
print(m_height)
print(spore_print_color_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(9)
width = 0.7
# 创建两个列表，分别为各孢子-印记-颜色有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for spore_print_color in spore_print_color_labels:
    size = len(mushroomdata[mushroomdata['spore-print-color'] == spore_print_color].index)  # 各孢子-印记-颜色蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['spore-print-color'] == spore_print_color) & (mushroomdata['classes'] == 'e')].index)  # 各孢子-印记-颜色可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Spore-Print-Color（环-类型）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Spore-Print-Color（孢子-印记-颜色的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('white', 'brown', 'black', 'chocolate', 'green', 'purple', 'orange', 'yellow', 'buff'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#21、  habitat（栖息地）: grasses=g（杂草地）,leaves=l（树叶）,meadows=m（草甸）,paths=p（路边）, urban=u（城市）,waste=w（荒地）,woods=d（森林）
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
# 创建两个列表，分别为各种群有毒蘑菇的数量和各气味可食用蘑菇的数量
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

#22、  habitat（栖息地）: grasses=g（杂草地）,leaves=l（树叶）,meadows=m（草甸）,paths=p（路边）, urban=u（城市）,waste=w（荒地）,woods=d（森林）
mushroom_habitats = mushroomdata['habitat'].value_counts() #计算各种蘑菇种群的数量
m_height = mushroom_habitats.values.tolist()
mushroom_habitats.axes
mushroom_habitat_labels = mushroom_habitats.axes[0].tolist()
print(m_height)
print(mushroom_habitat_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(7)
width = 0.7
# 创建两个列表，分别为各种群有毒蘑菇的数量和各气味可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for habitat in mushroom_habitat_labels:
    size = len(mushroomdata[mushroomdata['habitat'] == habitat].index)  # 各种群蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['habitat'] == habitat) & (mushroomdata['classes'] == 'e')].index)  # 各种群可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Habitat（栖息地）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Habitat（基于栖息地的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('woods', 'grasses', 'paths', 'leaves', 'urban', 'meadows', 'waste'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（无毒）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 6)
autolabel(poison_bars, 6)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()