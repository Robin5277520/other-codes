from datetime import datetime, timedelta

t = int(input())
base = datetime(1970, 1, 1)

final_answer = []

for _ in range(t):
    line = input().strip()
    # 将行分割成三部分：日期、时间、X
    date_part, time_part, X_str = line.split()
    X = int(X_str)

    # 合并日期和时间部分
    full_time_str = f"{date_part} {time_part}"

    # 解析时间
    target_time = datetime.strptime(full_time_str, "%Y-%m-%d %H:%M:%S")

    # 计算分钟差
    delta = target_time - base
    total_minutes = int(delta.total_seconds() // 60)

    # 计算最近闹铃
    last_alarm = (total_minutes // X) * X

    # 转换回时间格式
    result_time = base + timedelta(minutes=last_alarm)
    final_answer.append(result_time.strftime("%Y-%m-%d %H:%M:%S"))


for answer in final_answer:
    print(answer)


































# start_year = 1970
# start_month = 1
# start_day = 1
# start_hour = 0
# start_minuit = 0
# start_second = 0
#
# get_round = int(input())
#
# gap_time_list = []
#
# for _ in range(get_round):
#
#     get_char = input()
#
#     big, small, X = get_char.split()
#
#     get_year, get_month, get_day = big.split('-')
#     year = int(get_year)
#     month = int(get_month)
#     day = int(get_day)
#
#     get_hour, get_minuit, get_second = small.split(':')
#     hour = int(get_hour)
#     minuit = int(get_minuit)
#     second = int(get_second)
#
#
#     gap_miniut = minuit - start_minuit
#     gap_hour = hour - start_hour
#     gap_day = day - start_day
#     gap_month = month - start_month
#     gap_year = year - start_year
#
#     gap_time = gap_miniut + (gap_hour*60) + (gap_day*24*60)
#
#     match month:
#         case 1 :
#             gap_time_month = 0
#         case 2:
#             gap_time_month = 31 * 24 * 60
#         case 3:
#             gap_time_month = 60 * 24 * 60
#         case 4:
#             gap_time_month = 91 * 24 * 60
#         case 5:
#             gap_time_month = 121 * 24 * 60
#         case 6:
#             gap_time_month = 152 * 24 * 60
#         case 7:
#             gap_time_month = 182 * 24 * 60
#         case 8:
#             gap_time_month = 213 * 24 * 60
#         case 9:
#             gap_time_month = 244 * 24 * 60
#         case 10:
#             gap_time_month = 274 * 24 * 60
#         case 11:
#             gap_time_month = 305 * 24 * 60
#         case 12:
#             gap_time_month = 335 * 24 * 60
#
#
#     def is_lunar_year(y):
#         if y % 4 != 0:
#             return False
#         elif y % 100 != 0:
#             return True
#         else:
#             return y % 400 == 0
#
#
#     if not is_lunar_year(year):
#         if year < 1973:
#             gap_time_year = gap_year * 365 * 24 * 60
#         else:
#             lunar_year = (year - 1972 - 1) // 4 + 1
#             gap_time_year = (lunar_year * 366 + (year - start_year - lunar_year) * 365) * 24 * 60
#         if month >= 3:
#             gap_time_month = gap_time_month - (24 * 60)
#
#         gap_time += gap_time_month + gap_time_year
#
#     gap_time_list.append(gap_time)
#
#
# def minutes_to_time(total_minutes):
#     # 从1970-01-01 00:00:00（纪元时间）开始
#     base_time = datetime(1970, 1, 1)
#
#     # 加上总分钟数
#     result_time = base_time + timedelta(minutes=total_minutes)
#
#     # 格式化为字符串
#     return result_time.strftime("%Y-%m-%d %H:%M:%S")
#
#
# for time in gap_time_list:
#     X = int(X)
#     bell_ring = time // X
#     pass_time = bell_ring * X
#     present_time = minutes_to_time(pass_time)
#
#     print(present_time)
