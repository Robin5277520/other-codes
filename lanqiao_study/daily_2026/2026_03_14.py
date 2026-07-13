def load_data(file_path):
    with open("file_path", "r", encoding="utf-8") as f:
        time_data = []
        for line in f:
            line = line.strip()
            if line:
                year, month, day, hour, minute, second = map(int, line.split())
                row_data = (year, month, day, hour, minute, second)
                time_data.append(row_data)
        return time_data
                # month = line[5:7].strip()
                # day = line[9:11].strip()
                # hour = line[12:14].strip()
                # minute = line[15:17].strip()
                # second = line[18:19].strip()

def group_by_date(time_data):
    date_dict = {}
    for record in time_data:
        year, month, day, hour, minute, second = time_data
        date_key = (year, month, day)
        #如果字典里没有这一天的分组，就以这一天的日期为键创建一个分组
        if date_key not in date_dict:
            date_dict[date_key] = []
        #将当前打卡记录放进属于自己的日期分组
        date_dict[date_key].append(record)

    #将该字典的键排序后赋值给一个过度值
    sorted_date = sorted(date_dict.keys())
    group_list = [date_dict[date] for date in sorted_date]
    return group_list

def calculate_each_day_second(day):
    time = []
    for i in day:
        hour, minute, second = i
        data = (hour, minute, second)
        time.append(data)
    sort_time = sorted(time)
    










