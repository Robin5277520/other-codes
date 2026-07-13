import math

target = 11625907.5798
n = 23333333

x = n/2
while x>=0:
    y = n - x
    total = 0 - (x*x)/n * math.log2(x/n) - (y*y)/n * math.log2(y/n)
    x -= 1
    if total-target <= 1:
        break
print(x)

#
# # 请在此输入您的代码
# x = 23333333
# for i in range(10000000,x//2):  # 0出现的次数,小于x/2就能保证1的次数大于0的
#    j=x-i
#    if round((j/x)*(math.log2(j/x))*j+(i/x)*(math.log2(i/x))*i,4)==-11625907.5798:
#      print(i)
#      break