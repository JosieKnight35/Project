import random
def hintGen(variables, suspects, killer, hazards, weapon, places, room):
    clueVar = variables[random.randint(0, 2)]
    if clueVar == variables[0]:
        clue = suspects[random.randint(0, 5)]
        while clue == killer:
            clue = suspects[random.randint(0, 5)]
    elif clueVar == variables[1]:
        clue = hazards[random.randint(0, 5)]
        while clue == weapon:
            clue = hazards[random.randint(0, 5)]
    else:
        clue = places[random.randint(0, 5)]
        while clue == room:
            clue = places[random.randint(0, 5)]
    return clueVar, clue