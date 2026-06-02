"""
处理缺失值
因为在stalk-root中存在？缺失值，我们使用向前填充法来补充缺失值。
"""
import pandas as pd
import numpy as np


# 忽略警告
# import warnings
# warnings.filterwarnings('ignore')
from sourcecode.Checkmushroom import mushroomdata

def data_pre(file):
    # 打开毒蘑菇数据
    mushroomdata = pd.read_csv(file, header=None)
    # 添加表头
    columns = ["classes", "cap-shape", "cap-surface", "cap-color", "bruises", "odor", "gill-attachment",
               "gill-spacing", "gill-size", "gill-color", "stalk-shape", "stalk-root", "stalk-surface-above-ring",
               "stalk-surface-below-ring", "stalk-color-above-ring", "stalk-color-below-ring", "veil-type",
               "veil-color",
               "ring-number", "ring-type", "spore-print-color", "population", "habitat"]
    mushroomdata.columns = columns
    # 查看数据的行列数
    print(mushroomdata.shape)
    print('--' * 10)
    # 将毒蘑菇数据集中的'?'替换为np.nan
    mushroom_repl = mushroomdata.replace('?', np.nan)
    # 查看每一列中np.nan的数量
    print(mushroom_repl.isna().sum())
    print('--' * 10)
    # 填充数据集中的np.nan，方式为向前填充，即用前一个非缺失值去填充该缺失值
    frame = mushroom_repl.fillna(method='pad')

    print(mushroomdata.head)
    print(mushroomdata[ "classes" ].value_counts ())
    # 查看填充后每一列中np.nan的数量
    print(frame.isna().sum())
    print('--' * 10)
    # 查看填充后'stalk-root'的取值
    print(frame['stalk-root'].unique())
    return frame

if __name__ == '__main__':
    file = '../data/mushroom.csv'
    df = data_pre(file)
    # 去除veil-type，因为这一列只有一个类别
    df.drop(['veil-type'], axis=1, inplace=True)
    df.dropna(axis=0, inplace=True)
    df_pre = data_pre(file)
    print(df.isna().sum())

