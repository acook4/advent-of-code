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

highest = [0,0,0]
mostCommon = [0,0,0]

for key, value in nums.items():
    if value >= highest[0]:
        highest[0] = value
        mostCommon[0] = key

for key, value in nums.items():
    if value >= highest[1] and key not in mostCommon:
        highest[1] = value
        mostCommon[1] = key

for key, value in nums.items():
    if value >= highest[2] and key not in mostCommon:
        highest[2] = value
        mostCommon[2] = key

print(nums)
print(mostCommon[0])
print(mostCommon[1])
print(mostCommon[2])
print(mostCommon[0] * mostCommon[1] * mostCommon[2])