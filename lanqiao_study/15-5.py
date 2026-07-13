
round_num = int(input())



answer_list = []

for _ in range(round_num):
    n = int(input())
    answer = 0
    if n % 3 == 0:
        answer = 2 * n
    if n % 3 != 0:
        answer = n

    answer_list.append(answer)

for out in answer_list:
    print(out)