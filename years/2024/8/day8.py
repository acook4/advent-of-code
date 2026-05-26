# py day1.py < input1.txt  
# cd "My Stuff"\"Unversioned Code"\"CodeAdvent_2024"

from sys import stdin
import copy

def antinodes(antenna1, antenna2):
    xDiff = antenna2[0] - antenna1[0]
    yDiff = antenna2[1] - antenna1[1]
    antinode1 = [antenna1[0] - xDiff, antenna1[1] - yDiff]
    antinode2 = [antenna2[0] + xDiff, antenna2[1] + yDiff]
    return [antinode1, antinode2]

def stringInsert(str, index, char):
    return str[0:index] + char + str[index+1:]

def inBounds(map, location):
    if location[0] >= len(map) or location[0] < 0 or location[1] >= len(map[0]) or location[1] < 0:
        return False
    return True

def main():
    sum = 0
    origMap = []
    thisLine = stdin.readline().strip()
    antennas = {}
    lineCount = 0
    while thisLine != "":
        print(thisLine)
        origMap.append(thisLine)

        for i in range(len(thisLine)):
            if thisLine[i] != '.':
                if thisLine[i] in antennas:
                    antennas[thisLine[i]].append([lineCount, i])
                else:
                    antennas[thisLine[i]] = [[lineCount, i]]

        lineCount += 1
        thisLine = stdin.readline().strip()
    blankMap = [['.' for j in origMap[0]] for i in origMap]

    for frequency in antennas.values():
        print(frequency)
        for antI in range(len(frequency)):
            for antJ in range(len(frequency)):
                if antI != antJ:
                    print(f'comparing {frequency[antI]} {frequency[antJ]}')
                    [antinode1, antinode2] = antinodes(frequency[antI], frequency[antJ])
                    print(f'found antinodes {antinode1} {antinode2}')

                    if inBounds(blankMap, antinode1):
                        blankMap[antinode1[0]][antinode1[1]] = 'X'
                    if inBounds(blankMap, antinode2):
                        blankMap[antinode2[0]][antinode2[1]] = 'X'
                    # print(stringInsert(param1, param2, param3))
                    # blankMap[antinode1[0]] = stringInsert(blankMap[antinode1[0]], antinode1[1], 'X')
                    
    print(origMap)
    print(blankMap)
    for i in blankMap:
        print(i)
        for j in i:
            if j == 'X':
                sum += 1
    # print(antennas)
    print(sum)
    print(stringInsert('THERE', 2, 'A'))
    print('done processing')

if __name__ == '__main__':
    main()