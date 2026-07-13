# question = 30
# top = 100
ans = 0

dp = [[0] * 11 for _ in range(31)]
dp[0][0] = 1

for i in range(1, 31):
    for j in range(0,10):
        if j == 0:
            for k in range(10):
                #把截止到上回连对的题目的所有情况都加到这里
                dp[i][0] += dp[i-1][k]
        else:
            #把前一次连对的（连对数要减一）所有情况都加到这里
            dp[i][j] += dp[i-1][j-1]

for m in range(1,31):
    ans += dp[m][7]
print(ans)