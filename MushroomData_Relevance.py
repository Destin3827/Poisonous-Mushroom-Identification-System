import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import seaborn as sns
# 导入数据预处理的模块
from MushroomData_ReplaceValue import data_pre
from MushroomEncoder import label_encoder
file = '../data/mushroom.csv'
# 得到预处理后的数据集
df = data_pre(file)
# 对数据集进行编码转换为数字类型
df = label_encoder(df)
# 去除第一列，只留下特征变量
df.drop('classes', axis=1, inplace=True)
# 去除'veil-type'（菌目-类型）列，因为这一列只有一个类别
df.drop('veil-type', axis=1, inplace=True)

# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif']=['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus']=False  # 用来正常显示负号

# 绘制特征变量间的相关系数热图
plt.figure(figsize=(24, 20))
p = sns.heatmap(df.corr(), annot=False, cmap='RdYlGn')
plt.title("特征变量的相关性", size=25)
plt.show()

