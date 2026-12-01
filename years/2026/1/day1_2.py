# py day1.py < input1.txt
# cd "My Stuff"\git\advent-of-code\years\2026

from sys import stdin

dial = 50
sum = 0

nums = dict()

thisLine = stdin.readline().strip()
while thisLine != "":

    num = int(thisLine)

    if num in nums:
        nums[num] += 1
    else:
        nums[num] = 0
    thisLine = stdin.readline().strip()

lowest = [-1,-1,-1]
leastCommon = [0,0,0]

for key, value in nums.items():
    if value <= lowest[0] or lowest[0] == -1:
        lowest[0] = value
        leastCommon[0] = key

for key, value in nums.items():
    if (value <= lowest[1] or lowest[1] == -1) and key not in leastCommon:
        lowest[1] = value
        leastCommon[1] = key

for key, value in nums.items():
    if (value <= lowest[2] or lowest[2] == -1) and key not in leastCommon:
        lowest[2] = value
        leastCommon[2] = key

print(nums)
print(leastCommon[0])
print(leastCommon[1])
print(leastCommon[2])
print(leastCommon[0] * leastCommon[1] * leastCommon[2])