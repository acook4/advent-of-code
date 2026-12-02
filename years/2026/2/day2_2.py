# py day2.py < input1.txt
# cd "My Stuff"\git\advent-of-code\years\2026

from sys import stdin

dial = 50
sum = 0

nums = dict()

program = list(stdin.readline().strip())

pattern = list('roygbv')

print(program)
print(pattern)
last = 'r'
distance = 0

while len(program) > 0:
    # determine the next viable instruction
    distance_increment = 0

    if last in program:
        curr = program.pop(program.index(last))
        print(f'now on {curr}')
        distance_increment += 6
    else:
        index = pattern.index(last) - 1
        while True:
            if index < 0:
                index = 5
            pattern_index = pattern[index]
            if pattern_index in program:
                curr = program.pop(program.index(pattern_index))
                print(f'now on {curr}')
                if index > pattern.index(last):
                    distance_increment += index - pattern.index(last)
                elif curr == last:
                    distance_increment += 6
                else:
                    distance_increment += (6 - pattern.index(last)) + index
                break
            index -= 1
            

    # curr = program.pop(0)
    

    # distance_increment = 0

    # if not last:
    #     distance_increment += pattern.index(curr) + 1
    # else:
    #     if pattern.index(curr) > pattern.index(last):
    #         distance_increment += pattern.index(curr) - pattern.index(last)
    #     elif curr == last:
    #         distance_increment += 6
    #     else:
    #         distance_increment += (6 - pattern.index(last)) + pattern.index(curr)

    print(f'distance incrementing by {distance_increment}')
    distance += distance_increment
    last = curr

print(distance)
print(curr)
print(last)
