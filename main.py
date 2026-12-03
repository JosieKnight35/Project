import random
from clueGame import hintGen
suspects = ["Ms. Scarlett", "Colonel Mustard", "Mr. Green", "Professor Plum", "Mrs. White", "Mrs. Peacock"]
hazards = ["a revolver", "a dagger", "a lead pipe", "a rope", "a candlestick", "a wrench"]
places = ["the study", "the hall", "the dining room", "the library", "the lounge", "the kitchen"]
killer = suspects[random.randint(0, 5)]
weapon = hazards[random.randint(0, 5)]
room = places[random.randint(0, 5)]
variables = ["killer", "weapon", "room"]
def main():
    option = "1"
    point = 10000
    win = False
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
    guess = input("Guess! ")
    while guess != f"{killer}, {weapon}, {room}" and point > 250:
        if option == "1":
            point = point - 1000
            print(f"Incorrect! You have {point} points remaining.")
        else:
            print(f"You have {point} points remaining.")
        print("1. Try again\n2. Hint\n3. View options\n4. Quit")
        option = input("What would you like to do? ")
        if option == "1":
            guess = input("Guess! ")
        elif option == "2":
            clueVar, clue = hintGen(variables, suspects, killer, hazards, weapon, places, room)
            point = point - 250
            print(f"The {clueVar} is not {clue}!")
        elif option == "3":
            options()
        elif option == "4":
            point = 0
        else:
            print("Invalid input.")
    if guess == f"{killer}, {weapon}, {room}":
        print("You win!")
        win = True
    else:
        print(f"The killer got away! {killer} did it in {room} with {weapon}.")
    playAgain = input("Play again? (Y or N): ")
    if playAgain == ("y"):
        if win == True:
            print("Time to solve another case!")
            main()
        if win == False:
            print("You can do it this time!")
            main()
    if playAgain == ("n"):
        if win == True:
            print("Incredible work! Hope to see you again soon!")
        if win == False:
            print("Better luck next time!")

def welcome():
    print("Welcome to Clue!\n")
    print("In a mysterious mansion in England... a murder has occured!")
    print("You are the primary detective tasked with cracking the case. Investigate the mansion and find clues in order to determine:")
    print("- WHO comitted the crime\n- WHAT the weapon was\n- WHERE the murder occured")
    print("Try not to fool around, though! Time is of the essence, and you'll lose points for every guess you make.")
    print("Take too long, or turn in the wrong conclusion to the authorities, and you lose!")
    print("Turn in the right conclusion to catch the murderer and win! Good luck!")
    input("Press Enter to proceed: ")
    options()

def options():
    print(f"\nYOUR SUSPECTS:\n{suspects}")
    print(f"POTENTIAL WEAPONS:\n{hazards}")
    print(f"MANSION LOCATIONS:\n{places}")
    print("When you want to guess, enter your answer in this format:\n'[suspect], a [weapon], the [room]'")
    input("Press Enter to proceed: ")

if __name__ == "__main__":
  main()