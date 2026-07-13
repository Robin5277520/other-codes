from IPython.core.pylabtools import figsize
from torch.utils.data import DataLoader, TensorDataset
import torch
import torch.nn as nn
import os
from torchvision import transforms
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error
import numpy as np
import smartclean as sc

device = torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')


# 这里在读取的同时，将其中的NA（也就是kaggle常用的表示空值的字符）转换为'NaN'，
# 这样get_dummies才能识别
df_train = pd.read_csv('datasets/train.csv')
df_test = pd.read_csv('datasets/test.csv')

print(f"训练集形状： {df_train.shape}")
print(f"测试集形状： {df_test.shape}")

# # 查看前几行
# df_train.head()
# # 查看数据基本信息（列名、非空数量、数据类型）
# df_train.info()
# # 查看数值列的统计描述
# df_train.describe()

# 下面这一步是查看训练集和测试集内的数据的缺失率，然后删除掉（或者其他处理）缺失值过高的列
# missing_train = df_train.isnull().sum()
# missing_train = missing_train[missing_train > 0].sort_values(ascending=False)
# missing_ratio_train = missing_train / len(df_train)
# missing_info_train = pd.DataFrame({'缺失数(训练集)': missing_train, '缺失比例(训练集)': missing_ratio_train})
# print(missing_info_train)
# missing_test = df_test.isnull().sum()
# missing_test = missing_test[missing_test > 0].sort_values(ascending=False)
# missing_ratio_test = missing_test / len(df_test)
# missing_info_test = pd.DataFrame({'缺失数(测试集)': missing_test, '缺失比例(测试集)': missing_ratio_test})
# print(missing_info_test)


# 查看是否有空缺值
# df_train.info()
# df_train.head()
# df_train.describe(include='all')

# # 先转换 NA -> NaN
# df = pd.read_csv('train.csv', na_values=['NA'])
#
# # 按列处理缺失
# df['Alley'].fillna('NoAlley', inplace=True)
# df['LotFrontage'] = df.groupby('Neighborhood')['LotFrontage'].transform(lambda x: x.fillna(x.median()))
# df['BsmtQual'].fillna('NoBsmt', inplace=True)
# df['BsmtFinSF1'].fillna(0, inplace=True)
# # ... 其他列类似
#
# # 最后才对类别列做 get_dummies
# cat_cols = ['Alley', 'BsmtQual', ...]  # 已填充好的类别列
# df = pd.get_dummies(df, columns=cat_cols)

# 以下是所有的列名
# Id,MSSubClass,MSZoning,LotFrontage,LotArea,Street,Alley,LotShape,LandContour,Utilities,LotConfig,LandSlope,Neighborhood,
# Condition1,Condition2,BldgType,HouseStyle,OverallQual,OverallCond,YearBuilt,YearRemodAdd,RoofStyle,RoofMatl,Exterior1st,
# Exterior2nd,MasVnrType,MasVnrArea,ExterQual,ExterCond,Foundation,BsmtQual,BsmtCond,BsmtExposure,BsmtFinType1,BsmtFinSF1,
# BsmtFinType2,BsmtFinSF2,BsmtUnfSF,TotalBsmtSF,Heating,HeatingQC,CentralAir,Electrical,1stFlrSF,2ndFlrSF,LowQualFinSF,
# GrLivArea,BsmtFullBath,BsmtHalfBath,FullBath,HalfBath,BedroomAbvGr,KitchenAbvGr,KitchenQual,TotRmsAbvGrd,Functional,
# Fireplaces,FireplaceQu,GarageType,GarageYrBlt,GarageFinish,GarageCars,GarageArea,GarageQual,GarageCond,PavedDrive,
# WoodDeckSF,OpenPorchSF,EnclosedPorch,3SsnPorch,ScreenPorch,PoolArea,PoolQC,Fence,MiscFeature,MiscVal,MoSold,YrSold,
# SaleType,SaleCondition,SalePrice

# 这里我们删除掉缺失率高于80%的列，分别是'PoolQC', 'MiscFeature', 'Alley', 'Fence'
high_missing_cols = ['PoolQC', 'MiscFeature', 'Alley', 'Fence']

train_clean = df_train.drop(columns=high_missing_cols)
test_clean = df_test.drop(columns=high_missing_cols)

