num_2 = 0
num_4 = 0

count = 0

for i in range(2024):
    result_2 = 0
    result_4 = 0

    num_2 = format(i, 'b')
    for j in num_2:
        result_2 += int(j)

    if i == 0:
        result_4 = 0
    else:
        replace = i

        digit = []

        while replace > 0:
            remember = replace % 4
            digit.append(str(remember))
            replace = replace // 4
        num_4 = ''.join(reversed(digit))

        for j in num_4:
            result_4 += int(j)
        if result_2 == result_4:
            count += 1

print(count)




