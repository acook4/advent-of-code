# py day7.py < input1.txt
# cd "My Stuff"\git\advent-of-code\years\2026

from sys import stdin
import re
import math

def main():
    locations = {}
    instructions = []

    thisLine = stdin.readline().strip()
    while thisLine != "":
        if "is at" in thisLine:
            split = thisLine.split(" ")
            key = split[0]
            coords = [int(c) for c in split[3].split(",")]
            print(f'adding {coords}')
            locations[key] = coords
        else:
            instructions.append(thisLine)

        thisLine = stdin.readline().strip()

    print(locations)
    print(instructions)

    index = 0
    found = False
    while not found:
        i = instructions.pop(index)
        
        if "between" in i:
            split = i.split(" ")
            loc1 = split[3]
            loc2 = split[5]
            if loc1 in locations and loc2 in locations:
                loc1 = locations[loc1]
                loc2 = locations[loc2]
                newThing = [int(abs(loc1[0] + loc2[0]) / 2), int(abs(loc1[1] + loc2[1]) / 2)]
                print(f'adding {split[0]}: {newThing}')
                locations[split[0]] = newThing
                if split[0] == 'SHOVEL':
                    found = True
            else:
                instructions.append(i)
        else:
            split = i.split(" ")
            key = split[0]
            loc = split[4]
            if loc in locations:
                diff = split[2].split(",")
                print(f'diff {diff}')
                xDiff = int(diff[0][1:])
                yDiff = int(diff[1][1:])
                xDiff = xDiff if diff[0][0] == '+' else -xDiff
                yDiff = yDiff if diff[1][0] == '+' else -yDiff
                refLoc = locations[loc]
                newThing = [refLoc[0] + xDiff, refLoc[1] + yDiff]
                print(f'adding {key}: {newThing}')
                locations[key] = newThing
                if key == 'SHOVEL':
                    found = True
            else:
                instructions.append(i)
            # print(f'losing {i}')

    print(locations)
    print(instructions)

    print(f'{locations['SHOVEL'][0]},{locations['SHOVEL'][1]}')

if __name__ == "__main__":
    main()