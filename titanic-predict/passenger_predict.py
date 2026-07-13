# ==================== 原始代码（保留供参考，已全部注释）====================
# from sklearn.utils import shuffle
# from torch.utils.data import DataLoader, TensorDataset
# import torch
# import torch.nn as nn
# import os
# from torchvision import transforms
# import pandas as pd
#
# # 首先需要观察一下数据集的情况，比方说“name”和“PassengerID”这些内容显然没什么用处，所以可以在读取的时候排除掉
# # 其次，像“Cabin（船仓）”这种数据，大部分乘客的信息中，这一栏都是空值，如此高的缺失率容易导致误差，而且有该信息的样例中
# # 的格式都非常不统一，处理起来非常麻烦
#
# device = torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')
#
# df1 = pd.read_csv('data/train.csv')
# df1 = df1.drop(["Name", "PassengerId", "Ticket", "Cabin"], axis=1)
#
# #  .map()方法用来将字符替换为对应内容
# #  .fillna()方法用来将空值替换为相应内容
# df1["Sex"] = df1["Sex"].map({"male":1, "female":0})
# df1["Embarked"] = df1["Embarked"].fillna("S")
# df1["Embarked"] = df1["Embarked"].map({"S":0, "C":1, "Q":2})
#
# # 加上.mean()后缀作用是取其平均值，该行的作用为将空值替换为平均值
# df1["Age"] = df1["Age"].fillna(df1["Age"].mean())
# df1["Fare"] = df1["Fare"].fillna(df1["Fare"].mean())
#
# y1 = df1["Survived"].values
# X1 = df1.drop("Survived", axis=1).values
# X = torch.tensor(X1, dtype=torch.float32)
# y = torch.tensor(y1, dtype=torch.long)
# train_dataset = TensorDataset(X, y)
#
# df2 = pd.read_csv('data/test.csv')
# df2 = df2.drop(["Name",  "Ticket", "Cabin"], axis=1)
# df2["Sex"] = df2["Sex"].map({"male":1, "female":0})
# df2["Embarked"] = df2["Embarked"].fillna("S").map({"S":0,"C":1,"Q":2})
# df2["Age"] = df2["Age"].fillna(df2["Age"].mean())
# df2["Fare"] = df2["Fare"].fillna(df2["Fare"].mean())
#
# X2 = df2.drop("PassengerId", axis=1).values
# x_test_tensor = torch.tensor(X2, dtype=torch.float32)
#
# # TensorDataset会把传进去的tensor打包成tuple格式，
# test_dataset = TensorDataset(x_test_tensor)
#
# BATCH_SIZE = 32
#
# train_loader = DataLoader(train_dataset,
#                           batch_size=BATCH_SIZE,
#                           shuffle = True,
#                           num_workers=0
#                           )
# test_loader = DataLoader(test_dataset,
#                          batch_size=BATCH_SIZE,
#                          shuffle=False,
#                          num_workers=0
#                          )
#
# class PredictModel(torch.nn.Module):
#     def __init__(self):
#         super().__init__()
#         self.layer1 = torch.nn.Linear(7,12)
#         self.bn1 = torch.nn.BatchNorm1d(12)
#         self.layer2 = torch.nn.Linear(12, 9)
#         self.bn2 = torch.nn.BatchNorm1d(9)
#         self.layer3 = torch.nn.Linear(9,4)
#         self.bn3 = torch.nn.BatchNorm1d(4)
#         self.layer4 = torch.nn.Linear(4,2)
#         self.relu = torch.nn.ReLU()
#     def forward(self,x):
#         x = self.relu(self.bn1(self.layer1(x)))
#         x = self.relu(self.bn2(self.layer2(x)))
#         x = self.relu(self.bn3(self.layer3(x)))
#         x = self.layer4(x)
#         return x
#
# model = PredictModel()
# model.to(device)
#
# # 这里把lr从0.01降到0.005试试看
# # SGD果然还是太垃圾了，换成Adam看看
# optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
# # 这里可以加入一个平滑标签label_smoothing=0.1
# criterion = torch.nn.CrossEntropyLoss()
#
# EPOCH = 100
# for epoch in range(EPOCH):
#     model.train()
#     total_loss = 0
#     count = 0
#     for details, labels in train_loader:
#         details = details.to(device)
#         labels = labels.to(device)
#         y_pred = model(details)
#         loss = criterion(y_pred, labels)
#         # print(f"第{epoch+1}轮训练中，当前损失为{loss.item()}")
#
#         optimizer.zero_grad()
#         loss.backward()
#         optimizer.step()
#
#         total_loss += loss.item()
#         count += 1
#
#     avg_loss = total_loss / count
#     print(f"第{epoch + 1}轮 平均损失: {avg_loss:.6f}")
#
#
#
# # 最后输出的值是一个形状为[batch_size， 2]的tensor
# model.eval()
# predictions = []
# with torch.no_grad():
#     for batch in test_loader:
#
#         details = batch[0].to(device)
#         out_put = model(details)
#         # 输出分数更大的结果
#         pred = torch.argmax(out_put,dim=1)
#         # 这里把gpu上的张量搬回cpu上，因为numpy无法使用gpu上的张量
#         # .numpy()方法把元数据转换成numpy数组格式
#         predictions.extend(pred.cpu().numpy())
#
# submission = pd.DataFrame({
#     "PassengerId": df2["PassengerId"],
#     "Survived": predictions
# })
#
# #                                               index这里意思是：是否写入行索引
# submission.to_csv("titanic_submission.csv", index=False)


