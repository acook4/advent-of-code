# py day1.py < input1.txt  
# cd "My Stuff"\"Unversioned Code"\"CodeAdvent_2024"

from sys import stdin

def calc(valToCompare, inputs, runningCalc, lastInput):
    if len(inputs) > 0:
        newInputs = inputs[1:]
        concat = int(str(runningCalc) + str(inputs[0]))
        return calc(valToCompare, newInputs, runningCalc + inputs[0], inputs[0]) or calc(valToCompare, newInputs, runningCalc * inputs[0], inputs[0]) or calc(valToCompare, newInputs, concat, inputs[0])
    else:
        return runningCalc == valToCompare

def main():
    sum = 0
    thisLine = stdin.readline().strip()
    while thisLine != "":
        print(thisLine)
        split = thisLine.split(" ")
        resultInt = int(split[0][0:len(split[0])-1])
        inputs = [int(i) for i in split[1:]]
        print(resultInt)
        print(inputs)

        found = calc(resultInt, inputs[1:], inputs[0], None)
        print(found)
        if found:
            sum += resultInt
        thisLine = stdin.readline().strip()

    print(sum)

if __name__ == '__main__':
    main()