# py day1.py < input1.txt
# cd "My Stuff"\"Unversioned Code"\"CodeAdvent_2025"

from sys import stdin

dial = 50
sum = 0

thisLine = stdin.readline().strip()
while thisLine != "":

    dir = thisLine[0]
    num = int(thisLine[1:])
    print(f'dir {dir} num {num}')

    if dir == 'R':
        while num > 0:
            dial += 1
            if dial == 100:
                dial = 0
                sum += 1
            num -= 1
    elif dir == 'L':
        while num > 0:
            dial -= 1
            if dial == -1:
                dial = 99
            if dial == 0:
                sum += 1
            num -= 1
    print(f'dial {dial}')
    # if dial == 0:
    #     sum += 1
    thisLine = stdin.readline().strip()



print(sum)