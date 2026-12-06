import random
from clueGame import hintGen, invest
suspects = ["Ms. Scarlett", "Colonel Mustard", "Mr. Green", "Professor Plum", "Mrs. White", "Mrs. Peacock"]
hazards = ["a revolver", "a dagger", "a lead pipe", "a rope", "a candlestick", "a wrench"]
places = ["the study", "the hall", "the dining room", "the library", "the lounge", "the kitchen"]
killer = suspects[random.randint(0, 5)]
weapon = hazards[random.randint(0, 5)]
room = places[random.randint(0, 5)]
variables = ["killer", "weapon", "room"]

def main():
    # Variable establishments that allow the game to function:
    option = "1"
    point = 10000
    win = False
    guessFinal = " "
    pointFinal = 0
    chanceInt = 1

    # Initial sequence trigger:
    welcome()
    clueVar, clue = hintGen(variables, suspects, killer, hazards, weapon, places, room)
    if clueVar == variables[0]:
        print(f"\nYour first instinct is to question {clue} about the incident.")
        print(f"After hearing their alibi, it's difficult to not find them trustworthy. You choose to mark {clue} off the suspect list.")
    elif clueVar == variables[1]:
        print(f"\nThe first thing you do is compare the victim's wounds to the weapons at your disposal.")
        print(f"After close examination, it becomes clear that they couldn't have been killed with {clue}.")
    else:
        print(f"\nThe first thing you decide to do is explore {clue}, scanning every nook and cranny for any piece of evidence.")
        print("However... nothing turns up. Nothing points to this area being the scene of the murder.")
    guess = input("\nEnter your initial theory: ")
    guess = guess.split()
    while guess[3] or not guess[2] or guess[0].lower() != f"{suspects[0, 5]},".lower() or guess[1].lower() != f"{hazards[0, 5]},".lower() or guess[2].lower() != f"{places[0, 5]}".lower():
        if guess[3] or not guess[2]:
            guess = input("Incorrect format. Please format your guess as such: '[suspect], a [weapon], the [room]' ")
            guess = guess.split()
        elif guess[0].lower() != f"{suspects[0, 5]},".lower() or guess[1].lower() != f"{hazards[0, 5]},".lower() or guess[2].lower() != f"{places[0, 5]}".lower():
            guess = input("Items listed in guess are invalid. You may have misspelled something or forgotten a comma. Try again. ")
            guess = guess.split()
    invest(guess, chanceInt, killer, weapon, room)

    # Loop for the numbered menu:
    while guess != f"{killer}, {weapon}, {room}" and point > 500:
        print(f"\nYou have {point} points remaining.")
        print("\n1. Investigate\n2. View options\n3. Turn in conclusion\n4. Give up")
        option = input("What would you like to do? ")
        if option == "1":
            point = point - 500
            guess = input("What's your theory? ")
            guess = guess.split()
            while guess[3] or not guess[2] or guess[0].lower() != f"{suspects[0, 5]},".lower() or guess[1].lower() != f"{hazards[0, 5]},".lower() or guess[2].lower() != f"{places[0, 5]}".lower():
                if guess[3] or not guess[2]:
                    guess = input("Incorrect format. Please format your guess as such: '[suspect], a [weapon], the [room]' ")
                    guess = guess.split()
                elif guess[0].lower() != f"{suspects[0, 5]},".lower() or guess[1].lower() != f"{hazards[0, 5]},".lower() or guess[2].lower() != f"{places[0, 5]}".lower():
                    guess = input("Items listed in guess are invalid. You may have misspelled something or forgotten a comma. Try again. ")
                    guess = guess.split()
            invest(guess, chanceInt, killer, weapon, room)
        elif option == "2":
            options()
        elif option == "3":
            proceed = " "
            print("\nYou're about to turn in a final conclusion to the authorities. If you make a mistake here, the killer escapes, and you lose.")
            print("However, if you turn in the correct conclusion, the killer is caught, and you win.")
            proceed = input("\nDo you wish to proceed? (Y or N): ")
            while proceed.lower() != "y" or proceed.lower() != "n":
                proceed = input("\nInvalid input. Please enter Y or N. ")
            if proceed.lower() == "y":
                pointFinal = point
                guessFinal = input("\nIn that case... what happened? ")
                guessFinal = guessFinal.split()
                while guessFinal[3] or not guessFinal[2] or guessFinal[0].lower() != f"{suspects[0, 5]},".lower() or guessFinal[1].lower() != f"{hazards[0, 5]},".lower() or guessFinal[2].lower() != f"{places[0, 5]}".lower():
                    if guessFinal[3] or not guessFinal[2]:
                        guessFinal = input("Incorrect format. Please format your guess as such: '[suspect], a [weapon], the [room]' ")
                        guessFinal = guessFinal.split()
                    elif guessFinal[0].lower() != f"{suspects[0, 5]},".lower() or guessFinal[1].lower() != f"{hazards[0, 5]},".lower() or guessFinal[2].lower() != f"{places[0, 5]}".lower():
                        guessFinal = input("Items listed in guess are invalid. You may have misspelled something or forgotten a comma. Try again. ")
                        guessFinal = guessFinal.split()
                point = 0
            elif proceed.lower() == "n":
                print("\nFair enough. Keep searching for clues until you're confident.")
        elif option == "4":
            point = 0
        else:
            print("\nInvalid input. Please enter an integer between 1 and 4.")

    # Game end sequence:
    if guessFinal.lower() == f"{killer}, {weapon}, {room}".lower():
        print(f"\nYou win! You ended with {pointFinal} points.")
        if pointFinal == 10000:
            print("You got a perfect score! Impressive!")
        win = True
    else:
        print(f"The killer got away! {killer} did it in {room} with {weapon}.")
    playAgain = input("Play again? (Y or N): ")
    while playAgain.lower() != "y" or playAgain.lower() != "n":
        playAgain = input("\nInvalid input. Please enter Y or N. ")
    if playAgain.lower() == ("y"):
        if win == True:
            print("\nTime to solve another case!")
            main()
        if win == False:
            print("\nYou can do it this time!")
            main()
    elif playAgain.lower() == ("n"):
        if win == True:
            print("\nIncredible work! Hope to see you again soon!")
        if win == False:
            print("\nBetter luck next time!")

def welcome():
    """
    The first thing the user sees upon running the program. This is a message that explains the game rules
    and welcomes the user.
    """
    print("Welcome to Clue!\n")
    print("In a mysterious mansion in England... a murder has occured!")
    print("You are the primary detective tasked with cracking the case. Investigate the mansion and find clues in order to determine:")
    print("- WHO comitted the crime\n- WHAT the weapon was\n- WHERE the murder occured")
    print("Try not to fool around, though! Time is of the essence, and you'll lose points for every guess you make.")
    print("Take too long, or turn in the wrong conclusion to the authorities, and you lose!")
    print("Turn in the right conclusion to catch the murderer and win! Good luck!")
    input("\nPress Enter to proceed: ")
    options()

def options():
    """
    Shows the player a list of valid options for guesses. Runs after the welcome message and anytime
    the user prompts it when selecting an option from the numbered menu in main().
    """
    print(f"\nYOUR SUSPECTS:\n{suspects}")
    print(f"POTENTIAL WEAPONS:\n{hazards}")
    print(f"MANSION LOCATIONS:\n{places}")
    print("\nWhen you want to guess for an investigation or your final answer, enter your guess in this format:\n'[suspect], a [weapon], the [room]'")
    input("\nPress Enter to proceed: ")

if __name__ == "__main__":
  main()