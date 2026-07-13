ans = 0
for i in range(1, 100000000):
    db = []
    if len(str(i)) % 2 == 0:
        for j in str(i):
            db.append(int(j))
        if sum(db[:len(db) // 2]) == sum(db[len(db) // 2:]):
            ans += 1
print(ans)