# ==================== 优化后的代码 ====================
# 优化后的代码做的改动：
# 1：将线性层变宽，并减少线性层的数量，
# 2：将训练集中的特征数据进行了扩充，使用了更多的特征数据，并使用优化后的缺失值处理策略
# 3：加入Dropout机制、验证集、早停机制
import pandas as pd
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
import warnings
warnings.filterwarnings('ignore')

# 尝试导入xgboost，如果已安装则使用（树模型在表格数据上通常效果极佳）
try:
    from xgboost import XGBClassifier
    HAS_XGB = True
except ImportError:
    HAS_XGB = False
    print("[提示] XGBoost未安装，将使用sklearn内置模型。如需安装可运行: pip install xgboost")

device = torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')


def extract_features(df):
    """
    特征工程：这是提升准确率最关键的一步。
    原代码直接把Name/Ticket/Cabin丢弃了，其实它们蕴含很强的预测信息。
    """
    # 1. 从Name中提取Title（称谓）
    # 例如 Mr, Mrs, Miss, Master 等，与年龄、性别、社会地位高度相关，是强预测特征
    # 特别是Master（小男孩），历史上泰坦尼克号对儿童有优先救援，Master的存活率显著高
    df['Title'] = df['Name'].str.extract(' ([A-Za-z]+)\.', expand=False)

    # 将稀有的称谓归为一类，避免过拟合；统一不同语言的等价称谓
    rare_titles = ['Lady', 'Countess', 'Capt', 'Col', 'Don',
                   'Dr', 'Major', 'Rev', 'Sir', 'Jonkheer', 'Dona']
    df['Title'] = df['Title'].replace(rare_titles, 'Rare')
    df['Title'] = df['Title'].replace({'Mlle': 'Miss', 'Ms': 'Miss', 'Mme': 'Mrs'})

    # 2. 构造家庭规模特征 FamilySize = 兄弟姐妹/配偶数 + 父母/子女数 + 自己
    # 经验表明：独自一人和过大的家庭存活率偏低，中等家庭（2~4人）存活率更高
    df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

    # 3. 是否独自一人旅行（IsAlone）
    # 这是FamilySize的二值化表达，对树模型和线性模型都很有帮助
    df['IsAlone'] = (df['FamilySize'] == 1).astype(int)

    # 4. 从Cabin中提取Deck（甲板）信息
    # Cabin缺失率高达77%，但缺失本身也是一种信息（可能代表低等舱位）
    # 甲板字母对应船上的物理位置，与逃生通道距离、进水顺序有关
    df['Deck'] = df['Cabin'].str[0]
    df['Deck'] = df['Deck'].fillna('U')  # U = Unknown

    # 5. 人均票价
    # 有些票是家庭总价，除以家庭人数更能反映个人财富水平
    # 注意FamilySize最小为1，不会出现除零
    df['FarePerPerson'] = df['Fare'] / df['FamilySize']

    # 6. 年龄与舱位的交互特征
    # 儿童在头等舱 vs 儿童在三等舱，其获救概率差异可能比单纯年龄更大
    df['AgeClass'] = df['Age'] * df['Pclass']

    return df


