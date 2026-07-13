from datetime import datetime, timedelta

ans = []

play_round = int(input())


for _ in range(play_round):
    start = datetime(1970, 1, 1)
    input_data = input()
    parts = input_data.split()
    input_time = " ".join(parts[:2])
    split_time = 60 * int(parts[2])
    split_seconds = timedelta(seconds=split_time)

    target_time = datetime.strptime(input_time, "%Y-%m-%d %H:%M:%S")

    while start < target_time:
        start += split_seconds
    ans.append(start-split_seconds)
for i in ans:
    print(i)