# print(f"删除后的训练集形状： {train_clean.shape}")
# print(f"删除后的测试集形状： {test_clean.shape}")

# 训练集形状： (1460, 81)
# 测试集形状： (1459, 80)
# 删除后的训练集形状： (1460, 77)
# 删除后的测试集形状： (1459, 76)

# 处理数值型缺失列
num_missing_cols = ['LotFrontage', 'GarageYrBlt', 'MasVnrArea']

# 用中位数替代数值型列中的缺失值(已完成，注释掉)
# for col in num_missing_cols:
#     median_val_train = train_clean[col].median()
#     median_val_test = test_clean[col].median()
#     train_clean[col].fillna(median_val_train, inplace=True)
#     test_clean[col].fillna(median_val_test, inplace=True)
# print(f"剩余缺失列的数量：{train_clean[num_missing_cols].isnull().sum()}")

# 筛选出object类型且有缺失的列
# object_cols = train_clean.select_dtypes(include=['object']).columns
# cat_missing_cols = [col for col in object_cols if train_clean[col].isnull().any()]
# print("分类缺失列：", cat_missing_cols)
# for col in cat_missing_cols:
#     missing_cnt = train_clean[col].isnull().sum()
#     print(f"{col}: 缺失 {missing_cnt} 条")

# test_missing_cols = test_clean.columns[test_clean.isnull().any()].tolist()
# print("测试集缺失列：",test_missing_cols)
# for col in test_missing_cols:
#     print(f"{col}: 缺失{test_clean[col].isnull().sum()} 条")

# print(f"训练集总缺失数： {train_clean.isnull().sum().sum()}")

# num_cols_to_fill = ['LotFrontage', 'MasVnrArea', 'GarageYrBlt', 'GarageCars', 'GarageArea', 'BsmtFinSF1', 'BsmtFinSF2', 'BsmtUnfSF', 'TotalBsmtSF', 'BsmtFullBath', 'BsmtHalfBath']
# for col in num_cols_to_fill:
#     if col in test_clean.columns:
#         median_val = train_clean[col].median()
#         test_clean[col].fillna(median_val, inplace=True)
#
# cat_fixed = {
# 'MasVnrType': 'None',
#     'FireplaceQu': 'No Fireplace',
#     'GarageType': 'No Garage',
#     'GarageFinish': 'No Garage',
#     'GarageQual': 'No Garage',
#     'GarageCond': 'No Garage',
#     'BsmtQual': 'None',
#     'BsmtCond': 'None',
#     'BsmtExposure': 'None',
#     'BsmtFinType1': 'None',
#     'BsmtFinType2': 'None',
#     'Electrical': train_clean['Electrical'].mode()[0]
# }
#
# for col, val in cat_fixed.items():
#     if col in test_clean.columns:
#         test_clean[col].fillna(col, inplace=True)
#
# other_cat = ['MSZoning', 'Utilities', 'Exterior1st', 'Exterior2nd', 'KitchenQual', 'Functional', 'SaleType']
#
# for col in other_cat:
#     if col in test_clean.columns:
#         mode_val = train_clean[col].mode()[0]
#         test_clean[col].fillna(mode_val, inplace=True)
#
# print(f"测试集总缺失数：{test_clean.isnull().sum().sum()}")
# if test_clean.isnull().sum().sum() == 0:
#     print("所有缺失值处理完毕")
# else:
#     print("仍有缺失列")
#     print(test_clean.isnull().sum()[test_clean.isnull().sum() > 0])

# # 查看训练集当前缺失列
# train_missing = train_clean.isnull().sum()
# train_missing = train_missing[train_missing > 0]
# print("训练集当前缺失列：")
# print(train_missing)
#
# # 1. 数值列填充：用训练集各列中位数
# num_cols = train_clean.select_dtypes(include=['int64', 'float64']).columns
# train_clean[num_cols] = train_clean[num_cols].fillna(train_clean[num_cols].median())
#
# # 2. 分类列固定填充（与之前相同）
# cat_fixed = {
#     'MasVnrType': 'None',
#     'FireplaceQu': 'No Fireplace',
#     'GarageType': 'No Garage',
#     'GarageFinish': 'No Garage',
#     'GarageQual': 'No Garage',
#     'GarageCond': 'No Garage',
#     'BsmtQual': 'None',
#     'BsmtCond': 'None',
#     'BsmtExposure': 'None',
#     'BsmtFinType1': 'None',
#     'BsmtFinType2': 'None',
#     'Electrical': train_clean['Electrical'].mode()[0]
# }
# for col, val in cat_fixed.items():
#     if col in train_clean.columns and train_clean[col].isnull().any():
#         train_clean[col].fillna(val, inplace=True)
#
# # 3. 其他分类列（如果还有缺失）用众数填充
# other_cat = ['MSZoning', 'Utilities', 'Exterior1st', 'Exterior2nd', 'KitchenQual', 'Functional', 'SaleType']
# for col in other_cat:
#     if col in train_clean.columns and train_clean[col].isnull().any():
#         train_clean[col].fillna(train_clean[col].mode()[0], inplace=True)
#
# # 最终检查
# print(f"填充后训练集缺失总数: {train_clean.isnull().sum().sum()}")

