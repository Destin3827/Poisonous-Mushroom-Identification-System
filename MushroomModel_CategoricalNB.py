import TrainTestMushroomData
# 导入sklearn的评估报告模块
from sklearn.metrics import classification_report
# 导入交叉检验工具
from sklearn.model_selection import cross_val_score
# 导入网格搜索工具
from sklearn.model_selection import GridSearchCV
from sklearn.model_selection import KFold
from sklearn.naive_bayes import CategoricalNB
# 导入绘图模块
from matplotlib import pyplot as plt
from sklearn import metrics
import seaborn as sns
import pandas as pd
from sklearn.metrics import roc_curve, auc
# 忽略警告
import warnings
warnings.filterwarnings('ignore')
# 划分训练集和测试集（one-hot编码）
#train_X, test_X, train_y, test_y = TrainTestMushroomData.train_test_ohe()

# 划分训练集和测试集（label编码）
train_X, test_X, train_y, test_y = TrainTestMushroomData.train_test_le()

# 朴素贝叶斯模型一：使用默认参数配置
# 初始化朴素贝叶斯分类器
print('训练默认配置朴素贝叶斯模型')
cnb = CategoricalNB()
cnb.fit(train_X, train_y)
scores = cross_val_score(cnb, train_X, train_y, cv=10)
print('朴素贝叶斯模型评估报告如下：')
# 查看10折交叉验证的预测准确率
print("10折交叉验证的预测准确率:", scores)
# 用默认配置训练好的模型对测试数据进行预测
cnb_y_predict = cnb.predict(test_X)

print("默认配置朴素贝叶斯模型的预测准确率：", cnb.score(test_X, test_y))
print(classification_report(test_y, cnb_y_predict, target_names=['edible', 'poisonous']))

# 朴素贝叶斯模型二：最佳模型
# 设置网格搜索的超参数组合范围
params_cnb = {
    'alpha': [0.0001, 0.0005, 0.001, 0.005, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0],
    #'fit_prior': [True, False]  #先验概率，布尔型可选参数，默认为True
}
print('训练网格搜索朴素贝叶斯模型')
# 初始化朴素贝叶斯分类器
cnb = CategoricalNB()
# 设置10折交叉验证
kf = KFold(n_splits=10, shuffle=False)
# 定义网格搜索中使用的模型和参数
grid_search_cnb = GridSearchCV(cnb, params_cnb, cv=kf)
# 使用网格搜索模型拟合数据
grid_search_cnb.fit(train_X, train_y)
# 对测试数据进行预测
grid_cnb_y_predict = grid_search_cnb.predict(test_X)
# 性能评估
print('朴素贝叶斯模型评估报告如下：')
print("最佳朴素贝叶斯模型的预测准确率：", grid_search_cnb.score(test_X, test_y))
print(classification_report(test_y, grid_cnb_y_predict, target_names=['edible', 'poisonous']))
print('超参数配置情况：', grid_search_cnb.best_params_)

# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
# 绘制混淆矩阵图
cnf_matrix = metrics.confusion_matrix(test_y, cnb_y_predict)
plt.figure(figsize=(10, 8))
p = sns.heatmap(pd.DataFrame(cnf_matrix), annot=True, cmap="YlGnBu", fmt='g')
plt.title('贝叶斯预测结果混淆矩阵', y=1.1)
plt.ylabel('真实结果')
plt.xlabel('预测结果')
plt.show()

# 绘制预测准确率的变换趋势图（alpha）
test_scores = []
train_scores = []

for i in [0.0001, 0.0005, 0.001, 0.005, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0]:
    cnb = CategoricalNB(alpha=i)
    cnb.fit(train_X, train_y)

    train_scores.append(cnb.score(train_X, train_y))
    test_scores.append(cnb.score(test_X, test_y))

# 绘图查看随K值的变化，模型的预测准确率的变化
plt.figure(figsize=(12, 5))
plt.xlabel('alpha')
plt.ylabel('准确率')
p = sns.lineplot([0.0001, 0.0005, 0.001, 0.005, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0], train_scores, marker='*', label='训练集')
p = sns.lineplot([0.0001, 0.0005, 0.001, 0.005, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0], test_scores, marker='o', label='测试集')
plt.show()

