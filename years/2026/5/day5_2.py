# py day5.py < input1.txt
# cd "My Stuff"\git\advent-of-code\years\2026

from sys import stdin
import re
import math

uniqueAnswers = []
buttons = []


def main():
    global uniqueAnswers
    global buttons
    
    thisLine = stdin.readline().strip()
    thisLine = re.sub(" ", "", thisLine)
    thisLine = re.sub("]", "", thisLine)
    buttons = thisLine.split("[")
    buttons.pop(0)
    print(buttons)

    answersQ = [0]

    while len(answersQ) > 0:
        origNum = answersQ.pop()
        for nextButton in buttons:
            curNum = origNum
            potentialNum = 0
                
            if '*' in nextButton:
                potentialNum = curNum * int(nextButton[1])
            elif '/' in nextButton:
                potentialNum = int(math.floor(curNum / int(nextButton[1])))
            elif '>' in nextButton:
                potentialNum = int(re.sub(nextButton[0], nextButton[3], str(curNum)))
            elif 'oct' == nextButton:
                potentialNum = int(oct(curNum)[2:])
            elif 'bksp' == nextButton:
                potentialNum = int(math.floor(curNum / 10))
            else:
                if curNum == 0:
                    potentialNum = int(nextButton)
                else:
                    potentialNum = curNum * 10 + int(nextButton)
        
            if potentialNum < 10000:
                curNum = potentialNum
        
            if curNum not in uniqueAnswers:
                uniqueAnswers.append(curNum)
                answersQ.append(curNum)
                print(f'uniquely added {curNum}')

    print(uniqueAnswers)

    sum = 0
    for a in uniqueAnswers:
        sum += a
    print(sum)


if __name__ == "__main__":
    main()