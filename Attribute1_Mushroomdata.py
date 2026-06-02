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

#  2、Cap-Surface（菌盖-表面）：fibrous=f（纤维状的）,grooves=g（凹槽）,scaly=y（有鳞的）,smooth=s（光滑的）
cap_surfaces = mushroomdata['cap-surface'].value_counts()
m_height = cap_surfaces.values.tolist()
cap_surfaces.axes
cap_surface_labels = cap_surfaces.axes[0].tolist()
print(m_height)
print(cap_surface_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(4)    #因为该特征属性有4个，所以设置4个颜色
width = 0.5         #设置bar的宽度

colors = ['#008000', '#0000FF', '#000000', '#FFC0CB']          #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))                   #设置画布大小
cap_surfaces_bars = ax.bar(ind, m_height, width, color=colors)       #设置bar的具体参数

#  设置横纵坐标轴和标题
ax.set_xlabel("Cap-Surface（菌盖-表面）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Cap-Surface Number（蘑菇菌盖-表面的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('scaly（有鳞的）', 'smooth（光滑的）', 'fibrous（纤维状的）', 'grooves（凹槽的）'), fontsize=12)
autolabel(cap_surfaces_bars)      #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  3、Cap-Color（菌盖颜色）：brown=n（褐色/棕色）,buff=b（浅黄色）,cinnamon=c（肉桂色）,gray=g（灰色）,green=r（绿色）,pink=p（粉红色）,purple=u（紫色）,red=e（红色）,white=w（白色）,yellow=y(黄色）
cap_colors = mushroomdata['cap-color'].value_counts()
m_height = cap_colors.values.tolist()
cap_colors.axes
cap_color_labels = cap_colors.axes[0].tolist()
print(m_height)
print(cap_color_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(10)       #因为该特征属性有10个，所以设置10个颜色
width = 0.5               #设置bar的宽度

colors = ['#A52A2A', '#808080', '#FF0000', '#FFFF00', '#F5F5F5', '#0000FF', '#FFC0CB', '#D22D1E', '#C000C5', '#008000']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))                 #设置画布大小
cap_colors_bars = ax.bar(ind, m_height, width, color=colors)      #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Cap Color（菌盖-颜色）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Cap Color Number（蘑菇菌盖-颜色的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('brown', 'gray', 'red', 'yellow', 'white', 'buff', 'pink', 'cinnamon', 'purple', 'green'), fontsize=12)
autolabel(cap_colors_bars)
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  4、Bruises（青肿）：bruises=t（青肿）,no=f（无）
bruise = mushroomdata['bruises'].value_counts()
m_height = bruise.values.tolist()
bruise.axes
contusion_labels = bruise.axes[0].tolist()
print(m_height)
print(contusion_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)    #因为该特征属性有2个，所以设置2个颜色
width = 0.5         #设置bar的宽度

colors = ['#008000', '#0000FF']          #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))                   #设置画布大小
Bruise_bars = ax.bar(ind, m_height, width, color=colors)       #设置bar的具体参数

#  设置横纵坐标轴和标题
ax.set_xlabel("Bruises（青肿）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Bruises Number蘑菇青肿的数量', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('no（无）', 'bruises（青肿）'), fontsize=12)
autolabel(Bruise_bars)      #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  5、Odor（气味）: almond=a（杏仁味）,anise=l（茴香味）,creosote=c（杂酚油味）,fishy=y（鱼腥味）,foul=f（臭味）, musty=m（霉味）,none=n（无味）,pungent=p（刺鼻味）,spicy=s（辣味）
odors = mushroomdata['odor'].value_counts()
m_height = odors.values.tolist()
odors.axes
smell_labels = odors.axes[0].tolist()
print(m_height)
print(smell_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(9)         #因为该特征属性有9个，所以设置9个颜色
width = 0.5                #设置bar的宽度

colors = ['#DEB887', '#778899', '#DC143C', '#FFFF00', '#f8f8ff', '#F0DC82', '#FF69B4', '#D22D1E', '#008000']  #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
odors_bars = ax.bar(ind, m_height, width, color=colors)               #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Odor（气味）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Odor Number（蘑菇气味的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('none', 'foul', 'fishy', 'spicy', 'almond', 'anise', 'pungent', 'creosote', 'musty'), fontsize=12)
autolabel(odors_bars)       #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  6、gill-attachment（鳃-附属）: attached=a（附属的）,descending=d（下降）,free=f（自由）,notched=n（凹口/缺口）    (descending和free和notched同一个属性)
gill_attachments = mushroomdata['gill-attachment'].value_counts()
m_height = gill_attachments.values.tolist()
gill_attachments.axes
gill_attachment_labels = gill_attachments.axes[0].tolist()
print(m_height)
print(gill_attachment_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)         #因为该特征属性有2个，所以设置2个颜色
width = 0.5                #设置bar的宽度

colors = ['#DEB887', '#778899']  #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
gill_attachments_bars = ax.bar(ind, m_height, width, color=colors)               #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Gill-Attachment（鳃-附属）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Gill-Attachment Number（蘑菇鳃-附属的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('free(自由)', 'attached（附属的）'), fontsize=12)
autolabel(gill_attachments_bars)       #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  7、gill-spacing（鳃-空隙）: close=c（紧密）,crowded=w（拥挤）,distant=d（疏远）    （close和crowded同一个属性)
gill_spacings = mushroomdata['gill-spacing'].value_counts()
m_height = gill_spacings.values.tolist()
gill_spacings.axes
gill_spacing_labels = gill_spacings.axes[0].tolist()
print(m_height)
print(gill_spacing_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)         #因为该特征属性有2个，所以设置2个颜色
width = 0.5                #设置bar的宽度

colors = ['#0000FF', '#008000']  #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
gill_spacings_bars = ax.bar(ind, m_height, width, color=colors)               #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Gill-Spacing（鳃-空隙）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Gill-Spacing Number（蘑菇鳃-空隙的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('close（紧密的）', 'crowded（疏远的）'), fontsize=12)
autolabel(gill_spacings_bars)       #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  8、gill-size（鳃-大小）: broad=b（宽阔的）,narrow=n（狭窄的）
gill_sizes = mushroomdata['gill-size'].value_counts()
m_height = gill_sizes.values.tolist()
gill_sizes.axes
gill_size_labels = gill_sizes.axes[0].tolist()
print(m_height)
print(gill_size_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)         #因为该特征属性有2个，所以设置2个颜色
width = 0.5                #设置bar的宽度

colors = ['#8B0000', '#808000']  #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
gill_sizes_bars = ax.bar(ind, m_height, width, color=colors)               #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Gill-Size（鳃-大小）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Gill-Size Number（蘑菇鳃-大小的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('broad（宽阔的）', 'narrow（狭窄的）'), fontsize=12)
autolabel(gill_sizes_bars)       #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  9、gill-color（鳃-颜色）: black=k（黑色）,brown=n（褐色/棕色）,buff=b（浅黄色）,chocolate=h（巧克力色）,gray=g（灰色）, green=r（绿色）,orange=o（橙色）,pink=p（粉红色）,purple=u（紫色）,red=e（红色）, white=w（白色）,yellow=y（黄色）
gill_colors = mushroomdata['gill-color'].value_counts()
m_height = gill_colors.values.tolist()
gill_colors.axes
gill_color_labels = gill_colors.axes[0].tolist()
print(m_height)
print(gill_color_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(12)      #因为该特征属性有12个，所以设置12个颜色
width = 0.5                #设置bar的宽度

colors = ['#DEB887', '#FFC0CB', '#FFFFFF', '#A52A2A', '#808080', '#D2691E', '#800080', '#000000', '#FF0000', '#FFFF00', '#FFA500', '#008000']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
gill_colors_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Gill-Color（鳃-颜色）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Gill-Color Number（蘑菇鳃-颜色的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('buff', 'pink', 'white', 'brown', 'gray', 'chocolate', 'purple', 'black', 'red', 'yellow', 'orange', 'green'),fontsize=12)
autolabel(gill_colors_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

#  10、stalk-shape（茎杆-形状）: enlarging=e（尖端扩大）,tapering=t（尖端细）
stalk_shapes = mushroomdata['stalk-shape'].value_counts()
m_height = stalk_shapes.values.tolist()
stalk_shapes.axes
stalk_shape_labels = stalk_shapes.axes[0].tolist()
print(m_height)
print(stalk_shape_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(2)      #因为该特征属性有2个，所以设置2个颜色
width = 0.5                #设置bar的宽度

colors = ['#8FBC8F', '#2E8B57']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
stalk_shapes_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Stalk-Shape（茎杆-形状）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Stalk-Shape Number（蘑菇茎杆-形状的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('tapering（尖端细）', 'enlarging（尖端粗）'), fontsize=12)
autolabel(stalk_shapes_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()

# 11、 stalk-root（茎杆-根）: bulbous=b（球根状）, club=c（棍棒状）, cup=u（杯子状）, equal=e（分布均匀）, rhizomorphs=z（根状菌索）, rooted=r（根深蒂固）, missing=?（遗漏的）
stalk_roots = mushroomdata['stalk-root'].value_counts()
m_height = stalk_roots.values.tolist()
stalk_roots.axes
stalk_root_labels = stalk_roots.axes[0].tolist()
print(m_height)
print(stalk_root_labels)
def autolabel(rects, fontsize=14):
    for rect in rects:
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, 1*height, '%d' % int(height), ha='center', va='bottom', fontsize=fontsize)

ind = np.arange(5)      #因为该特征属性有5个，所以设置5个颜色
width = 0.5                #设置bar的宽度

colors = ['#FFA500', '#2E8B57', '#800080', '#FFFF00', '#ADD8E6']    #设置颜色
fig, ax = plt.subplots(figsize=(10, 7))     #设置画布大小
stalk_shapes_bars = ax.bar(ind, m_height, width, color=colors)                   #设置bar的具体参数
#  设置横纵坐标轴和标题
ax.set_xlabel("Stalk-Root（茎杆-根）", fontsize=20)
ax.set_ylabel('Number（数量）', fontsize=20)
ax.set_title('Mushroom Stalk-Root Number（蘑菇茎杆-根的数量）', fontsize=22)
ax.set_xticks(ind)
ax.set_xticklabels(('bulbous（球根状）', 'missing（遗漏的）', 'equal（分布均匀）', 'club（棍棒状）', 'rooted（根深蒂固）'), fontsize=12)
autolabel(stalk_shapes_bars)        #利用上面的函数，在每个bar上面显示具体的数值
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()
