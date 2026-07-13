import torch
from IPython import display
from torch import nn
from d2l import torch as d2l


"""

soft回归从0开始实现

"""

#
# #每次随机读取256张图片
# batch_size = 256
# #定义训练集和测试机的迭代器
# train_iter, test_iter = d2l.load_data_fashion_mnist(batch_size)
#
# # 展平每个图像，将他们视为长度为784的向量。因为我们的数据集有10个类别，所以网络输出维度为10
# num_inputs = 784
# num_outputs = 10
#
# #   初始成一个高斯随机分布的值,均值为0，方差为0.01  形状为784，10    需要计算梯度
# w = torch.normal(0, 0.01, size=(num_inputs, num_outputs), requires_grad=True)
#
# #  对每一个输出都需要一个偏移，所以这里把偏移设置成程度为10的一个向量，同样需要计算梯度
# b = torch.zeros(num_outputs, requires_grad=True)
#
#
# """给定一个矩阵X， 我们可以对所有元素求和"""
#
# x = torch.tensor([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
#
#
# #求和函数：这里的第一个参数‘0’和‘1’分别代表对行维度为0 和行维度为1 的元素进行求和，例子：
# #[[1.0, 2.0, 3.0],
# # [4.0, 5.0, 6.0]]
# #sum=0的时候即1.0+4.0， 2.0+5.0， 3.0+6.0  sum=1的时候即1.0+2.0+3.0， 4.0+5.0+6.0
# #最后的keepdim是保持原有维度，保障张量的维度统一
# x.sum(0, keepdim=True), x.sum(1, keepdim=True)
#
# def softmax(x):
#     x_exp = torch.exp(x)
#     partition = x_exp.sum(1, keepdim=True)
#     return x_exp / partition   #这里应用了广播机制
#
#
# def net(x):
#
#     # torch.matmul是用来计算矩阵之间相乘的函数，这也能解释为什么要把x的形状改为 [(样本数大小), 3]
#
#     #   这里是把x改变形状，第一个参数是自动计算的（要看样本数），第二个参数是w的第零维的数的大小，
#     #   比方说w是[3,5]，则x会被调整为  [(样本数大小), 3]
#     return softmax(torch.matmul(x.reshape((-1, w.shape[0])), w) + b)
#
#
# # 创建一个数据y_hat， 其中包含2个样本在3个类别的预测概率，使用y作为y_hat中概率的索引
#
# y = torch.tensor([0, 2])
# y_hat = torch.tensor([[0.1, 0.3, 0.6], [0.3, 0.2, 0.5]])
# # y_hat[[0, 1], y]
#
#
# #实现交叉熵损失函数
# def cross_entropy(y_hat, y):
#     return  -torch.log(y_hat[range(len(y_hat)), y])
#
#
# #将预测类别与真实y元素进行比较(好像不是很重要)
# def accuracy(y_hat, y):
#     """计算预测正确的数量"""
#     if len(y_hat.shape) > 1 and y_hat.shape[1] > 1:
#         y_hat = y_hat.argmax(axis=1)
#     cmp = y_hat.type(y.dtype) == y
#     return float(cmp.type(y.dtype).sum())
#
# # accuracy(y_hat, y) / len(y)
#





"""

softmax回归的简洁实现

"""


batch_size = 256
train_iter, test_iter = d2l.load_data_fashion_mnist(batch_size)


# pytorch不会自动调整输入的形状
# 因此，我们行医了展平层（flatten）在线性层前调整网络输入的形状

net = nn.Sequential(nn.Flatten(), nn.Linear(784, 10))

def init_weights(m):
    if type(m) == nn.Linear:
        nn.init.normal_(m.weight, std=0.01)

net.apply(init_weights)

# 在交叉熵损失函数中传递未归一化的预测，并同时计算softmax及其对数
loss = nn.CrossEntropyLoss()

# 使用学习率为0.1的小批量随机梯度下降最为优化算法
trainer = torch.optim.SGD(net.parameters(), lr=0.1)




"""
对一下几个方法的解释：



train_ch3（多轮训练）→ 循环调用 train_epoch_ch3（单轮训练）
                          ↓
train_epoch_ch3 和 evaluate_accuracy → 都依赖 accuracy（计算正确数）和 Accumulator（累加指标）


"""


# 计算模型预测的准确率（具体是正确预测的数量）。
# y_hat：模型的预测结果
# y：真实标签

# 如果y_hat是多类预测（如分类问题输出每个类别的概率），则通过argmax(axis=1)获取预测的类别
# 将预测类别与真实标签的类型统一
# 比较预测类别与真实标签是否一致，得到布尔值
# 将布尔值转换为数值（True=1，False=0）并求和，得到正确预测的总数
def accuracy(y_hat, y):
    """计算预测正确的数量。"""
    if len(y_hat.shape) > 1 and y_hat.shape[1] > 1:
        # 在多类分类任务中，模型输出的y_hat通常是一个二维张量，形状为[样本数, 类别数]
        # argmax(axis=1)的作用是：对每个样本（即沿着第 1 维，也就是类别维度）找到概率最大的那个类别索引。
        # 例如，若某样本在y_hat中对应的值为[0.2, 0.5, 0.3]（3 个类别），argmax(axis=1)会返回索引1，
        # 表示模型预测该样本属于第 2 个类别（索引从 0 开始）。
        y_hat = y_hat.argmax(axis=1)

    # 把预测类别（y_hat）和真实标签（y）的类型统一（y_hat.type(y.dtype)），然后比较是否相等，得到一个布尔张量（cmp）。
    # 把布尔张量转换为数值（True→1，False→0），再求和，得到正确预测的总数量。
    cmp = y_hat.type(y.dtype) == y
    return float(cmp.type(y.dtype).sum())