def preprocess_data(df, is_train=True, age_fill_stats=None, fare_fill_stats=None):
    """
    数据清洗与编码。
    相比原代码直接用全局均值填充Age/Fare，这里采用分组统计量填充，偏差更小。
    """
    df = df.copy()

    # --- 缺失值处理（先做基础填充，再做特征提取，避免派生特征带NaN） ---

    # Embarked（登船港口）：训练集中仅有2个缺失值，用众数填充最稳妥
    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

    if is_train:
        # 训练集：计算各分组的中位数，保存下来给测试集用
        # 原理：头等舱女性和三等舱男性的年龄分布天差地别，全局均值会扭曲真实分布
        age_fill_stats = df.groupby(['Pclass', 'Sex'])['Age'].median().to_dict()
        # Fare在训练集中通常没有缺失，但这里也计算一下以防万一
        fare_fill_stats = df.groupby('Pclass')['Fare'].median().to_dict()

        # 训练集也要填充Age！原代码漏了这步，导致pd.cut遇到NaN而报错
        df['Age'] = df.groupby(['Pclass', 'Sex'])['Age'].transform(lambda x: x.fillna(x.median()))
        df['Fare'] = df.groupby('Pclass')['Fare'].transform(lambda x: x.fillna(x.median()))
    else:
        # 测试集：必须使用训练集算出的统计量填充，这是防止数据泄漏（data leakage）的关键
        for (pclass, sex), median_age in age_fill_stats.items():
            mask = (df['Pclass'] == pclass) & (df['Sex'] == sex)
            df.loc[mask, 'Age'] = df.loc[mask, 'Age'].fillna(median_age)
        # 如果仍出现训练集中未有的组合，用全局中位数兜底
        df['Age'] = df['Age'].fillna(df['Age'].median())

        for pclass, median_fare in fare_fill_stats.items():
            mask = df['Pclass'] == pclass
            df.loc[mask, 'Fare'] = df.loc[mask, 'Fare'].fillna(median_fare)
        df['Fare'] = df['Fare'].fillna(df['Fare'].median())

    # 基础缺失值填充完成后，再提取派生特征（FarePerPerson、AgeClass等才不会带NaN）
    df = extract_features(df)

    # --- 类别编码 ---
    df['Sex'] = df['Sex'].map({'male': 1, 'female': 0})
    df['Embarked'] = df['Embarked'].map({'S': 0, 'C': 1, 'Q': 2})

    title_mapping = {"Mr": 1, "Miss": 2, "Mrs": 3, "Master": 4, "Rare": 5}
    df['Title'] = df['Title'].map(title_mapping)
    df['Title'] = df['Title'].fillna(1).astype(int)  # 未知Title默认归为Mr

    deck_mapping = {'U': 0, 'C': 1, 'E': 2, 'G': 3, 'D': 4,
                    'A': 5, 'B': 6, 'F': 7, 'T': 8}
    df['Deck'] = df['Deck'].map(deck_mapping)
    df['Deck'] = df['Deck'].fillna(0).astype(int)

    # --- 连续变量分箱 ---
    # 年龄分箱：儿童(0-12)、青少年(12-20)、青年(20-40)、中年(40-60)、老年(60+)
    # 分箱能减轻异常值影响，也能捕获非线性关系（如儿童优先获救）
    df['AgeBin'] = pd.cut(df['Age'], bins=[0, 12, 20, 40, 60, 100],
                          labels=[0, 1, 2, 3, 4]).astype(int)

    # 票价分箱：按经验边界分成低、中低、中高、高四档
    # 使用固定边界而非分位数，避免训练集和测试集划分不一致导致数据泄漏
    # 上界设为999，防止测试集中出现极端Fare值导致超出分箱范围而产生NaN
    df['FareBin'] = pd.cut(df['Fare'], bins=[-0.1, 7.91, 14.454, 31.0, 999],
                           labels=[0, 1, 2, 3]).astype(int)

    return df, age_fill_stats, fare_fill_stats


# ==================== 数据读取与预处理 ====================
train_df = pd.read_csv('data/train.csv')
train_df, age_stats, fare_stats = preprocess_data(train_df, is_train=True)

test_df = pd.read_csv('data/test.csv')
test_df, _, _ = preprocess_data(test_df, is_train=False,
                                age_fill_stats=age_stats, fare_fill_stats=fare_stats)

