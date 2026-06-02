import TrainTestMushroomData
from sklearn.metrics import classification_report
# 导入网格搜索工具
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.model_selection import KFold
from sklearn.tree import DecisionTreeClassifier
# 导入绘图模块
from matplotlib import pyplot as plt
from sklearn import metrics
import seaborn as sns
import pandas as pd
import numpy as np

# 忽略警告
import warnings
warnings.filterwarnings('ignore')

# 划分训练集和测试集（onehot编码）
#train_X, test_X, train_y, test_y = TrainTestMushroomData.train_test_ohe()

# 划分训练集和测试集（label编码）
train_X, test_X, train_y, test_y = TrainTestMushroomData.train_test_le()
# 决策树模型一：使用默认参数配置
# 初始化决策树分类器
print('训练决策树模型')
dtc = DecisionTreeClassifier()
dtc.fit(train_X, train_y)
print('决策树模型评估报告如下：')
# 查看10折交叉验证的预测准确率
scores = cross_val_score(dtc, train_X, train_y, cv=10)
print("10折交叉验证的预测准确率:", scores)
# 用默认配置训练好的模型对测试数据进行预测
dtc_y_predict = dtc.predict(test_X)

print("默认配置决策树模型的预测准确率：", dtc.score(test_X, test_y))
print(classification_report(test_y, dtc_y_predict, target_names=['edible', 'poisonous']))

# 决策树模型二：最佳模型
# 设置网格搜索的超参数组合范围
params_dtc = {
    'max_depth': range(5, 15),  # 决策树的最大深度
    'criterion': ['gini', 'entropy']  # 划分节点的评估标准：基尼系数或信息熵增益
}
print('训练网格搜索决策树模型')
# 初始化决策树分类器
dtc = DecisionTreeClassifier()
# 设置10折交叉验证
kf = KFold(n_splits=10, shuffle=False)
# 定义网格搜索中使用的模型和参数
grid_search_dtc = GridSearchCV(dtc, params_dtc, cv=kf)
# 使用网格搜索模型拟合数据
grid_search_dtc.fit(train_X, train_y)
# 对测试数据进行预测
grid_dtc_y_predict = grid_search_dtc.predict(test_X)
# 性能评估
print('决策树模型评估报告如下：')
print("最佳决策树模型的预测准确率：", grid_search_dtc.score(test_X, test_y))
print(classification_report(test_y, grid_dtc_y_predict, target_names=['edible', 'poisonous']))
print('超参数配置情况：', grid_search_dtc.best_params_)


# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
# 绘制混淆矩阵图
cnf_matrix = metrics.confusion_matrix(test_y, dtc_y_predict)
plt.figure(figsize=(10, 8))
p = sns.heatmap(pd.DataFrame(cnf_matrix), annot=True, cmap="YlGnBu", fmt='g')
plt.title('决策树预测结果混淆矩阵', y=1.1)
plt.ylabel('真实结果')
plt.xlabel('预测结果')
plt.show()

# 绘制预测准确率的变换趋势图（max_depth）

test_scores = []
train_scores = []

for i in range(5, 15):
    dtc = DecisionTreeClassifier(criterion='gini', max_depth=i)
    dtc.fit(train_X, train_y)

    train_scores.append(dtc.score(train_X, train_y))
    test_scores.append(dtc.score(test_X, test_y))

# 绘图查看随K值的变化，模型的预测准确率的变化
plt.figure(figsize=(12, 5))
plt.xlabel('max_depth（最大深度）')
plt.ylabel('准确率')
p = sns.lineplot(range(5, 15), train_scores, marker='*', label='训练集')
p = sns.lineplot(range(5, 15), test_scores, marker='o', label='测试集')
plt.show()

