# 1、由于手动进行数据清洗实在是有点麻烦，所以这里我使用smarkclean库进行
# 自动的数据清洗，但是出现了一点问题，我的smartclean、pandas、numpy之间的版本
# 不完全兼容，所以这里使用一下禁用异常值处理（handle_outliers=False）

# 2、好吧，我的sc.auto_clean里没有handle_outliers这个参数，不太清楚是为什么
# 不过我现在打算使用cleaner试一下

# 3、好吧，cleaner也失败了，不清楚为什么，ds也说不清楚，反正又使用回手动清理数据了

import pandas as pd
import numpy as np

# 1. 加载原始数据
train = pd.read_csv('datasets/train.csv')
test = pd.read_csv('datasets/test.csv')

# 保留ID列，以备后续提交
train_id = train['Id']
test_id = test['Id']

# 删除ID列，因为它不是特征
train = train.drop('Id', axis=1)
test = test.drop('Id', axis=1)

# 2. 处理缺失值
# 2a. 先删除缺失率超过80%的列（与目标一致）
missing_ratio_train = train.isnull().mean()
cols_to_drop = missing_ratio_train[missing_ratio_train > 0.8].index.tolist()
print(f"将要删除的列: {cols_to_drop}")

train = train.drop(columns=cols_to_drop)
test = test.drop(columns=cols_to_drop)

# 2b. 检查剩余的缺失值
print("\n训练集剩余缺失列及缺失数:")
print(train.isnull().sum()[train.isnull().sum() > 0])
print("\n测试集剩余缺失列及缺失数:")
print(test.isnull().sum()[test.isnull().sum() > 0])

# 3. 填充缺失值
# 3a. 对于数值列，用中位数填充
num_cols = train.select_dtypes(include=['int64', 'float64']).columns
for col in num_cols:
    if train[col].isnull().any():
        median_val = train[col].median()
        train[col].fillna(median_val, inplace=True)
    if col in test.columns and test[col].isnull().any():
        median_val = train[col].median()  # 重要：用训练集的中位数填充测试集
        test[col].fillna(median_val, inplace=True)

# 3b. 对于分类列，用众数填充
cat_cols = train.select_dtypes(include=['object']).columns
for col in cat_cols:
    if train[col].isnull().any():
        mode_val = train[col].mode()[0]
        train[col].fillna(mode_val, inplace=True)
    if col in test.columns and test[col].isnull().any():
        mode_val = train[col].mode()[0]  # 重要：用训练集的众数填充测试集
        test[col].fillna(mode_val, inplace=True)

# 4. 确认没有缺失值了
print(f"\n清洗后训练集总缺失数: {train.isnull().sum().sum()}")
print(f"清洗后测试集总缺失数: {test.isnull().sum().sum()}")

# 5. One-Hot编码分类变量
# 先记录一下数值列，稍后合并
train_num = train.select_dtypes(include=['int64', 'float64'])

# 对分类列进行独热编码
train_cat = pd.get_dummies(train.select_dtypes(include=['object']))
test_cat = pd.get_dummies(test.select_dtypes(include=['object']))

# 合并数值列和编码后的分类列
train_processed = pd.concat([train_num, train_cat], axis=1)
test_processed = pd.concat([test.select_dtypes(include=['int64', 'float64']), test_cat], axis=1)

# 重要：对齐训练集和测试集的列
# 找出测试集有但训练集没有的列，以及训练集有但测试集没有的列
missing_in_test = set(train_processed.columns) - set(test_processed.columns)
missing_in_train = set(test_processed.columns) - set(train_processed.columns)

# 为测试集补上缺失的列，并填充0
for col in missing_in_test:
    test_processed[col] = 0

# 为训练集补上测试集有而训练集没有的列（可能测试集中有训练时未见过的新类别）
# 这种情况极少发生，但为了一致性，也填充0
for col in missing_in_train:
    train_processed[col] = 0

# 确保列的顺序一致
test_processed = test_processed[train_processed.columns]

print(f"\n最终训练集特征形状: {train_processed.shape}")
print(f"最终测试集特征形状: {test_processed.shape}")



from sklearn.linear_model import Ridge
from sklearn.model_selection import cross_val_score
import pandas as pd
import numpy as np

# 重新加载原始训练集获取目标变量（因为之前的 train 可能已被覆盖）
train_original = pd.read_csv('datasets/train.csv')
y = np.log1p(train_original['SalePrice'])

# 使用已经清洗并编码好的特征
X = train_processed   # 来自你之前的清洗代码
X_test = test_processed

# 交叉验证评估
ridge = Ridge(alpha=1.0)
scores = cross_val_score(ridge, X, y, scoring='neg_mean_squared_error', cv=5)
rmse_scores = np.sqrt(-scores)
print(f"5折交叉验证 RMSE (log): {rmse_scores.mean():.4f} (+/- {rmse_scores.std():.4f})")

# 全量训练并预测
ridge.fit(X, y)
y_pred_log = ridge.predict(X_test)
y_pred = np.expm1(y_pred_log)

# 生成提交文件：直接从原始测试文件获取 Id
test_original = pd.read_csv('datasets/test.csv')
submission = pd.DataFrame({
    'Id': test_original['Id'],
    'SalePrice': y_pred
})
submission.to_csv('submission_ridge.csv', index=False)
print("提交文件已保存为 submission_ridge.csv，可以上传 Kaggle。")