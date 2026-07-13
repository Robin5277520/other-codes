MOD = 10**9 + 7
n = 10000

total = pow(9, n, MOD)

no_3 = pow(8, n, MOD)
no_7 = no_3

no_3_and_7 = pow(7, n, MOD)

final = (total - no_7 - no_3 + no_3_and_7) % MOD

print(final)