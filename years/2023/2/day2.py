import sys

redMax = 12
greenMax = 13
blueMax = 14

sumID = 0

for line in sys.stdin:
    #print(line)
    gameID = int(line[5:line.find(":"):])
    line = line[line.find(":") + 1::]
    gameFailed = False
    games = line.split(";")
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
            if colour == "red" and count > redMax:
                print("red EX")
                gameFailed = True
            elif colour == "green" and count > greenMax:
                print("green EX")
                gameFailed = True
            elif colour == "blue" and count > blueMax:
                print("blue EX")
                gameFailed = True
            elif colour != "red"and colour != "green" and colour != "blue":
                print("ERROR" + str(gameID))
                print(colour)
    if not gameFailed:
        sumID += gameID
    #print(line)
    #print(gameID)
print(sumID)
#print(input("say it"))