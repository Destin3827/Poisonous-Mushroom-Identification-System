from MushroomData_ReplaceValue import data_pre
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OneHotEncoder
import pandas as pd
import numpy as np

file_path = '../data/mushroom.csv'
mushroomdata_pre = data_pre(file=file_path)

def one_hot_encoder(df_pre):
    data = df_pre.copy()
    # 将蘑菇数据集进行one-hot编码
    mush_one_hot_encoded = pd.get_dummies(data, drop_first=True)#特征提取，删除第一列
    mush_one_hot_encoded.rename({"classes_p": "classes"}, axis=1, inplace=True)
    return mush_one_hot_encoded

def label_encoder(df_pre):
    data = df_pre.copy()
    # 将蘑菇数据集进行label编码
    le = LabelEncoder()
    mush_label_encoded = data.apply(le.fit_transform)#特征转换
    return mush_label_encoded

if __name__ == '__main__':
    data_one_hot_encoded = one_hot_encoder(mushroomdata_pre)
    print(data_one_hot_encoded.head(5))
    data_label_encoded = label_encoder(mushroomdata_pre)
    print(data_label_encoded.head(5))


