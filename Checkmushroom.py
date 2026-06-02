"""
查看原始数据
"""
import pandas as pd
import numpy as np
from sklearn.datasets import load_wine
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

# 查看毒蘑菇相关数据
print("查看蘑菇数据集的前五行数据:", "\n", mushroomdata.head(5))
print("查看全部数据:", "\n", mushroomdata.head)
print("统计有多少组数据，有多少列:", mushroomdata.shape)
print("统计可食用和有毒蘑菇数量:", "\n", mushroomdata["classes"].value_counts())
print("查看蘑菇数据集的数据字段:","\n", mushroomdata.columns.values)
print("查看数据的缺失值:", "\n", mushroomdata.isnull().sum())
