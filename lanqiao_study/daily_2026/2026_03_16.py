year = "2023"
month = ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"]
normal_date = ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24",
        "25", "26", "27", "28", "29", "30", "31"]
Feburary_date = ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24",
        "25", "26", "27", "28"]

string = "5 6 8 6 9 1 6 1 2 4 9 1 9 8 2 3 6 4 7 7 5 9 5 0 3 8 7 5 8 1 5 8 6 1 8 3 0 3 7 9 2 7 0 5 8 8 5 7 0 9 9 1 9 4 4 6 8 6 3 3 8 5 1 6 3 4 6 7 0 7 8 2 7 6 8 9 5 6 5 6 1 4 0 1 0 0 9 4 8 0 9 1 2 8 5 0 2 5 3 3"
perfect_string = string.replace(" ","").split()
print(perfect_string)
step = 8
ans = []
for i in range(len(perfect_string) - step + 1):
    digits = perfect_string[i:i+step]
    current_year = digits[0:4]
    current_month = digits[4:6]
    current_date = digits[6:8]
    if current_year == year:
        if current_month in month and current_month != "02":
            if current_date in normal_date:
                ans.append(digits)
        if current_month in month and current_month == "02":
            if current_date in Feburary_date:
                ans.append(digits)
print(len(ans))
                