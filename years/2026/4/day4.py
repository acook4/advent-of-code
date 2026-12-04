# py day4.py < input1.txt
# cd "My Stuff"\git\advent-of-code\years\2026

from sys import stdin
import textwrap

def equalsQ(a, b):
    for index in range(len(b)):
        if a[index] != b[index] and a[index] != '?' and b[index] != '?':
            return False
    return True

def main():
    count = 0

    thisLine = stdin.readline().strip()
    while thisLine != "":
        length = 1
        while length <= len(thisLine):
            splits = textwrap.wrap(thisLine, length)
            print(splits)

            works = True
            for i in range(len(splits) - 1):
                for j in range(1, len(splits)):
                    if not equalsQ(splits[i], splits[j]):
                        works = False
                        break
                if not works:
                    break

            if works:
                print(f'works, incrementing count by {length}')
                count += length
                break
            length += 1

        thisLine = stdin.readline().strip()

    print(count)


if __name__ == '__main__':
    main()