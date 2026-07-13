# woods = []
# wood_num = int(input())
# for _ in range(wood_num):
#     woods.append(int(input()))
#
# def judge_lose(wood):
#     dictionary = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 51, 53, 57, 59]
#     # 如果木头长度小于2，那么当前砍柴的人直接判输
#     if wood < 2:
#         return False
#     elif wood >= 2:

import os
import sys

# 生成小于等于n的所有质数 (埃拉托斯特尼筛法)
def get_primes(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    primes = []
    for i in range(2,n + 1):
        if is_prime[i]:
            primes.append(i)
            for j in range(i*i,n+1,i):  # 从i**2开始遍历是因为在i**2之前的所有小于i**2的倍数已经在前面处理过了
                is_prime[j] = False  # 把所有i的倍数标记为合数
    return primes,is_prime  # 返回 2->n 的质数数组及布尔数组

t = int(input())
x = [int(input()) for _ in range(t)]
n = max(x)  # 找到最大木头长度
# 初始化dp数组
f = [0] * (n + 1)
f[0] = 0  # 木头长度为0，小乔胜
f[1] = 0  # 木头长度为1，小乔胜
# 获取所有质数
primes,is_prime = get_primes(n)
# 状态转移
for i in range(2, n + 1):
    if is_prime[i]:
        f[i] = 1
    else:
        for p in primes:
            if p > i:
                break
            if f[i - p] == 0:  # 如果f[i - p]是必败状态，那么f[i]是必胜状态
                f[i] = 1
                break
for xi in x:
    print(f[xi])