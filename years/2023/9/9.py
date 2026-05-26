from sys import stdin
from util import allZeroes

line = stdin.readline().strip()

data = []
sum = 0
while line != "":
    line = line.split(" ")
    nums = []
    for num in line:
        nums.append(int(num))
    data.append(nums)

    layers = [nums]
    i = 0
    print(layers[i])
    while not allZeroes(layers[i]):
        new_layer = []
        for index in range(1,len(layers[i])):
            new_layer.append(layers[i][index]-layers[i][index-1])
        layers.append(new_layer)
        i += 1
        print(layers[i])
    print()

    

    i = -1
    for index in range(len(layers)):
        layers[i].append(0)
        if i != -1:
            layers[i][-1] = layers[i+1][-1] + layers[i][-2]
        i -= 1
    print(layers[0][-1])
    sum += layers[0][-1]
    #print(layers)
    line = stdin.readline().strip()
print(sum)
#print(data)