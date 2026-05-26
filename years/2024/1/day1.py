# py day1.py < input1.txt  

from sys import stdin

arr1 = []
arr2 = []


thisLine = stdin.readline().strip()
while thisLine != "":
    print(thisLine)
    split = thisLine.split(" ")
    arr1.append(int(split[0]))
    print(f'arr1 {split[0]}')
    arr2.append(int(split[3]))
    print(f'arr2 {split[3]}')

    thisLine = stdin.readline().strip()

arr1.sort()
arr2.sort()

sum = 0

for i in range(0, len(arr1)):
    sum += abs(arr2[i] - arr1[i])

print(sum)