from sys import stdin
import re

product = 1
'''
line = stdin.readline().split(":")[1].strip()
line = re.sub(" +", " ", line)
times = line.split(" ")

line = stdin.readline().split(":")[1].strip()
line = re.sub(" +", " ", line)
dists = line.split(" ")
'''

line = stdin.readline().split(":")[1].strip()
line = re.sub(" ", "", line)
print(line[-2])
time = 0
for i in range(len(line)):
    this = int(line[i])
    time += this * pow(10, len(line)-i-1)

line = stdin.readline().split(":")[1].strip()
line = re.sub(" ", "", line)
print(line[-2])
dist = 0
for i in range(len(line)):
    this = int(line[i])
    dist += this * pow(10, len(line)-i-1)


times = [time]
dists = [dist]

print(times)
print(dists)

for i in range(len(times)):
    could = 0
    print("time: " + str(times[i]) + " dist: " + str(dists[i]))
    for held in range(0, int(times[i])+1):
        calc = held*(int(times[i])-held)
        print("held: " + str(held) + "calc: " + str(calc))
        if calc > int(dists[i]):
            could += 1
    print("COULD: " + str(could))
    product *= could

print(product)