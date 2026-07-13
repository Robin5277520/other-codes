start = 2000
end_year = 2000000

def judge_year(year):
    if (year%4 == 0 and year%100 !=0) or year%400 == 0:
        return  True
    else:
        return False

def judge_feburary(month, judge):
    if month == 2:
        if judge:
            return 29
        else:
            return 28

def judge_other_months(month):
    small_months = [4, 6, 9, 11]
    big_months = [1, 3, 5, 7, 8, 10, 12]
    if month in small_months:
        return 30
    if month in big_months:
        return 31

def main():
    ans = 0
    for year in range(2000, 2000000):
        for month in range(1, 13):
            if month == 2:
                for day in range(1, judge_feburary(2, judge_year(year))+1):
                    if year % month == 0 and year % day == 0:
                        ans += 1
            if month != 2:
                for day in range(1, judge_other_months(month)+1):
                    if year % month == 0 and year % day == 0:
                        ans += 1
    print(ans+1)

if __name__ == "__main__":
    main()
