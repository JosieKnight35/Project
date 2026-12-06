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

def invest(guess, chanceInt, killer, weapon, room):
    """
    Hint generation for guesses, designed to replicate players passing cards to each other
    in the board game.
    """
    chanceInt += 1
    clueChance = random.randint(1, chanceInt)
    if clueChance == chanceInt or clueChance == chanceInt - 1:
        clueRoll = random.randint(0, 2)
        if clueRoll == 0:
            if guess[0] != f"{killer},".lower():
                print(f"\nAfter many questions toward and about {guess[0]} you discover that they could not have been the killer. You no longer consider them a suspect.")
                input("Press Enter to continue: ")
        elif clueRoll == 1:
            if guess[1] != f"{weapon},".lower():
                print(f"\nYou analyze the weapon in question, looking it over for any signs of damage, blood, or anything else to indicate its use. For every instance of {guess[1]} this is the case. This could not have been the weapon.")
                input("Press Enter to continue: ")
        else:
            if guess[2] != f"{room}".lower():
                print(f"\nYou perform a thorough search on {guess[2]}. Everything is normal here, and you find it safe to rule out this room as the crime scene.")
                input("Press Enter to continue: ")
    else:
        print("\nYou can't find anything that contradicts your theory. This seems like a plausible option.")
        input("Press Enter to continue: ")