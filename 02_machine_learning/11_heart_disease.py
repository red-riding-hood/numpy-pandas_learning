import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# 1. 读取数据
data = pd.read_csv("02_machine_learning/data/heart_disease.csv")

# 2. 数据预处理
data.dropna(inplace=True) # 删除缺失值

# 3. 提取特征和标签
x = data.drop('是否患有心脏病', axis=1) # 自变量（抛去target列作为输入）
y = data['是否患有心脏病'] # 因变量

# 4.划分训练集和测试集
train_x, test_x, train_y, test_y = train_test_split(x, y, test_size=0.2, random_state=42)
print(train_x.shape,test_x.shape)

# 5. 特征工程
numerical_features = ['年龄', '静息血压', '胆固醇', '最大心率', '运动后的ST下降']
categorical_features = ['胸痛类型', '静息心电图结果', '峰值ST段的斜率', '主血管数量', '地中海贫血']
binary_features = ['性别', '空腹血糖', '运动性心绞痛']
# 将特征变成可以训练模型的格式
ct= ColumnTransformer([
    ("num",StandardScaler(),numerical_features),
    ("cate",OneHotEncoder(drop="first"),categorical_features),
    ("bin","passthrough",binary_features),
])
# fit
train_x = ct.fit_transform(train_x)
test_x = ct.transform(test_x)

# 6.定义模型
model = LogisticRegression(
    solver = "lbfgs",
    C = 1.0,
    max_iter = 1000,
)
model.fit(train_x,train_y)

print("测试集准确率：",model.score(test_x,test_y))