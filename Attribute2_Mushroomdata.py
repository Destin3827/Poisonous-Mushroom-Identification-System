import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import seaborn as sns

from sourcecode.Checkmushroom import mushroomdata

#  12、stalk-surface-above-ring（茎杆-表面-上环）: fibrous=f（纤维状）,scaly=y（鳞状）,silky=k（柔滑的）,smooth=s（光滑的）
stalk_surface_above_rings = mushroomdata['stalk-surface-above-ring'].value_counts()
m_height = stalk_surface_above_rings.values.tolist()
stalk_surface_above_rings.axes
stalk_surface_above_ring_labels = stalk_surface_above_rings.axes[0].tolist()
print(m_height)
print(stalk_surface_above_ring_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(4)      #因为该特征属性有4个，所以设置4个颜色
width = 0.5                #设置bar的宽度

colors = ['#FFA500', '#2E8B57', '#800080', '#0000FF']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
stalk_surface_above_rings_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Stalk-Surface-Above-Ring（茎杆-表面-上环）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom-Stalk-Surface-Above-Ring Number（蘑菇茎杆-表面-上环的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('smooth（光滑的）', 'silky（柔滑的）', 'fibrous（纤维状）', 'scaly（鳞状）'), fontsize=12)
autolabel(stalk_surface_above_rings_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  13、stalk-surface-below-ring（茎杆-表面-下环）: fibrous=f（纤维状）,scaly=y（鳞状）,silky=k（柔滑的）,smooth=s（光滑的）
stalk_surface_below_rings = mushroomdata['stalk-surface-below-ring'].value_counts()
m_height = stalk_surface_below_rings.values.tolist()
stalk_surface_below_rings.axes
stalk_surface_below_ring_labels = stalk_surface_below_rings.axes[0].tolist()
print(m_height)
print(stalk_surface_below_ring_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(4)      #因为该特征属性有4个，所以设置4个颜色
width = 0.5                #设置bar的宽度

colors = ['#A52A2A', '#DEB887', '#FF7F50', '#808080']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
stalk_surface_below_rings_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Stalk-Surface-Below-Ring（茎杆-表面-下环）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Stalk-Surface-Below-Ring Number（蘑菇茎杆-表面-下环的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('smooth（光滑的）', 'silky（柔滑的）', 'fibrous（纤维状）', 'scaly（鳞状）'), fontsize=12)
autolabel(stalk_surface_below_rings_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#14、  stalk-color-above-ring（茎杆-颜色-上环）: brown=n（褐色）,buff=b（浅黄）,cinnamon=c（肉桂色）,gray=g（灰色）,orange=o（橙色）, pink=p（粉色）,red=e（红色）,white=w（白色）,yellow=y（黄色）
stalk_color_above_rings = mushroomdata['stalk-color-above-ring'].value_counts()
m_height = stalk_color_above_rings.values.tolist()
stalk_color_above_rings.axes
stalk_color_above_ring_labels = stalk_color_above_rings.axes[0].tolist()
print(m_height)
print(stalk_color_above_ring_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(9)      #因为该特征属性有9个，所以设置9个颜色
width = 0.5                #设置bar的宽度

colors = ['#FFFFFF', '#FFC0CB', '#808080', '#A52A2A', '#DEB887', '#FFA500', '#FF0000', '#FF7F50', '#FFFF00']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
stalk_color_above_rings_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Stalk-Color-Above-Ring（茎杆-颜色-上环）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Stalk-Color-Above-Ring Number（蘑菇茎杆-颜色-上环的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('white', 'pink', 'gray', 'brown', 'buff', 'orange', 'red', 'cinnamon', 'yellow'), fontsize=12)
autolabel(stalk_color_above_rings_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#15、  stalk-color-below-ring（茎杆-颜色-上环）: brown=n（褐色）,buff=b（浅黄）,cinnamon=c（肉桂色）,gray=g（灰色）,orange=o（橙色）, pink=p（粉色）,red=e（红色）,white=w（白色）,yellow=y（黄色）
stalk_color_below_rings = mushroomdata['stalk-color-below-ring'].value_counts()
m_height = stalk_color_below_rings.values.tolist()
stalk_color_below_rings.axes
stalk_color_below_ring_labels = stalk_color_below_rings.axes[0].tolist()
print(m_height)
print(stalk_color_below_ring_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(9)      #因为该特征属性有9个，所以设置9个颜色
width = 0.5                #设置bar的宽度

colors = ['#FFFFFF', '#FFC0CB', '#808080', '#A52A2A', '#DEB887', '#FFA500', '#FF0000', '#FF7F50', '#FFFF00']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
stalk_color_below_rings_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Stalk-Color-Below-Ring（茎杆-颜色-下环）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Stalk-Color-Below-Ring Number（蘑菇茎杆-颜色-下环的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('white', 'pink', 'gray', 'brown', 'buff', 'orange', 'red', 'cinnamon', 'yellow'), fontsize=12)
autolabel(stalk_color_below_rings_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()


#17、veil-color（菌幕-颜色）: brown=n（褐色）,orange=o（橙色）,white=w（白色）,yellow=y（黄色）
veil_colors = mushroomdata['veil-color'].value_counts()
m_height = veil_colors.values.tolist()
veil_colors.axes
veil_color_labels = veil_colors.axes[0].tolist()
print(m_height)
print(veil_color_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(4)      #因为该特征属性有4个，所以设置4个颜色
width = 0.5                #设置bar的宽度

colors = ['#8FBC8F', '#A52A2A', '#FFA500', '#FFFF00']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
veil_colors_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Veil-Color（菌幕-颜色）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Veil-Color Number（蘑菇菌幕-颜色的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('white', 'brown', 'orange', 'yellow'), fontsize=12)
autolabel(veil_colors_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#18、 ring-number（环-数目）: none=n（无）,one=o（1个）,two=t（2个）
ring_numbers = mushroomdata['ring-number'].value_counts()
m_height = ring_numbers.values.tolist()
ring_numbers.axes
ring_number_labels = ring_numbers.axes[0].tolist()
print(m_height)
print(ring_number_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(3)      #因为该特征属性有3个，所以设置3个颜色
width = 0.5                #设置bar的宽度

colors = ['#FFA500', '#FFC0CB', '#FF0000']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
ring_numbers_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Ring-Number（环-数目）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Ring-Number Number（蘑菇环-数目的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('one', 'two', 'none'), fontsize=12)
autolabel(ring_numbers_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#19、  ring-type（环-类型）: cobwebby=c（蛛网状的）,evanescent=e（容易消散的）,flaring=f（喇叭状的）,large=l（大的）, none=n（无）,pendant=p（下垂的）,sheathing=s（覆盖的）,zone=z（环带）
ring_types = mushroomdata['ring-type'].value_counts()
m_height = ring_types.values.tolist()
ring_types.axes
ring_type_labels = ring_types.axes[0].tolist()
print(m_height)
print(ring_type_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(5)      #因为该特征属性有5个，所以设置5个颜色
width = 0.5             #设置bar的宽度

colors = ['#FFA500', '#FFC0CB', '#FF0000', '#A52A2A', '#DEB887']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
ring_types_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Ring-Type（环-类型）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Ring-Type Number（蘑菇环-类型的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('pendant', 'evanescent', 'large', 'flaring', 'none'), fontsize=12)
autolabel(ring_types_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#20、  spore-print-color（孢子-印记-颜色）: black=k(黑色),brown=n（褐色）,buff=b（浅黄色）,chocolate=h（巧克力色）,green=r（绿色）, orange=o（橙色）,purple=u紫色,white=w（白色）,yellow=y（黄色）
spore_print_colors = mushroomdata['spore-print-color'].value_counts()
m_height = spore_print_colors.values.tolist()
spore_print_colors.axes
spore_print_color_labels = spore_print_colors.axes[0].tolist()
print(m_height)
print(spore_print_color_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(9)      #因为该特征属性有9个，所以设置9个颜色
width = 0.5             #设置bar的宽度

colors = ['#F5F5F5', '#A52A2A', '#000000', '#D2691E', '#008000', '#800080', '#FFA500', '#FFFF00', '#DEB887']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
spore_print_colors_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Spore-Print-Color（孢子-印记-颜色）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Spore-Print-Color Number（蘑菇孢子-印记-颜色的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('white', 'brown', 'black', 'chocolate', 'green', 'purple', 'orange', 'yellow', 'buff'), fontsize=12)
autolabel(spore_print_colors_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#21、  population（种群）: abundant=a,clustered=c,numerous=n, scattered=s,several=v,solitary=y
mushroom_population = mushroomdata['population'].value_counts()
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

#22、  habitat（栖息地）: grasses=g（杂草地）,leaves=l（树叶）,meadows=m（草甸）,paths=p（路边）, urban=u（城市）,waste=w（荒地）,woods=d（森林）
mushroom_habitats = mushroomdata['habitat'].value_counts()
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
width = 0.5

colors = ['#A52A2A',  '#008000', '#000000', '#0000FF', '#FF0000', '#FFFF00', '#00FFFF']
fig, ax = plt.subplots(figsize=(10, 7))
mushroom_habitats_bars = ax.bar(ind, m_height, width, color=colors)

ax.set_xlabel("Habitat（栖息地）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Habitat Number（蘑菇栖息地的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('woods', 'grasses', 'paths', 'leaves', 'urban', 'meadows', 'waste'), fontsize=12)
autolabel(mushroom_habitats_bars)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()