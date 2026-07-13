import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.model_selection import cross_val_score
import numpy as np

from Model_Practice.House_Price_Predict.price_predict_work import train,test ,train_processed, test_processed

y = np.log1p(train['SalePrice'])

test_original = pd.read_csv("datasets/test.csv")

X = train_processed
X_test = test_processed

print(f"X shape: {X.shape}, y shape: {y.shape}")

ridge = Ridge(alpha=1.0)
scores = cross_val_score(ridge, X, y, scoring='neg_mean_squared_error', cv=5)
rmse_score = np.sqrt(-scores)
print(f"5折交叉验证 RMSE（log）：{rmse_score.mean():.4f} (+/- {rmse_score.std():.4f})")

ridge.fit(X, y)

y_pred_log = ridge.predict(X_test)
y_pred = np.expm1(y_pred_log)

train_id = train['Id']
test_id = test['Id']

submission = pd.DataFrame({
    'ID': test_original['Id'],
    'SalePrice': y_pred
})

submission.to_csv('submission_ridge.csv', index=False)
print("文件已保存")


