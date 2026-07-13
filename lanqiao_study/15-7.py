
#n是城市数量、m是总路线数量、l是经费下限、r是经费上限

n, m, l, r = map(int, input().strip().split())

#     1 2 3 4 5     目的地
# 1
# 2
# 3
# 4
# 5
#
#出发地

cities = [[0] * n for _ in range(n)]
# print(cities)

count = 0

for _ in range(m):
    start, target, coss = map(int, input().strip().split())
    #出发地与目的地坐标下的元素为两点之间的路费
    cities[start-1][target-1] = coss
    if l <= coss <= r:
        count += 1

print(count)

