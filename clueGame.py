import random
def hintGen(variables, suspects, killer, hazards, weapon, places, room):
    """
    Hint generation for the initial sequence.
    """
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

def invest(guessList, chanceInt, killer, weapon, room):
    """
    Hint generation for guesses, designed to replicate players passing cards to each other
    in the board game.
    """
    chanceInt += 1
    clueChance = random.randint(1, chanceInt)
    if clueChance == chanceInt or clueChance == chanceInt - 1:
        clueRoll = random.randint(0, 2)
        if clueRoll == 0:
            if guessList[0].lower() != f"{killer}".lower():
                print(f"\nAfter many questions toward and about {guessList[0]}, you discover that they could not have been the killer.\nYou no longer consider them a suspect.")
                input("Press Enter to continue: ")
            else:
                print("\nYou can't find anything that contradicts your theory. This seems like a plausible option.")
                input("Press Enter to continue: ")    
        elif clueRoll == 1:
            if guessList[1].lower() != f"{weapon}".lower():
                print(f"\nYou analyze every instance of this weapon in the mansion, looking each over for any signs of damage, blood, or anything else to indicate its use.\nThe weapon could not have been {guessList[1]}.")
                input("Press Enter to continue: ")
            else:
                print("\nYou can't find anything that contradicts your theory. This seems like a plausible option.")
                input("Press Enter to continue: ")    
        else:
            if guessList[2].lower() != f"{room}".lower():
                print(f"\nYou perform a thorough search on {guessList[2]}.\nEverything is normal here, and you find it safe to rule out this room as the crime scene.")
                input("Press Enter to continue: ")
            else:
                print("\nYou can't find anything that contradicts your theory. This seems like a plausible option.")
                input("Press Enter to continue: ")    
    else:
        print("\nYou can't find anything that contradicts your theory. This seems like a plausible option.")
        input("Press Enter to continue: ")