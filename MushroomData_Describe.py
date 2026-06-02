
'''
查看蘑菇数据的基本类型内容
查看蘑菇数据集的数据所有列的数据类型
'''
import pandas as pd
import numpy as np
from sklearn.datasets import load_wine
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns



# 打开毒蘑菇数据
mushroomdata = pd.read_csv('../data/mushroom.csv', header=None)
columns = ["classes", "cap-shape", "cap-surface", "cap-color", "bruises", "odor", "gill-attachment",
     "gill-spacing", "gill-size", "gill-color", "stalk-shape", "stalk-root", "stalk-surface-above-ring",
     "stalk-surface-below-ring", "stalk-color-above-ring", "stalk-color-below-ring", "veil-type", "veil-color",
     "ring-number", "ring-type", "spore-print-color", "population", "habitat"]
mushroomdata.columns = columns
mushroomdata_describe =mushroomdata.describe()
mushroomdata_dtypes = mushroomdata.dtypes
# 查看数据的基本类型内容
print("查看数据的基本类型内容", "\n", mushroomdata_describe)
#  查看数据中所有数据列数据类型
print("查看数据中所有数据列数据类型 ", "\n", mushroomdata_dtypes)