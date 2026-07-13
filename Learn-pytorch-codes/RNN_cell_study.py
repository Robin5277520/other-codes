import torch
import torch.nn as nn
import torch.optim as optim


input_seq = "hello"
target_seq = "ohlol"

# 唯一字符：['e','h','l','o']
all_chars = sorted(list(set(input_seq + target_seq)))
# 字符→索引
char2idx = {char: idx for idx, char in enumerate(all_chars)}
# 索引→字符
idx2char = {idx: char for char, idx in char2idx.items()}
# 词汇表大小=4
vocab_size = len(all_chars)


# 字符转索引序列（嵌入层输入为索引，而非独热）
input_idx = [char2idx[c] for c in input_seq]
target_idx = [char2idx[c] for c in target_seq]

# 转为PyTorch张量（格式：[序列长度, 批量大小]，适配GRU输入）
input_tensor = torch.tensor(input_idx, dtype=torch.long).unsqueeze(1)
target_tensor = torch.tensor(target_idx, dtype=torch.long).unsqueeze(1)


class GRUConverter(nn.Module):
    def __init__(self, vocab_size, embedding_dim = 8, hidden_size = 16):
        super().__init__()
        self.hidden_size = hidden_size
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.gru = nn.GRU(embedding_dim, hidden_size, batch_first=False)
        self.fc = nn.Linear(hidden_size, vocab_size) # 输出层（映射回词汇表）

    def forward(self, x, hidden):
        embedded = self.embedding(x)
        output, hidden = self.gru(embedded, hidden) # GRU前向计算
        output = self.fc(output)
        return output, hidden

    def init_hidden(self, batch_size = 1):
        # 初始化GRU隐藏状态（全0）
        return torch.zeros(1, batch_size, self.hidden_size)


# 初始化模型、损失函数、优化器、定义训练轮数
model = GRUConverter(vocab_size)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr = 0.1)
epochs = 10
seq_len = len(input_seq)


# 训练阶段
print("开始训练")
for epoch in range(epochs):
    hidden = model.init_hidden() # 初始化隐藏状态
    optimizer.zero_grad()

    output, _ = model(input_tensor, hidden)

    loss = criterion(output.view(seq_len, -1), target_tensor.view(seq_len))

    loss.backward()
    optimizer.step()

    _, pred_idx = torch.max(output, dim = 2)
    pred_seq = ''.join([idx2char[idx.item()] for idx in pred_idx.squeeze()])
    print(f"Epoch:{epoch+1}, Loss: {loss.item():.4f}, 预测: {pred_seq}, 目标: {target_seq}")








# batch_size = 1
# seq_len = 3
# input_size = 4
# hidden_size = 2
# num_layers = 1
#
# cell = torch.nn.RNN(input_size=input_size, hidden_size=hidden_size,
#                     num_layers=num_layers)
#
# inputs = torch.randn(seq_len, batch_size, input_size)
# hidden = torch.zeros(num_layers, batch_size, hidden_size)
#
# out, hidden = cell(inputs, hidden)
#
# print('output_size:', out.shape)
# print('output', out)
# print('hidden_size', hidden.shape)
# print('hidden', hidden)










