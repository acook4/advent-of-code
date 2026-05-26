from sys import stdin
import util
import time

map = []
distMap = []
checkedLeft = []
checkedRight = []
highestDist = 0

line = stdin.readline().strip()
si = 0
sj = 0
while line != "":
    distMap.append([-1 for i in range(len(line))])
    checkedLeft.append([False for i in range(len(line))])
    checkedRight.append([False for i in range(len(line))])
    try:
        sj = int(line.index("S"))
        si = len(map)
    except ValueError:
        print("no S")
    map.append(line)
    line = stdin.readline().strip()

leftCurrI = si
leftCurrJ = sj

rightCurrI = si
rightCurrJ = sj

lastDistLeft = 0
lastDistRight = 0

firstIter = True

while (not checkedRight[leftCurrI][leftCurrJ]) and (not checkedLeft[rightCurrI][rightCurrJ]):
    #redundant but will cause it to rbeak if already set as 0
    #distMap[si][sj] = 0
    checkedLeft[leftCurrI][leftCurrJ] = True
    checkedRight[rightCurrI][rightCurrJ] = True
    

    leftPipe = map[leftCurrI][leftCurrJ]
    rightPipe = map[rightCurrI][rightCurrJ]
    #assign left first
    dirTaken = ""
    temp = ""

    lastDistLeft += 1

    print(f'left pipe {leftPipe} leftcurrI {leftCurrI} leftcurrJ {leftCurrJ} actual {map[leftCurrI][leftCurrJ]}')

    if leftCurrJ != 0 and util.canConnect(leftPipe,map[leftCurrI][leftCurrJ-1],"W") and not checkedLeft[leftCurrI][leftCurrJ-1]:
        checkedLeft[leftCurrI][leftCurrJ-1] = True
        leftCurrI = leftCurrI
        leftCurrJ = leftCurrJ-1
        dirTaken = "W"
    elif leftCurrJ != len(map[0])-1 and util.canConnect(leftPipe,map[leftCurrI][leftCurrJ+1], "E") and not checkedLeft[leftCurrI][leftCurrJ+1]:
        checkedLeft[leftCurrI][leftCurrJ+1] = True
        leftCurrI = leftCurrI
        leftCurrJ = leftCurrJ+1    
        dirTaken = "E"
    elif leftCurrI != 0 and util.canConnect(leftPipe,map[leftCurrI-1][leftCurrJ], "N") and not checkedLeft[leftCurrI-1][leftCurrJ]:
        checkedLeft[leftCurrI-1][leftCurrJ] = True
        leftCurrI = leftCurrI-1
        leftCurrJ = leftCurrJ    
        dirTaken = "N"
    elif leftCurrI != len(map)-1 and util.canConnect(leftPipe,map[leftCurrI+1][leftCurrJ], "S") and not checkedLeft[leftCurrI+1][leftCurrJ]:
        checkedLeft[leftCurrI+1][leftCurrJ] = True
        leftCurrI = leftCurrI+1
        leftCurrJ = leftCurrJ    
        dirTaken = "S"
    print("left taken " + dirTaken)

    lastLeftTaken = [leftCurrI,leftCurrJ] if firstIter else 0

    distMap[rightCurrI][rightCurrJ] = lastDistRight

    lastDistRight += 1
    if rightCurrJ != 0 and util.canConnect(rightPipe,map[rightCurrI][rightCurrJ-1],"W") and lastLeftTaken != [rightCurrI, rightCurrJ-1] and not checkedRight[rightCurrI][rightCurrJ-1]:
        checkedRight[rightCurrI][rightCurrJ-1] = True
        rightCurrI = rightCurrI
        rightCurrJ = rightCurrJ-1
        temp = "W"
    elif rightCurrJ != len(map[0])-1 and util.canConnect(rightPipe,map[rightCurrI][rightCurrJ+1], "E") and lastLeftTaken != [rightCurrI, rightCurrJ+1] and not checkedRight[rightCurrI][rightCurrJ+1]:
        checkedRight[rightCurrI][rightCurrJ+1] = True
        rightCurrI = rightCurrI
        rightCurrJ = rightCurrJ+1    
        temp = "E"
    elif rightCurrI != 0 and util.canConnect(rightPipe,map[rightCurrI-1][rightCurrJ], "N") and lastLeftTaken != [rightCurrI-1, rightCurrJ] and not checkedRight[rightCurrI-1][rightCurrJ]:
        checkedRight[rightCurrI-1][rightCurrJ] = True
        rightCurrI = rightCurrI-1
        rightCurrJ = rightCurrJ    
        temp = "N"
    elif rightCurrI != len(map)-1 and util.canConnect(rightPipe,map[rightCurrI+1][rightCurrJ], "S") and lastLeftTaken != [rightCurrI+1, rightCurrJ] and not checkedRight[rightCurrI+1][rightCurrJ]:
        checkedRight[rightCurrI+1][rightCurrJ] = True
        rightCurrI = rightCurrI+1
        rightCurrJ = rightCurrJ    
        temp = "S"

    print("right taken " + temp)

    print(f'{leftCurrI} , {leftCurrJ}')
    print(f'{rightCurrI} , {rightCurrJ}')
    #print(checkedLeft)
    #print(checkedRight)
    #time.sleep(2)
    
    distMap[leftCurrI][leftCurrJ] = lastDistLeft
    distMap[rightCurrI][rightCurrJ] = lastDistRight

    firstIter = False


print("left:")
print(dirTaken)
print("right:")
print(temp)

print(distMap)
print(checkedLeft)
print(checkedRight)
print(lastDistLeft)