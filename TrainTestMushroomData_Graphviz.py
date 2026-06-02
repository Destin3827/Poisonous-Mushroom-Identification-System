from matplotlib import pyplot as plt
from sklearn.tree import DecisionTreeRegressor
from sklearn.tree import DecisionTreeClassifier
import graphviz
from sourcecode.MushroomModel_DTC import train_X, train_y, test_X, test_y

df = DecisionTreeRegressor(max_depth = 22)
df.fit(train_X,train_y)
print(round(df.score(train_X,train_y),2))  #训练集分数
print(round(df.score(test_X,test_y)),2)  #测试集分数

from sklearn.tree import plot_tree
plt.figure(figsize = (17,17))
plot_tree(df, filled = True)
plt.title("蘑菇中特征的决策树")
# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
plt.show()