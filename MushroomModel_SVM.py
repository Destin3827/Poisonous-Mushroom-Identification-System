import TrainTestMushroomData
# 导入sklearn的评估报告模块
from sklearn.metrics import classification_report
# 导入网格搜索工具
from sklearn.model_selection import GridSearchCV
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import KFold
from sklearn.svm import LinearSVC
from sklearn.svm import SVC
# 导入绘图模块
from matplotlib import pyplot as plt
from sklearn import metrics
import seaborn as sns
import pandas as pd

# 忽略警告
import warnings
warnings.filterwarnings('ignore')

# 划分训练集和测试集（one-hot编码）
# train_X, test_X, train_y, test_y = TrainTestMushroomData.train_test_ohe()

# 划分训练集和测试集（label编码）
train_X, test_X, train_y, test_y = TrainTestMushroomData.train_test_le()
# SVM模型一：线性svc分类器
# 初始化支持向量机分类器
print('训练LinearSVC模型')
lsvc = LinearSVC()
lsvc.fit(train_X, train_y)
print('支持向量机模型评估报告如下：')
# 查看10折交叉验证的预测准确率
scores = cross_val_score(lsvc, train_X, train_y, cv=10)
print("10折交叉验证的预测准确率:", scores)
# 用默认配置训练好的模型对测试数据进行预测
lsvc_y_predict = lsvc.predict(test_X)

print("LinearSVC模型的预测准确率：", lsvc.score(test_X, test_y))
print(classification_report(test_y, lsvc_y_predict, target_names=['edible', 'poisonous']))

# SVM模型二：支持向量机（核方法）
# 设置网格搜索的超参数组合范围
params_svc = {
    # 'C': 6,  # 正则化参数
    'gamma': [0.001, 0.002, 0.003, 0.004, 0.005, 0.006]  # 核函数参数
}
print('训练svc模型')
# 初始化支持向量机分类器
svc = SVC()
# 设置10折交叉验证
kf = KFold(n_splits=10, shuffle=False)
# 定义网格搜索中使用的模型和参数
grid_search_svc = GridSearchCV(svc, params_svc, cv=kf)
# 使用网格搜索模型拟合数据
grid_search_svc.fit(train_X, train_y)
# 对测试数据进行预测
grid_svc_y_predict = grid_search_svc.predict(test_X)
# 性能评估
print('支持向量机模型评估报告如下：')
print("svc模型的预测准确率：", grid_search_svc.score(test_X, test_y))
# 查看预测结果的评估报告
print(classification_report(test_y, grid_svc_y_predict, target_names=['edible', 'poisonous']))
# 查看网格搜索得到的最佳超参数
print('超参数配置情况：', grid_search_svc.best_params_)

# 解决绘图时的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
# 绘制混淆矩阵图
cnf_matrix = metrics.confusion_matrix(test_y, lsvc_y_predict)
plt.figure(figsize=(10, 8))
p = sns.heatmap(pd.DataFrame(cnf_matrix), annot=True, cmap="YlGnBu", fmt='g')
plt.title('SVM预测结果混淆矩阵', y=1.1)
plt.ylabel('真实结果')
plt.xlabel('预测结果')
plt.show()

# 绘制预测准确率的变换趋势图（gamma）

test_scores = []
train_scores = []

for i in [0.001, 0.002, 0.003, 0.004, 0.005, 0.006]:
    svc = SVC(C=7, gamma=i)
    svc.fit(train_X, train_y)

    train_scores.append(svc.score(train_X, train_y))
    test_scores.append(svc.score(test_X, test_y))

# 绘图查看随K值的变化，模型的预测准确率的变化
plt.figure(figsize=(12, 5))
plt.xlabel('gamma')
plt.ylabel('准确率')
p = sns.lineplot([0.001, 0.002, 0.003, 0.004, 0.005, 0.006], train_scores, marker='*', label='训练集')
p = sns.lineplot([0.001, 0.002, 0.003, 0.004, 0.005, 0.006], test_scores, marker='o', label='测试集')
plt.show()


