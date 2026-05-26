from sys import stdin
import re

totalResult = 0
iters = 0
copiesDict = {-1: 0}
#print(stdin.readline())
thisLine = stdin.readline()
while thisLine != "":
    
    result = 0

    lineSplit = thisLine.split("|")
    yourCards = lineSplit[1].strip()
    winningCards = lineSplit[0].split(":")[1].strip()
    modded = re.sub(" +", " ", lineSplit[0])
    cardNum = int(modded.split(":")[0].split(" ")[1])
    print(cardNum)

    if cardNum not in copiesDict:
        copiesDict[cardNum] = 1
    #print("win: " + winningCards)
    #print("yours: " + yourCards)

    yourCards = re.sub(" +", " ", yourCards)
    winningCards = re.sub(" +", " ", winningCards)
    yourNums = yourCards.split(" ")
    yourNums = list(set(yourNums))
    winningNums = winningCards.split(" ")
    winningNums = list(set(winningNums))

    matches = ""
    for i in winningNums:
        for j in yourNums:
            if i == j:
                result += 1
                matches += i + " "
    
    #print("cardNum: " + str(cardNum) + " result: " + str(result))
    for i in range(cardNum+1,cardNum+result+1):
        if i not in copiesDict:
            copiesDict[i] = 1
        copiesDict[i] += copiesDict[cardNum]
    
    for key in copiesDict:    
        print("cardNum: " + str(key) + " copies: " + str(copiesDict[key]))
    #print("matches: " + matches + " result: " + str(result))
    totalResult += result
    thisLine = stdin.readline()
    iters += 1
#print(totalResult)
totalCopies = 0
for key in copiesDict:
    totalCopies += copiesDict[key]
    print("cardNum: " + str(key) + " copies: " + str(copiesDict[key]))
print(totalCopies)
#print(iters)
    