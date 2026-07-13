import math
X_MAX = 343720
Y_MAX = 233333

fist_location = (0, 233333)
fist_speed = (15, 17)
# print(fist_location[1])
ans = 0
"""
       ↑
233333 |----------------③------------------|
       |                                   |
       |                                   |
       ④                                  ②
       |                                   |
       |                                   |
     0 |----------------①------------------|----->
                                          343720
"""

# # 确认当前位于哪条线上的方法
# def location_confirm(current_location):
#     location = "None"
#     if current_location[0] == 0 and current_location[1] != 0 and current_location[1] != 343720:
#         location = "one"
#     if current_location[0] == 233333 and current_location[1] != 0 and current_location[1] != 343720:
#         location = "three"
#     if current_location[1] == 0 and current_location[0] != 0 and current_location[1] != 233333:
#         location = "four"
#     if current_location[1] == 343720 and current_location[0] != 0 and current_location[1] != 233333:
#         location = "two"
#     if current_location == (0, 0) or current_location == (343720, 0) or current_location == (343720, 233333):
#         location = "top_point"
#     if current_location == (0, 233333):
#         location = "destination"
#     return location
#
# def rolling(current_location, current_speed):
#     if current_location[0]!=0 or current_location[0]!=233333 or current_location[1]!=0 or current_location[1]!=343720:
#
#
# # 第一步，确定当前位置，随后确定下一步的速度
# def next_speed(current_location, current_speed):
#     if location_confirm(current_location) == "one" or location_confirm(current_location) == "three":
#         # 判定当前位于X轴上或Y=233333(不在原点或目标点位)时，Fx不变，Fy变为反向
#         current_speed[1] = -current_speed[1]
#     if location_confirm(current_location) == "two" or location_confirm(current_location) == "four":
#         # 判定当前位于Y轴上或X=343720(不在最右下角或目标点位)时，Fx变为反向，Fy不变
#         current_speed[0]  = -current_speed[0]
#     if location_confirm(current_location) == "top_point":
#         # 判定当前位于顶点时，速度全部取反
#         current_speed[0], current_speed[1] = -current_speed[0], -current_speed[1]
#     if location_confirm(current_location) == "destination":
#         # 判定当前位于终点时，速度全部取零（停下）
#         current_speed = (0, 0)
#     return current_speed
#
# # 第二步，发车，确定下一个位置
# def next_location(current_location, current_speed):
#     # using_time = 0
#     moving_x = 0
#     moving_y = 0
#     if location_confirm(current_location) == "one" or location_confirm(current_location) == "three":
#         if current_location[0] !=




while True:
    if X_MAX / Y_MAX < 15 / 17:
        X_MAX += 343720
    elif X_MAX / Y_MAX > 15 / 17:
        Y_MAX += 233333
    else:
        ans = 2 * math.sqrt(X_MAX**2 + Y_MAX**2)
        print(f"{ans:.2f}")
        break