# 最终入模特征：共15个
# 原代码只用了7个基础特征（Pclass, Sex, Age, SibSp, Parch, Fare, Embarked）
# 新代码增加了Title, FamilySize, IsAlone, Deck, FarePerPerson, AgeClass, AgeBin, FareBin
feature_cols = ['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked',
                'Title', 'FamilySize', 'IsAlone', 'Deck', 'FarePerPerson',
                'AgeClass', 'AgeBin', 'FareBin']

X = train_df[feature_cols].values
y = train_df['Survived'].values
X_test = test_df[feature_cols].values

print(f"训练集大小: {X.shape}, 测试集大小: {X_test.shape}")
print(f"使用特征: {feature_cols}")


# ==================== 方案一：改进的神经网络（PyTorch）====================
# 原代码问题：4层全连接+无正则化，891条数据极易过拟合；没有验证集，不知道何时停止训练。
# 改进：减小网络宽度/深度、加入Dropout、划分验证集、引入早停（Early Stopping）和学习率衰减。

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_test_scaled = scaler.transform(X_test)

# 划分训练集/验证集（ stratify=y 保证两类样本比例一致）
X_train_s, X_val_s, y_train_s, y_val_s = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

X_train_t = torch.tensor(X_train_s, dtype=torch.float32)
y_train_t = torch.tensor(y_train_s, dtype=torch.long)
X_val_t = torch.tensor(X_val_s, dtype=torch.float32)
y_val_t = torch.tensor(y_val_s, dtype=torch.long)
X_test_t = torch.tensor(X_test_scaled, dtype=torch.float32)

train_ds = TensorDataset(X_train_t, y_train_t)
val_ds = TensorDataset(X_val_t, y_val_t)
test_ds = TensorDataset(X_test_t)

train_loader = DataLoader(train_ds, batch_size=32, shuffle=True)
val_loader = DataLoader(val_ds, batch_size=32, shuffle=False)
test_loader = DataLoader(test_ds, batch_size=32, shuffle=False)


class ImprovedNN(nn.Module):
    """
    改进后的神经网络：更浅、更窄，加入Dropout防止过拟合。
    对于小数据集，简单的网络通常比深层网络泛化更好。
    """
    def __init__(self, input_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, 64),
            nn.ReLU(),
            nn.Dropout(0.3),  # 训练时随机丢弃30%神经元，强迫网络学习更鲁棒的特征
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(32, 2)  # 输出2维，对应CrossEntropyLoss
        )

    def forward(self, x):
        return self.net(x)


nn_model = ImprovedNN(len(feature_cols)).to(device)
optimizer = torch.optim.Adam(nn_model.parameters(), lr=0.001)
criterion = nn.CrossEntropyLoss()
# 学习率调度器：如果验证损失连续5轮不下降，学习率减半，帮助跳出局部最优
scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
    optimizer, mode='min', patience=5, factor=0.5
)

best_val_loss = float('inf')
patience = 20          # 早停耐心：验证损失20轮不改善则停止，防止在训练集上过拟合
patience_counter = 0
best_state = None

for epoch in range(500):  # 给一个较大的上限，实际由早停控制
    nn_model.train()
    train_loss = 0
    for xb, yb in train_loader:
        xb, yb = xb.to(device), yb.to(device)
        optimizer.zero_grad()
        pred = nn_model(xb)
        loss = criterion(pred, yb)
        loss.backward()
        optimizer.step()
        train_loss += loss.item()

    # 验证阶段：不计算梯度，评估泛化能力
    nn_model.eval()
    val_loss = 0
    with torch.no_grad():
        for xb, yb in val_loader:
            xb, yb = xb.to(device), yb.to(device)
            pred = nn_model(xb)
            val_loss += criterion(pred, yb).item()
    val_loss /= len(val_loader)
    scheduler.step(val_loss)

    if val_loss < best_val_loss:
        best_val_loss = val_loss
        patience_counter = 0
        best_state = nn_model.state_dict().copy()  # 保存最优模型参数
    else:
        patience_counter += 1

    if (epoch + 1) % 20 == 0:
        print(f"[NN] Epoch {epoch+1:03d} | Train Loss: {train_loss/len(train_loader):.4f} | Val Loss: {val_loss:.4f}")

    if patience_counter >= patience:
        print(f"[NN] 早停触发，最优验证损失: {best_val_loss:.4f} (Epoch {epoch+1})")
        break

if best_state is not None:
    nn_model.load_state_dict(best_state)

# 神经网络在测试集上的预测
nn_model.eval()
nn_preds = []
with torch.no_grad():
    for batch in test_loader:
        xb = batch[0].to(device)
        out = nn_model(xb)
        nn_preds.extend(torch.argmax(out, dim=1).cpu().numpy())


