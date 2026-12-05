# py day5.py < input1.txt
# cd "My Stuff"\git\advent-of-code\years\2026

from sys import stdin
import re
import math

uniqueAnswers = []
buttons = []

def rec(pressesRemaining, curNum, nextButton):
    global uniqueAnswers
    global buttons
    
    if '*' in nextButton:
        curNum *= int(nextButton[1])
    elif '/' in nextButton:
        curNum = int(math.floor(curNum / int(nextButton[1])))
    elif '>' in nextButton:
        curNum = int(re.sub(nextButton[0], nextButton[3], str(curNum)))
    elif 'oct' == nextButton:
        curNum = int(oct(curNum)[2:])
    elif 'bksp' == nextButton:
        curNum = int(math.floor(curNum / 10))
    else:
        if curNum == 0:
            curNum = int(nextButton)
        else:
            curNum = curNum * 10 + int(nextButton)

    if curNum not in uniqueAnswers:
        uniqueAnswers.append(curNum)

    if pressesRemaining > 1:
        for b in buttons:
            rec(pressesRemaining - 1, curNum, b)


def main():
    global uniqueAnswers
    global buttons
    
    thisLine = stdin.readline().strip()
    thisLine = re.sub(" ", "", thisLine)
    thisLine = re.sub("]", "", thisLine)
    buttons = thisLine.split("[")
    buttons.pop(0)
    print(buttons)

    for b in buttons:
        rec(3, 0, b)

    print(uniqueAnswers)

    sum = 0
    for a in uniqueAnswers:
        sum += a
    print(sum)


if __name__ == "__main__":
    main()