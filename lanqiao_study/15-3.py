import numpy as np

n, m = map(int,input().strip().split())

digit = []

for i in range(m):
    row_num = input().strip().split()
    row_digit = [int(num) for num in row_num]
    digit.append(row_digit)
# print(digit)

count = 0
# 遍历网格并统计
for i in range(n):
    for j in range(m):
        val = digit[i][j]
        if i+1 < n and j+1 < m:
            cmp_1 = digit[i + 1][j + 1]
            if val == cmp_1:
                count += 1
        if i >= 1 and j+1 < m:
            cmp_2 = digit[i - 1][j + 1]
            if val == cmp_2:
                count += 1
print(count)

