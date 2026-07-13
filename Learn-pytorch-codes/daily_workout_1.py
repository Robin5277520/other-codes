import torch
from torch import torch_version
import torch.nn as nn



class LinearModel(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(1,1)

    def forward(self,X):
        y_pred = self.linear(X)
        return y_pred

model = LinearModel()

criterion = torch.nn.MSELoss(size_average=False)
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

for epoch in range(100):
    y_pred = model()#里面有东西的只是这里没写
    loss = criterion(y_pred, )#这里也是
    print(epoch, loss)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()