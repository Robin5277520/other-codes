nums = [5,4,-1,7,8]

n = len(nums)
db = [nums[0]] + [0] * (n - 1)
for i in range(1, n):
    db[i] = max(nums[i], db[i - 1] + nums[i])
    print(db)

print(max(db))