pick_round = int(input())

answer = []


def judge(pick_team, soldier):
    min_count = 0
    is_able_count = 0

    for j in soldier:
        is_able_count += j[1] / 3
    if is_able_count < pick_team:
        return  -1

    for i in soldier:
        if i[1] < 2:
            min_count += i[1]
        else:
            min_count += 2
    min_count += pick_team
    return min_count


for _ in range(pick_round):
    soldier = []
    # 小队总数    要挑选的小队数
    total_team, pick_team = map(int, input().strip().split())
    for _ in range(total_team):
    #    小队职业   小队士兵数量
        job_flag, soldiers = map(int, input().strip().split())
        soldier.append([job_flag, soldiers])

    answer.append(judge(pick_team, soldier))
for answers in answer:
    print(answers)