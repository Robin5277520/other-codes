close_pattern = {}
# close_pattern[1]=close_pattern[2]=close_pattern[3]=close_pattern[5]=close_pattern[7] = 0
for key in [1, 2, 3, 5, 7,]:
    close_pattern[key] = 0
# close_pattern[4]=close_pattern[6]=close_pattern[9] = 1
for key in [0, 4, 6, 9]:
    close_pattern[key] = 1
close_pattern[8] = 2


def split_numbers(num):
    db = []
    numbers = num
    if numbers == 0:
        db.append(0)
    while numbers > 0:
        number = numbers % 10
        db.append(number)
        numbers = numbers//10
    return db

def calculate_pattern(db):
    score = 0
    for i in db:
        score += close_pattern[i]
    return score

def main():
    m = int(input())
    num_list = list(map(int, input().split()))
    for i in range(m):
        for j in range(i+1, m):
            if calculate_pattern(split_numbers(num_list[i])) > calculate_pattern(split_numbers(num_list[j])):
                num_list[i], num_list[j] = num_list[j], num_list[i]
            if calculate_pattern(split_numbers(num_list[i])) == calculate_pattern(split_numbers(num_list[j])):
                if num_list[i] > num_list[j]:
                    num_list[i], num_list[j] = num_list[j], num_list[i]
    print(' '.join(str(num) for num in num_list))

if __name__ == '__main__':
    main()