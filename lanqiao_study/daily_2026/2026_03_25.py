node_number = int(input())

tree_graph = [[0] * node_number for _ in range(node_number)]

node_data = list(map(int, input().split()))[:node_number]

connecting_situation = list(map(int, input().split()))[:node_number]
for i, j in enumerate(connecting_situation):
    if j == -1:
        tree_graph[i][0] = 0
    else:
        tree_graph[i][j] = 1
        tree_graph[j][i] = 1

ans = []
for i in range(len(tree_graph)):        # 遍历每一行（拿到行号 i）
    for j in range(len(tree_graph[i])):
        # 判断为0（不相连）后，累加两值的异或值，随后将两节点置为1（相连）
        if i != j and tree_graph[i][j] == 0:
            ans.append(node_data[i] ^ node_data[j])
            tree_graph[i][j] = 1
            tree_graph[j][i] = 1

print(max(ans))