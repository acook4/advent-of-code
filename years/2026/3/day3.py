# py day3.py < input1.txt
# cd "My Stuff"\git\advent-of-code\years\2026

from sys import stdin

theMap = []
count = 0

thisLine = stdin.readline().strip()
while thisLine != "":

    theMap.append(list(thisLine))
    thisLine = stdin.readline().strip()

for y in range(len(theMap)):
    print(theMap[y])
    for x in range(len(theMap[y])):
        if theMap[y][x] == '#':
            curY = y + 1
            curX = x + 1
            while curY < len(theMap) and curX < len(theMap[y]):
                if theMap[curY][curX] == '#':
                    if theMap[curY][x] == '#' and theMap[y][curX] == '#':
                        count += 1
                curY += 1
                curX += 1

print(count)
