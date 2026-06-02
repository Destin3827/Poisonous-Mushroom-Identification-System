import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler   #数据标准化
from sourcecode.Checkmushroom import mushroomdata
#分离特征和目标标签
#X = mushroomdata.iloc[:, 1:22]  # 特征
#y = mushroomdata.iloc[:, 0]  # 标签
# 归一化（Normalization）,标准化（Standardization）
#scaler = StandardScaler()
#X = scaler.fit_transform(X)
#print(X)

#以max-min作为基数进行数据的归一化处理
df=pd.DataFrame(np.random.randint(1,100,(6,2)))
df_norm=(df-df.min())/(df.max()-df.min())
print(df_norm)
#Z-score标准化处理:数据x-均值/标准差
df=pd.DataFrame(np.random.randint(1,100,(6,2)))
df_norm=(df-df.mean())/(df.std())
print(df_norm)