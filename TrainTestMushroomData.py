from MushroomData_ReplaceValue import data_pre

from MushroomEncoder import one_hot_encoder, label_encoder
from sklearn.model_selection import train_test_split
from matplotlib import pyplot as plt

def train_test_le():
    file = '../data/mushroom.csv'
    mushroomdata_pre = data_pre(file)
    data_encoded = label_encoder(mushroomdata_pre)
    X = data_encoded.drop('classes', axis=1)
    y = data_encoded['classes']
    train_X, test_X, train_y, test_y = train_test_split(X, y, test_size=0.3, random_state=4)
    return train_X, test_X, train_y, test_y

#def train_test_ohe():
    #file_path = '../data/mushroom.csv'
    #mushroomdata_pre = data_pre(file=file_path)
    #data_encoded = one_hot_encoder(mushroomdata_pre)
    #X = data_encoded.drop('classes', axis=1)
    #y = data_encoded['classes']
    #train_X, test_X, train_y, test_y = train_test_split(X, y, test_size=0.3, random_state=4)
    #return train_X, test_X, train_y, test_y
if __name__ == '__main__':
    train_X, test_X, train_y, test_y = train_test_le()

    fig = plt.figure(figsize=(10, 6))
    plt.bar([1, 1.5], [len(train_X), len(test_X)], width=0.4)
    plt.text(1, len(train_X) + 0.1, '%.0f' % len(train_X), ha='center', va='bottom', fontsize=15)
    plt.text(1.5, len(test_X) + 0.1, '%.0f' % len(test_X), ha='center', va='bottom', fontsize=15)
    plt.ylabel('数量')
    plt.xticks([1, 1.5], labels=['训练集', '测试集'])
    # 解决绘图时的中文显示问题
    plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
    plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号
    plt.show()