# net：要评估的模型
# data_iter：数据迭代器，提供评估数据

# 如果模型是torch.nn.Module的实例，将其设置为评估模式（net.eval()）
# 创建一个Accumulator(2)来跟踪两个指标：正确预测数和总样本数
# 遍历数据集中的每个批次，计算该批次的正确预测数并累加到指标中
# 返回准确率 = 正确预测数 / 总样本数
def evaluate_accuracy(net, data_iter):
    """计算在指定数据集上模型的精度。"""
    if isinstance(net, torch.nn.Module):
        net.eval()  # 将模型设置为评估模式
    metric = Accumulator(2)  # 正确预测数、预测总数
    for X, y in data_iter:
        metric.add(accuracy(net(X), y), y.numel())
    return metric[0] / metric[1]




"""
举例：

metric = Accumulator(3)  # 3个指标分别对应：总损失、正确数、总样本数
metric.add(5.2, 30, 100)  # 累加：损失+5.2，正确数+30，总样本+100
metric.add(4.8, 25, 100)  # 再次累加后：总损失=10，正确数=55，总样本=200
print(metric[0])  # 输出 10.0（总损失）

"""
# 这是一个简单的累加器类，用于在训练过程中累计并更新多个个指标。
# 作用：同时训练或评估过程中的多个指标（如损失值、正确预测数、总样本数等）
class Accumulator:
    """在`n`个变量上累加。"""
    # 初始化一个包含 n 个元素的列表，用于存储 n 个指标
    def __init__(self, n):
        self.data = [0.0] * n

    # 接收可变数量的参数，将这些值分别累加到对应位置
    def add(self, *args):
        self.data = [a + float(b) for a, b in zip(self.data, args)]

    # 重置所有指标重置为 0
    def reset(self):
        self.data = [0.0] * len(self.data)

    # 通过索引访问特定指标的值
    def __getitem__(self, idx):
        return self.data[idx]



# net：要训练的模型
# train_iter：训练数据迭代器
# loss：损失函数
# updater：参数更新器（如优化器）

# 将模型设置为训练模式（net.train()）
# 创建Accumulator(3)跟踪三个指标：总损失、正确预测数、总样本数
# 遍历训练集中的每个批次：
# 计算模型输出y_hat
# 计算损失l
# 根据优化器类型进行不同的参数更新：
# 若使用 PyTorch 的Optimizer：清零梯度→反向传播→更新参数
# 其他情况：对损失求和后反向传播→更新参数
# 将当前批次的损失、正确预测数和样本数累加到指标中
# 返回本轮训练的平均损失（总损失 / 总样本数）和训练准确率（正确预测数 / 总样本数）
def train_epoch_ch3(net, train_iter, loss, updater):
    """返回本轮训练的平均损失和训练准确率"""
    if isinstance(net, torch.nn.Module):
        net.train()
    metric = Accumulator(3)
    for X, y in train_iter:
        y_hat = net(X)
        l = loss(y_hat, y)
        if isinstance(updater, torch.optim.Optimizer):
            updater.zero_grad()
            l.backward()
            updater.step()
            metric.add(
                float(l) * len(y), accuracy(y_hat, y),
                # 例如，若y是一个形状为(2, 3)的二维张量，y.size()返回(2, 3)，
                # y.size().numel()则返回2*3 = 6，即张量y中元素的总数。
                y.size().numel())
        else:
            l.sum().backward()
            updater(X.shape[0])
            metric.add(float(l.sum()), accuracy(y_hat, y), y.numel())
    return metric[0] / metric[2], metric[1] / metric[2]





# net：要训练的模型
# train_iter：训练数据迭代器
# test_iter：测试 / 验证数据迭代器
# loss：损失函数
# num_epochs：训练的轮数
# updater：参数更新器

# 循环指定的训练轮数num_epochs：
# 调用train_epoch_ch3进行一轮训练，获取训练损失和准确率
# 调用evaluate_accuracy在测试集上评估模型，获取测试准确率
# 训练结束后，进行一些断言检查，确保训练结果在合理范围内：
# 训练损失小于 0.5
# 训练准确率和测试准确率都大于 0.7 且不超过 1
def train_ch3(net, train_iter, test_iter, loss, num_epochs, updater):
    """训练模型（第三章定义）"""

    for epoch in range(num_epochs):
        train_metrics = train_epoch_ch3(net, train_iter, loss, updater)
        test_acc = evaluate_accuracy(net, test_iter)
    train_loss, train_acc = train_metrics
    assert train_loss < 0.5, train_loss
    assert train_acc <= 1 and train_acc > 0.7, train_acc
    assert test_acc <= 1 and test_acc > 0.7, test_acc




num_epochs = 10
d2l.train_ch3(net, train_iter, test_iter, loss, num_epochs, trainer)







































