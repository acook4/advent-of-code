connections = {
    "|": {"N": 1, "S": 1, "W": 0, "E": 0}, 
    "-": {"N": 0, "S": 0, "W": 1, "E": 1},
    "L": {"N": 1, "S": 0, "W": 0, "E": 1},
    "J": {"N": 1, "S": 0, "W": 1, "E": 0},
    "7": {"N": 0, "S": 1, "W": 1, "E": 0},
    "F": {"N": 0, "S": 1, "W": 0, "E": 1}
    }

#given a pipe and the direction you're coming from, return the direction you're going
def dir(pipe, dirFrom):
    if pipe == "|":
        if dirFrom == "S":
            return "N"
        else:
            return "S"
    elif pipe == "-":
        if dirFrom == "W":
            return "E"
        else:
            return "W"
    elif pipe == "L":
        if dirFrom == "N":
            return "E"
        else:
            return "N"
    elif pipe == "J":
        if dirFrom == "N":
            return "W"
        else:
            return "N"
    elif pipe == "7":
        if dirFrom == "W":
            return "S"
        else:
            return "W"
    elif pipe == "F":
        if dirFrom == "E":
            return "S"
        else:
            return "E"
    else:
        raise Exception("error:" + str(dirFrom) )

def oppDir(dirFrom):
    if dirFrom == "N":
        return "S"
    elif dirFrom == "S":
        return "N"
    elif dirFrom == "W":
        return "E"
    elif dirFrom == "E":
        return "W"
    else:
        raise Exception("error:" + str(dirFrom) )

def canConnect(this, other, dirFrom):
    try:
        if this == "S":
            return connections[other][oppDir(dirFrom)] == 1
        elif other == "S":
            return connections[this][dirFrom] == 1
        else:
            return connections[this][dirFrom] == 1 and connections[other][oppDir(dirFrom)] == 1
    except KeyError:
        return False
    
