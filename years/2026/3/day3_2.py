# py day3.py < input1.txt
# cd "My Stuff"\git\advent-of-code\years\2026

from sys import stdin

theMap = []
count = 0

thisLine = stdin.readline().strip()
while thisLine != "":

    theMap.append(list(thisLine))
    thisLine = stdin.readline().strip()

# for y in range(len(theMap)):
#     print(theMap[y])

for y in range(len(theMap)):
    for x in range(len(theMap[y])):
        if theMap[y][x] == '#':
            y2 = y
            x2 = x
            for y2 in range(y, len(theMap)):
                for x2 in range(x, len(theMap[y2])):
                    # print(f'{x2}{y2}')
                    if y2 == y and x2 == x:
                        continue
                    if theMap[y2][x2] == '#':
                        #found the second point of the square. find the diff and extrapolate the other two points
                        yDiff = y2 - y
                        xDiff = x2 - x

                        y3 = y + xDiff
                        x3 = x - yDiff

                        y4 = y2 + xDiff
                        x4 = x2 - yDiff

                        if x3 not in range(len(theMap[y])) or y3 not in range(len(theMap)):
                            # print(f'x3 invalid')
                            continue
                        if x4 not in range(len(theMap[y])) or y4 not in range(len(theMap)):
                            # print(f'x4 invalid')
                            continue

                        if xDiff == 0 and yDiff > 0:
                            # this program operates on finding an edge of the square and extrapolating the other two edges.
                            # for squares parallel to the grid, the first edge to be found is always the top one.
                            # this if block covers the case where we encounter the edge of that square facing right, and prevents it from being counted again.
                            continue

                        if theMap[y3][x3] == '#' and theMap[y4][x4] == '#':
                            print(f'actually found')
                            print(f'{x}{y}')
                            print(f'{x2}{y2}')
                            print(f'{x3}{y3}')
                            print(f'{x4}{y4}')
                            print(f'xDiff {xDiff} yDiff {yDiff}')
                            count += 1

print(count)
