import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import seaborn as sns

from sourcecode.Checkmushroom import mushroomdata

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

#2、Cap-Surface（菌盖-表面）：fibrous=f（纤维状的）,grooves=g（凹槽）,scaly=y（有鳞的）,smooth=s（光滑的）
cap_surfaces = mushroomdata['cap-surface'].value_counts() #计算各种菌盖-表面的数量
m_height = cap_surfaces.values.tolist()
cap_surfaces.axes
cap_surface_labels = cap_surfaces.axes[0].tolist()
print(m_height)
print(cap_surface_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(4)
width = 0.7
# 创建两个列表，分别为各菌盖-表面有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for capSurface in cap_surface_labels:
    size = len(mushroomdata[mushroomdata['cap-surface'] == capSurface].index)  # 各颜色菌盖-表面总数
    edibles = len(mushroomdata[(mushroomdata['cap-surface'] == capSurface) & (mushroomdata['classes'] == 'e')].index)  # 各菌盖-表面可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Cap-Surface（菌盖-表面）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Cap-Surface（基于菌盖-表面的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('scaly（有鳞的）', 'smooth（光滑的）', 'fibrous（纤维状的）', 'grooves（凹槽的）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  3、Cap-Color（菌盖-颜色）：brown=n（褐色/棕色）,buff=b（浅黄色）,cinnamon=c（肉桂色）,gray=g（灰色）,green=r（绿色）,pink=p（粉红色）,purple=u（紫色）,red=e（红色）,white=w（白色）,yellow=y(黄色）
cap_colors = mushroomdata['cap-color'].value_counts() #计算各种菌盖-颜色的数量
m_height = cap_colors.values.tolist()
cap_colors.axes
cap_color_labels = cap_colors.axes[0].tolist()
print(m_height)
print(cap_color_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(10)
width = 0.7
# 创建两个列表，分别为各菌盖-颜色有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for capColor in cap_color_labels:
    size = len(mushroomdata[mushroomdata['cap-color'] == capColor].index)  # 各菌盖-颜色蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['cap-color'] == capColor) & (mushroomdata['classes'] == 'e')].index)  # 各菌盖-颜色可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Cap-Color（菌盖-颜色）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Cap-Color（基于菌盖-颜色的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('brown', 'gray', 'red', 'yellow', 'white', 'buff', 'pink', 'cinnamon', 'purple', 'green'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  4、Bruises（青肿）：bruises=t（青肿）,no=f（无）
bruise = mushroomdata['bruises'].value_counts() #计算各种青肿的数量
m_height = bruise.values.tolist()
bruise.axes
contusion_labels = bruise.axes[0].tolist()
print(m_height)
print(contusion_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height),
                ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)
width = 0.7
# 创建两个列表，分别为各青肿有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for bruis in contusion_labels:
    size = len(mushroomdata[mushroomdata['bruises'] == bruis].index)  # 各青肿蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['bruises'] == bruis) & (mushroomdata['classes'] == 'e')].index)  # 各青肿可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Bruises（青肿）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Cap-Color（基于青肿的可食用和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('no(无)', 'bruises（青肿）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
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
ax.set_xticklabels(('none', 'foul', 'fishy', 'spicy', 'almond', 'anise', 'pungent', 'creosote', 'musty'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  6、gill-attachment（鳃-附属）: attached=a（附属的）,descending=d（下降）,free=f（自由）,notched=n（凹口/缺口）    (descending和free和notched同一个属性)
gill_attachments = mushroomdata['gill-attachment'].value_counts() #计算各种蘑菇鳃的数量
m_height = gill_attachments.values.tolist()
gill_attachments.axes
gill_attachment_labels = gill_attachments.axes[0].tolist()
print(m_height)
print(gill_attachment_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)
width = 0.7
# 创建两个列表，分别为各种鳃有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for gill_attachment in gill_attachment_labels:
    size = len(mushroomdata[mushroomdata['gill-attachment'] == gill_attachment].index)  # 各种鳃蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['gill-attachment'] == gill_attachment) & (mushroomdata['classes'] == 'e')].index)  # 各种鳃可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Gill-Attachment（鳃-附属）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Gill-Attachment（基于鳃-附属的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('free(自由)', 'attached（附属的）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  7、gill-spacing（鳃-空隙）: close=c（紧密）,crowded=w（拥挤）,distant=d（疏远）    （close和crowded同一个属性)
gill_spacings = mushroomdata['gill-spacing'].value_counts() #计算各种蘑菇鳃-空隙的数量
m_height = gill_spacings.values.tolist()
gill_spacings.axes
gill_spacing_labels = gill_spacings.axes[0].tolist()
print(m_height)
print(gill_spacing_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)
width = 0.7
# 创建两个列表，分别为各鳃-空隙有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for gill_spacing in gill_spacing_labels:
    size = len(mushroomdata[mushroomdata['gill-spacing'] == gill_spacing].index)  # 各鳃-空隙蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['gill-spacing'] == gill_spacing) & (mushroomdata['classes'] == 'e')].index)  # 各鳃-空隙可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Gill-Spacing（鳃-空隙）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Gill-Spacing（基于鳃-空隙的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('close（紧密的）', 'crowded（疏远的）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  8、gill-size（鳃-大小）: broad=b（宽阔的）,narrow=n（狭窄的）
gill_sizes = mushroomdata['gill-size'].value_counts() #计算各种蘑菇鳃-大小的数量
m_height = gill_sizes.values.tolist()
gill_sizes.axes
gill_size_labels = gill_sizes.axes[0].tolist()
print(m_height)
print(gill_size_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)
width = 0.7
# 创建两个列表，分别为各鳃-大小有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for gill_size in gill_size_labels:
    size = len(mushroomdata[mushroomdata['gill-size'] == gill_size].index)  # 各鳃-大小蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['gill-size'] == gill_size) & (mushroomdata['classes'] == 'e')].index)  # 各鳃-大小可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Gill-Size（鳃-大小）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Gill-Size（基于鳃-大小的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('close（紧密的）', 'crowded（疏远的）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  9、gill-color（鳃-颜色）: black=k（黑色）,brown=n（褐色/棕色）,buff=b（浅黄色）,chocolate=h（巧克力色）,gray=g（灰色）, green=r（绿色）,orange=o（橙色）,pink=p（粉红色）,purple=u（紫色）,red=e（红色）, white=w（白色）,yellow=y（黄色）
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

#  10、stalk-shape（茎杆-形状）: enlarging=e（尖端扩大）,tapering=t（尖端细）
stalk_shapes = mushroomdata['stalk-shape'].value_counts() #计算各种蘑菇茎杆-形状的数量
m_height = stalk_shapes.values.tolist()
stalk_shapes.axes
stalk_shape_labels = stalk_shapes.axes[0].tolist()
print(m_height)
print(stalk_shape_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)
width = 0.7
# 创建两个列表，分别为各茎杆-形状有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for stalk_shape in stalk_shape_labels:
    size = len(mushroomdata[mushroomdata['stalk-shape'] == stalk_shape].index)  # 各茎杆-形状蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['stalk-shape'] == stalk_shape) & (mushroomdata['classes'] == 'e')].index)  # 各茎杆-形状可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Stalk-Shape（茎杆-形状）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Stalk-Shape（基于茎杆-形状的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('enlarging（尖端粗）', 'tapering（尖端细）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

# 11、 stalk-root（茎杆-根）: bulbous=b（球根状）, club=c（棍棒状）, cup=u杯子状, equal=e（分布均匀）, rhizomorphs=z（根状菌索）, rooted=r（根深蒂固）, missing=?（遗漏的）
stalk_roots = mushroomdata['stalk-root'].value_counts() #计算各种蘑菇茎杆-根的数量
m_height = stalk_roots.values.tolist()
stalk_roots.axes
stalk_root_labels = stalk_roots.axes[0].tolist()
print(m_height)
print(stalk_root_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(5)
width = 0.7
# 创建两个列表，分别为各茎杆-根有毒蘑菇的数量和可食用蘑菇的数量
poisonous_cc = []
edible_cc = []

for stalk_root in stalk_root_labels:
    size = len(mushroomdata[mushroomdata['stalk-root'] == stalk_root].index)  # 各茎杆-根蘑菇总数
    edibles = len(mushroomdata[(mushroomdata['stalk-root'] == stalk_root) & (mushroomdata['classes'] == 'e')].index)  # 各茎杆-根可食用蘑菇的数量
    edible_cc.append(edibles)
    poisonous_cc.append(size - edibles)
print(edible_cc)
print(poisonous_cc)

width = 0.4
fig, ax = plt.subplots(figsize=(14, 8))
edible_bars = ax.bar(ind, edible_cc, width, color='#FFB90F')  # 画可食用蘑菇的bars
# 有毒蘑菇在可食用蘑菇右侧移动width个单位
poison_bars = ax.bar(ind + width, poisonous_cc, width, color='#4A708B')

ax.set_xlabel("Stalk-Root（茎杆-根）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Edible and Poisonous Mushrooms Based on Stalk-Root（基于茎杆-根的无毒和有毒蘑菇）', fontsize=22)
ax.set_xticks(ind + width / 2)
ax.set_xticklabels(('bulbous（球根状）', 'missing（遗漏的）', 'equal（分布均匀）', 'club（棍棒状）', 'rooted（根深蒂固）'), fontsize=12)
ax.legend((edible_bars, poison_bars), ('edible（可食用）', 'poisonous（有毒）'), fontsize=17)
autolabel(edible_bars, 10)
autolabel(poison_bars, 10)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()