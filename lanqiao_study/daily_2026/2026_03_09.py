# def ten_judge(num):
#     judge = num
#     cage = []
#     while num != 0:
#         digit = num % 10
#         cage.append(digit)
#         num = num // 10
#     if judge % sum(cage) == 0:
#         return True
#     else:
#         return False
# def eight_judge(num):
#     judge = num
#     cage = []
#     while num != 0:
#         digit = num % 8
#         cage.append(digit)
#         num = num // 8
#     if judge % sum(cage) == 0:
#         return True
#     else:
#         return False
# def sixteen_judge(num):
#     judge = num
#     cage = []
#     while num != 0:
#         digit = num % 16
#         cage.append(digit)
#         num = num // 16
#     if judge % sum(cage) == 0:
#         return True
#     else:
#         return False
#
#
#
def judge(num, mod):
    cage = []
    number = num
    while num != 0:
        digit = num % mod
        cage.append(digit)
        num = num // mod
    return number % sum(cage) == 0


def main():
    i = 1
    count = 0
    target = 2023
    while True:
        if judge(i, 2) and judge(i, 8) and judge(i, 10) and judge(i, 16):

            count += 1
            if count == target:
                break
        i += 1

    print(i)

if __name__ == "__main__":
    main()