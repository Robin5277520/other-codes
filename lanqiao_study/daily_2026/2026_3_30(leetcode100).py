# class Solution(object):
#     def twoSum(self, nums, target):
#         for i in range(len(nums)):
#             for j in range(i+1,len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]
# from torchgen.model import Return

# nums = map(int, input().split(','))
# ans = []
# count = 1
# sorted_nums = sorted(nums)
# print(sorted_nums)
# for i in range(len(sorted_nums) - 1):
#     if sorted_nums[i] == sorted_nums[i + 1]:
#         continue
#     if sorted_nums[i] +1 == sorted_nums[i + 1]:
#         count += 1
#         print(count)
#     else:
#         ans.append(count)
#         count = 1
#         continue

# s = "cbaebabacd"
# p = "abc"
# ans = []
# for left in range(len(s) - len(p)+1):
#     print("开始循环")
#     current = []
#     right = left + len(p) - 1
#     for mid in range(left, right+1):
#         current.append(s[mid])
#     print(current)
#     if sorted(current) == sorted(p):
#         ans.append(left)
#     else:
#         continue
# print(ans)



# ans = []
#
# def zhong(root):
#     global ans
#     if not root:
#         return
#     zhong(root.left)
#     ans.append(root.val)
#     zhong(root.right)
# print(ans)
# if len(ans) % 2 == 0:
#     print("false")
#
# left = []
# right = []
# for i in range(len(ans) // 2):
#     left.append(ans[i])
#     right.append(ans[len(ans) - i - 1])
# if left == right:
#     print("true")
#
#
