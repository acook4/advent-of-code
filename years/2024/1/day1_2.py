# py day1_2.py < input1.txt  

from sys import stdin

arr1 = []
arr2 = []
dict2 = {}


thisLine = stdin.readline().strip()
while thisLine != "":
    print(thisLine)
    split = thisLine.split(" ")
    arr1.append(int(split[0]))
    print(f'arr1 {split[0]}')
    val2 = int(split[3])
    if val2 in dict2:
        dict2[val2] = dict2[val2] + 1
    else:
        dict2[val2] = 1

    thisLine = stdin.readline().strip()

arr1.sort()
arr2.sort()

sum = 0

for i in range(0, len(arr1)):
    if arr1[i] in dict2:
        sum += arr1[i] * dict2[arr1[i]]

print(sum)