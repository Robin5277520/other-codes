class TreeNode:

    #初始化为 0、None、None
    def __init__(self ,id ,value = 0, left = None, right = None):
        self.id = id
        self.value = value
        self.left = left
        self.right = right

# Nodes = []
node_dict = {}

def create_node(id, num):

    treeNode = TreeNode(id, num)
    node_dict[id] = treeNode

def add_lines(father, son):
    if father.left is None:
        father.left = son
    elif father.right is None:
        father.right = son
    else:
        print("该节点已满员")


ans = 0
def judge_ans_nodes(root, root_value):
    global ans

    if root is None:
        return

    # if root.left is not None:
    #     if root.left.value < root.value and root.value % root.left.value != 0:
    #         ans += 1
    #     judge_ans_nodes(root.left)
    #
    # if root.right is not None:
    #     if root.right.value < root.value and root.value % root.right.value != 0:
    #         ans += 1
    #     judge_ans_nodes(root.right)
    if root.value != root_value:
        if root.value < root_value and root_value % root.value != 0:
            ans += 1
    judge_ans_nodes(root.left, root_value)
    judge_ans_nodes(root.right, root_value)

def main():
    node_num, root_id = map(int, input().split())
    numbers = [int(num) for num in input().split()]

    for i in range(node_num):
        create_node(i+1, numbers[i])

    # print(node_num, root_id)
    # print(numbers)

    for _ in range(node_num -1):
        father, son = map(int, input().split())
        add_lines(node_dict[father], node_dict[son])

    total_ans = 0  # 存储所有节点的统计和
    for node_id in node_dict:  # 遍历所有节点ID（1~6）
        global ans
        ans = 0  # 每次统计前重置ans为0
        # 把当前节点作为根，传入节点对象和节点值
        judge_ans_nodes(node_dict[node_id], node_dict[node_id].value)
        total_ans += ans  # 累加当前节点的统计结果


    print(total_ans)


if __name__ == '__main__':
    main()