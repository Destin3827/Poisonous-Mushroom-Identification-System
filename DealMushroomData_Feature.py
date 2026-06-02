"""
特征转换
"""
import pandas as pd
from sklearn.preprocessing import LabelEncoder  # 类型编码
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns

# 忽略警告
# import warnings
# warnings.filterwarnings('ignore')

# 打开毒蘑菇数据
mushroomdata = pd.read_csv('../data/mushroom.csv', header=None)

mushroomdata.shape
# 查看数据字段
columns = ["classes", "cap-shape", "cap-surface", "cap-color", "bruises", "odor", "gill-attachment",
           "gill-spacing", "gill-size", "gill-color", "stalk-shape", "stalk-root", "stalk-surface-above-ring",
           "stalk-surface-below-ring", "stalk-color-above-ring", "stalk-color-below-ring", "veil-type", "veil-color",
           "ring-number", "ring-type", "spore-print-color", "population", "habitat"]
mushroomdata.columns = columns
labelencoder = LabelEncoder()
#转换前所有数据
print(mushroomdata.head(5))
for col in mushroomdata.columns:
    mushroomdata[col] = labelencoder.fit_transform(mushroomdata[col])
# 转换后所有数据
print(mushroomdata.head(5))
# 查看部分属性的转换结果
print("查看stalk-color-above-ring（茎杆-颜色-上环）的转换结果", "\n", mushroomdata["stalk-color-above-ring"].unique())
#print("查看cap-color（菌盖-颜色）的转换结果", "\n", mushroomdata[ "cap-color"].unique())
#print("查看stalk-shape的转换结果", "\n", mushroomdata[ "stalk-shape"].unique())
#print("查看stalk-root的转换结果", "\n", mushroomdata[ "stalk-root"].unique())
#print("查看stalk-surface-above-ring的转换结果", "\n", mushroomdata[ "stalk-surface-above-ring"].unique())
#查看classes两种类型的取值情况
print("查看classes两种类型的取值情况", "\n", mushroomdata.groupby ( "classes" ).size())
#  数据分布
#查看部分属性转换编码后的数据分布情况
print(mushroomdata[ "stalk-color-above-ring" ].value_counts())
