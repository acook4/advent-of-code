import sys

redMax = 12
greenMax = 13
blueMax = 14

sumPowers = 0

for line in sys.stdin:
    #print(line)
    gameID = int(line[5:line.find(":"):])
    line = line[line.find(":") + 1::]
    gameFailed = False
    games = line.split(";")
    redMin = 0
    greenMin = 0
    blueMin = 0

    for game in games:
        #print(game)
        balls = game.split(",")
        #print(balls)
        
        for ball in balls:
            temp = ball.split(" ")
            #print(temp)
            colour = temp[2]
            colour = colour.strip()
            count = int(temp[1])
            if colour == "red":
                if count > redMin:
                    redMin = count
                #print("red EX")
            elif colour == "green":
                if count > greenMin:
                    greenMin = count
                #print("green EX")
            elif colour == "blue":
                if count > blueMin:
                    blueMin = count
                #print("blue EX")
            else:
                print("ERROR" + str(gameID))
                print(colour)
        #print(str(redMin) + " " + str(greenMin) + " " + str(blueMin))
    power = redMin * greenMin * blueMin
    print(power)
    sumPowers += power    

    #print(line)
    #print(gameID)
print(sumPowers)
#print(input("say it"))