n, m, t = map(int, input().split())

R = list(map(int, input().split()))[:n]
C = list(map(int, input().split()))[:m]

node_web = [[0] * n for _ in range(m)]

nodes = []
for i in range(t):
    s1, s2, t1, t2 = map(int, input().split())
    nodes.append([s1, s2, t1, t2])
# print(nodes)

# 处理行该如何进行移动
next_row = [-1] * n
sorted_R = sorted([val, i] for  i, val in enumerate(R))
r_map = dict()
for i in range(len(sorted_R)-1):
    current_val, current_idx = sorted_R[i]
    next_val, next_idx = sorted_R[i+1]
    r_map[current_val] = next_idx
# 给next_row列表赋值，表示下一行应该怎么走
for r in range(n):
    if R[r] in r_map:
        next_row[r] = r_map[R[r]]

# 处理列该如何进行移动
next_col = [-1]*m
sorted_C = sorted([val, i] for i, val in enumerate(C))
c_map = dict()
for i in range(len(sorted_C)-1):
    current_val, current_idx = sorted_C[i]
    next_val, next_idx = sorted_C[i+1]
    c_map[current_val] = next_idx
for c in range(m):
    if C[m] in c_map:
        next_col[c] = c_map[C[c]]


res = []
# for _ in range(t):
#

#
#
#
# def count_score(node):
#     global nodes
#