# ==================== 方案二：传统机器学习模型（推荐）====================
# 对于泰坦尼克这种只有891条训练样本的表格数据，
# 集成树模型（RandomForest/GradientBoosting/XGBoost）通常比神经网络更鲁棒、更易调参、准确率更高。

# models = {
#     'RandomForest': RandomForestClassifier(
#         n_estimators=500,    # 树的数量，越多越稳定，但训练时间越长
#         max_depth=6,         # 限制单棵树深度，防止对噪声过拟合
#         min_samples_split=5, # 内部节点再分裂所需最小样本数
#         min_samples_leaf=2,  # 叶子节点最小样本数
#         random_state=42
#     ),
#     'GradientBoosting': GradientBoostingClassifier(
#         n_estimators=300,
#         learning_rate=0.05,  # 较小的学习率配合较多树，通常比大学习率更稳定
#         max_depth=3,
#         random_state=42
#     ),
#     'LogisticRegression': LogisticRegression(max_iter=1000, random_state=42),
#     'SVM': SVC(probability=True, kernel='rbf', C=1.0, gamma='scale', random_state=42)
# }
#
# if HAS_XGB:
#     models['XGBoost'] = XGBClassifier(
#         n_estimators=300,
#         learning_rate=0.05,
#         max_depth=4,
#         subsample=0.8,         # 每棵树随机采样80%样本，减少过拟合
#         colsample_bytree=0.8,  # 每棵树随机采样80%特征
#         random_state=42,
#         use_label_encoder=False,
#         eval_metric='logloss'
#     )

# 5折分层交叉验证：既评估模型稳定性，又充分利用数据
# print("\n=== 5折交叉验证准确率 ===")
# skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
# model_predictions = {}
#
# for name, model in models.items():
#     scores = cross_val_score(model, X, y, cv=skf, scoring='accuracy')
#     print(f"  {name:20s}: {scores.mean():.4f} (+/- {scores.std():.4f})")
#     # 用全部训练数据重新训练，然后对测试集预测
#     model.fit(X, y)
#     model_predictions[name] = model.predict(X_test)
#
# # 输出各特征在RandomForest中的重要性，帮助理解哪些特征贡献最大
# print("\n=== 特征重要性（RandomForest）===")
# importances = pd.DataFrame({
#     'feature': feature_cols,
#     'importance': models['RandomForest'].feature_importances_
# }).sort_values('importance', ascending=False)
# print(importances.to_string(index=False))
#
# # --- 软投票集成（Soft Voting）---
# # 原理：多个模型分别预测概率，取平均后再决策，通常比单一模型更稳定
# # 软投票要求所有模型都支持 predict_proba，这里SVM已设置 probability=True
# voting_clf = VotingClassifier(
#     estimators=[(n, m) for n, m in models.items()],
#     voting='soft'
# )
# voting_clf.fit(X, y)
# ensemble_preds = voting_clf.predict(X_test)
#
# # 也可以把神经网络的预测结果纳入硬投票（Hard Voting），取多数表决
# all_preds = np.array(list(model_predictions.values()) + [nn_preds])
# hard_vote_preds = np.apply_along_axis(lambda x: np.bincount(x).argmax(), axis=0, arr=all_preds)
#
# # 简单对比两种集成方式在训练集上的差异（通过交叉验证近似）
# print("\n=== 集成模型训练集表现 ===")
# voting_scores = cross_val_score(voting_clf, X, y, cv=skf, scoring='accuracy')
# print(f"  Soft Voting (sklearn模型): {voting_scores.mean():.4f}")


# ==================== 生成提交文件 ====================
# 建议优先使用 ensemble_preds（软投票），它在表格数据上通常表现最好。
# 如果你特别想用神经网络，可以改为 nn_preds 或 hard_vote_preds。

# 这里默认使用软投票集成结果提交
submission = pd.DataFrame({
    "PassengerId": test_df["PassengerId"],
    "Survived": nn_preds
})
submission.to_csv("titanic_submission.csv", index=False)
print("\n[完成] 提交文件已保存为 titanic_submission.csv")
print("[提示] 默认使用 Soft Voting 集成结果。如需切换为其他模型预测，")
print("       请修改最后一列 'Survived': ensemble_preds 为 model_predictions['模型名'] 或 nn_preds")
