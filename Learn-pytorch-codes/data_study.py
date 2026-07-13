import random
import torch




def synthetic_data(w, b, num_exmples):
    """生成 y = Xw ＋ b ＋ 噪声"""

    """x这里是生成一个均值为0，方差为1的随机数，生成num_examples个样本，长度为w"""
    x = torch.normal(0,1, (num_exmples, len(w)))

    """因变量y与自变量x的关系"""
    y = torch.matmul(x, w) + b

    """这里添加了一个噪音，均值为0，方差为0.01，形状与y的一样"""
    y += torch.normal(0, 0.01, y.shape)

    """最后把x和y做成一个列向量返回"""
    return x, y.reshape((-1, 1))

true_w = torch.tensor([2, -3.4])
true_b = 4.2
features, labels = synthetic_data(true_w, true_b, 1000)

# print('features:', features[0], '\nlabel:', labels[0])

def data_iter(batch_size, features, labels):
    num_examles = len(features)
    indices = list(range(num_examles))

    # 这些样本都是随机读取的，没有特定的顺序
    random.shuffle(indices)
    for i in range(0, num_examles, batch_size):
        batch_indices = torch.tensor(indices[i: min(i + batch_size, num_examles)])

        yield  features[batch_indices], labels[batch_indices]

batch_size = 10

# for x, y in data_iter(batch_size, features, labels):
#     print(x, '\n', y)
#     break


"""w:均值为0，方差为1的一个正态分布，需要计算梯度"""
w = torch.normal(0, 0.01, size=(2, 1), requires_grad=True)
b = torch.zeros(1, requires_grad=True)

def linreg(x, w, b):
    """线性回归模型"""
    return  torch.matmul(x, w) + b

def squared_loss(y_hat, y):
    """均方损失"""
    return  (y_hat - y.reshape(y_hat.shape))**2 / 2

def sgd(params, lr, batch_size):
    """小批量随机梯度下降"""
    with torch.no_grad():
        for param in params:
            param -= lr * param.grad / batch_size
            param.grad.zero_()


#训练过程

lr = 0.03
num_epochs = 3
net = linreg
loss = squared_loss

for epoch in range(num_epochs):
    for x, y in data_iter(batch_size, features, labels):
        l = loss(net(x, w, b), y)
        # x 和y 的小批量损失
        # 因为l的形状是（batch_size,1），而不是一个标量。

        #求和之后算梯度
        l.sum().backward()
        sgd([w, b], lr, batch_size)
    with torch.no_grad():
        train_1 = loss(net(features, w, b), labels)
        print(f'epoch {epoch + 1}, loss {float(train_1.mean()):f}')


print("\n\n")


print(f'w的估计误差: {true_w - w.reshape(true_w.shape)}')
print(f'b的估计误差: {true_b - b}')





