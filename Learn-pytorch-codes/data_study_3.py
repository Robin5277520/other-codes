import torch
import torchvision

from torch.utils import data
from torchvision import transforms
from d2l import torch as d2l



d2l.use_svg_display()


trans = transforms.ToTensor()

#                                      下载到上级目录的“data”文件夹  作为训练集    将图片格式转换为张量    确定要下载
mnist_train = torchvision.datasets.FashionMNIST(root="../data", train=True, transform=trans, download=True)

mnist_test = torchvision.datasets.FashionMNIST(root="../data", train=False, transform=trans, download=True)


len(mnist_train), len(mnist_test)


# print(mnist_train[0][0].shape)
# 这里的输出结果是： torch.Size([1, 28, 28])   数字1代表这张图片是黑白图片，剩下的两个28分别代表长和宽


def get_fashion_mnist_labels(labels):
    """返回Fashion-MNIST数据集的文本标签"""
    text_labels = [
        't-shirt', 'trouser', 'pullover', 'dress', 'coat', 'sandal', 'sh???'
        'sneaker', 'bag', 'ankle boot']

    return [text_labels[int(i)] for i in labels]


x, y = next(iter(data.DataLoader(mnist_train, batch_size=18)))




batch_size = 256

def get_dataloader_workers():
    """使用4个进程来读取的数据"""
    return  4

train_iter = data.DataLoader(mnist_train, batch_size, shuffle=True,
                             num_workers=get_dataloader_workers())

timer = d2l.Timer()
for x, y in train_iter:
    continue
# print(f'{timer.stop():.2f} sec')



