
#两个人的石头数量
stone_num = int(input())

lan = []
qiao = []
travel_list = []

#初始化选择石头顺序，刚开始是小蓝先
lan_round = True
qiao_round = False

def judge_ys(stone):
    target = {'0', '2', '4'}
    stone_str = str(stone)
    for i in stone_str:
        if i in target:
            return True
    return False
# print(judge_ys(24))

#将两个人的石头的数字放入各自的列里
lan_stone = input().strip()
lan = list(map(int, lan_stone.split()))

qiao_stone = input().strip()
qiao = list(map(int, qiao_stone.split()))

pointer = 0

for _ in range(stone_num):

    #小蓝抽石头回合：
    if lan_round and pointer < stone_num:
        if judge_ys(lan[pointer]):
            #合格的石头入列，序号往下走，交换选择顺序
            travel_list.append(lan[pointer])
            pointer += 1
            lan_round = False
            qiao_round = True
        else:
            #如果石头不合格，则直接增加序号
            pointer += 1
    #小桥抽石头回合：
    elif qiao_round and pointer < stone_num:
        if judge_ys(qiao[pointer]):
            travel_list.append(qiao[pointer])
            pointer += 1
            lan_round = True
            qiao_round = False
        else:
            pointer += 1

print(len(travel_list))