# 其实可以使用dfsmartclean 库来一键清洗数据，它可以自动完成删除高缺失列、清理列名、修复数据类型、填充数据等工作

y = train_clean['SalePrice']
X = train_clean.drop('SalePrice', axis=1)

X_test = test_clean.copy()
#
# print(f"X shape: {X.shape}")
# print(f"y shape: {y.shape}")
# print(f"X_test shape: {X_test.shape}")
#
# plt.figure(figsize=(12, 5))
#
# plt.subplot(1,2,1)
# sns.histplot(y, kde=True)
# plt.title('SalePrice原始分布')
#
# plt.subplot(1,2,2)
# sns.histplot(np.log1p(y), kde=True)
# plt.title('SalePrice对数变换后分布')
#
# plt.show()


cat_cols = X.select_dtypes(include=['object']).columns.tolist()
X_encoded = pd.get_dummies(X, columns=cat_cols, dummy_na=False)
X_test_encoded = pd.get_dummies(X_test, columns=cat_cols, dummy_na=False)

y_log = np.log1p(y)

X_train, X_val, y_train, y_val = train_test_split(
    X_encoded, y_log, test_size=0.2, random_state=42
)


# 检查训练集和验证集中是否有NaN(已找到问题，已注释该部分)
# print("训练集中NaN总数:", X_train.isna().sum().sum())
# print("训练集中含有NaN的列:\n", X_train.columns[X_train.isna().any()].tolist())
#
# print("验证集中NaN总数:", X_val.isna().sum().sum())
# print("验证集中含有NaN的列:\n", X_val.columns[X_val.isna().any()].tolist())
#
# # 也检查一下全量训练集和测试集
# print("全量训练集中NaN总数:", X_encoded.isna().sum().sum())
# print("测试集中NaN总数:", X_test_encoded.isna().sum().sum())
# pd.get_dummies


# 指定这三列
problem_cols = ['LotFrontage', 'MasVnrArea', 'GarageYrBlt']

# 用训练集的中位数填充（只填充存在于 X_encoded 中的列）
for col in problem_cols:
    if col in X_encoded.columns:
        median_val = X_encoded[col].median()  # 训练集中位数
        X_encoded[col].fillna(median_val, inplace=True)
        if col in X_test_encoded.columns:
            X_test_encoded[col].fillna(median_val, inplace=True)

# 然后任何剩余的 NaN 用 0 填充（确保万无一失）
X_encoded = X_encoded.fillna(0)
X_test_encoded = X_test_encoded.fillna(0)

# 验证
print(f"处理后 X_encoded 中 NaN 总数: {X_encoded.isna().sum().sum()}")
print(f"处理后 X_test_encoded 中 NaN 总数: {X_test_encoded.isna().sum().sum()}")



ridge = Ridge(alpha=1.0)
ridge.fit(X_train, y_train)

y_val_pred = ridge.predict(X_val)

rmse = np.sqrt(mean_squared_error(y_val, y_val_pred))
print(f"验证集RMSE (log) : {rmse:.4f}")

ridge.fit(X_encoded, y_log)

y_test_pred_log = ridge.predict(X_test_encoded)

y_test_pred = np.expm1(y_test_pred_log)

submission = pd.DataFrame({
    'Id': df_test['Id'],  # 原始测试集中的 Id 列
    'SalePrice': y_test_pred
})
submission.to_csv('submission_ridge.csv', index=False)
print("提交文件已保存为 submission_ridge.csv")

