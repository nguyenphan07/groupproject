"""
    group_project.py
    Nguyen Jack Daniel
    Group 5 Project: Choose your own adventure game.
"""

# System Import
from random import randint
import time
import sys
import os

# Global Variable
player_name: str = ""
TIME_LIMIT = 300  # 5 minute time limit to finish the adventure
start_time = 0 # https://docs.python.org/3/library/time.html#time.time()

# Functions
def validation_check(choice: str, possibility: list[str]) -> str:
    """
    Checks if user's input is eligible

    Parameters:
    ------
        choice: str
            the input from the user
        possibility: list[str]
            the list of possible choices users can input
    Returns:
    ------
        str
            the final input that is in the list of possible choices
    """
    while not choice in possibility: # Activates if user inputs an invalid choice, looping until user input a valid choice
        choice = input("Not an option, please try again: ")
    return choice # The function returns a possible choice (passed validation check)

def game_over() -> str:
    """
    Allows player to restart the chapter or exit the game once they lose

    Returns
    -------
    str
        either 'restart' to restart the chapter or 'exit' to exit the game
    """
    print("GAME OVER! Would you like to: \n1. Restart the chapter \n2. Exit the game")

    while True:
        try:
            choice = int(input("Type '1' or '2': "))
            if choice == 1:
                return "restart"
            elif choice == 2:
                return "exit"
            else:
                print("Please type a valid number!")
        except ValueError:
            print("Error! Remember to type in a number!")

def check_time() -> bool:
    """
    Checks how much time has elapsed and how much time the player has remaining

    Returns
    -------
        remaining time in seconds
        'Game Over!' if there is no time remaining
    bool
        true if there is time remaining, and false if there is not
    """
    elapsed = time.time() - start_time
    remaining = TIME_LIMIT - elapsed

    print("\n=== TIME CHECK ===")
    print(f"Time elapsed: {int(elapsed)} seconds")
    
    if remaining > 200:
        print("The shadows are keeping their distance...")
    elif remaining > 100:
        print("The shadows are slowly creeping closer...")
    elif remaining > 50:
        print("The shadows are getting close now!")
    else:
        print("The shadows are reaching out!")

    print(f"Time remaining: {int(remaining)} seconds")

    if remaining <= 0:  # Player has run out of time
        print("\nThe shadows grab you!")
        print(f"{player_name} has been consumed by the shadows.")
        return False

    return True
def save_game(current_chapter: int) -> None:
    """
    Saves the player's current progress.
    
    Parameters
    ----------
    chapter : int
        The chapter the player should resume from.
    """

    with open("save.txt", "w", encoding="utf-8") as file:
        file.write(f"{player_name}\n")
        file.write(str(current_chapter))

    print("Game saved!")

def save_and_exit(current_chapter: int) -> None:
    """
    Saves the game and exits.
    """

    save_game(current_chapter)

    print("Progress saved.")
    print("Thanks for playing!")

    sys.exit()

def load_game() -> tuple[str, int]:
    """
    Loads the player's saved progress.

    Returns
    -------
    int
        The chapter to resume from.
    """
    try:
        with open("save.txt", "r", encoding="utf-8") as file:
            loaded_name = file.readline().strip()
            saved_chapter = int(file.readline().strip())

            print(f"Welcome back, {loaded_name}!")
            return loaded_name, saved_chapter

    except FileNotFoundError:
        print("No save file found.")
        return "Player", 1

    except ValueError:
        print("Save file is corrupted.")
        return "Player", 1

def random_event(strength_random: int) -> tuple[str, int]:
    """
    Adding random events in dark forest

    Parameters:
    ------
        strength_random: int
            The total strength points the player has before this random event occurs
    Returns:
    ------
        tuple
            Returns status whether player lost or survived, along with total strength points
    """
    treasure: dict[str, int] ={     # Treasure is a dictionary with keys as items and value as strength points gained from obtaining the treasure
        "sword": 10,
        "shield": 5,
        "bow & arrows": 3
    }
    treasure_order: list[str] = ["sword", "shield", "bow & arrows"] # To easily organize the treasure in the dictionary
    monster: dict[str, int] ={ # Names and values of monsters you encounter
        "wolf": 10, 
        "piranha plant": 15,
        "bear": 20
    }
    monster_order: list[str] = ["wolf", "piranha plant", "bear"] # To easily organize the monster in the dictionary
    monster_gain: dict [str, int] ={    # To give players strength points as rewards when defeating a monster
        "wolf": 4,
        "piranha plant": 8,
        "bear": 12
    }
    i = randint(1,100) # Use to generate probability; (30% that a treasure will be found, 70% to encounter a random monster)

    if i <= 30: # 30% (gets treasure)
        i = randint(0,len(treasure_order) - 1) # Now this variable is used to randomly determine the treasure the player got
        print(f"You found a treasure!. it was a {treasure_order[i]}.\nYou gained {treasure[treasure_order[i]]} strength points!. You now have {strength_random + treasure[treasure_order[i]]} total.")
        strength_random += treasure[treasure_order[i]]

    else: # 70% (faces monster)
        i = randint(0,len(monster_order) - 1)
        print(f"A monster appeared! You are facing a {monster_order[i]}\n you need at least {monster[monster_order[i]]} strength points to beat it, you currently have {strength_random} points total.")
        print("Fight it?\n1. Fight\n2. Run")
        decision: str = input()
        possibility = ["1", "2"]
        decision = validation_check(decision, possibility)

        if decision == "1" and strength_random >= monster[monster_order[i]]: # Player choose to fight and has enough or more points to defeat the monster
            print(f"You have defeated the {monster_order[i]}! You have gained {monster_gain[monster_order[i]]} strength points from successfully defeating the monster.")
            strength_random += monster_gain[monster_order[i]]
            print(f"You now have {strength_random} strength points total.")
        elif decision == "2": # Player choose to run
            print("You ran away successfully. What an inconvenience!")
        else: # Player choose to fight but does not have enough strength points
            print(f"You have been slain by the {monster_order[i]}.")
            return game_over(), strength_random

    return "alive", strength_random

def dark_forest() -> str | None:
    """
    Runs the dark forest section

    Returns
    -------
        str
            choices based on the player's chosen path
    """
    while True: # A loop, intention is when the player loses and wishes to restart, the loop will be activated
        starting_strength: int = 10 # Stored so when player restarts, their strength is reset
        strength: int = starting_strength
        print("+-----------------------------------------------------------------+")
        print("You wake up in a dark forest surrounded by ominous shadows. As you navigate, you notice 2 distinct paths to follow: \n1. A dim light illuminating at a distance \n2. A dark path leading deeper into the forest.")
        decision: str = input("What should you do? Type '1' or '2': ")
        two_possibility: list[str] = ["1", "2"] # Created a list of 2 possible choices that the user can input
        decision = validation_check(decision, two_possibility) # Validate check user's input
        print("+-----------------------------------------------------------------+")

        if decision == "1": # Follow the light
            print("You found a cabin, though it seems like no one is inside.\n1. Go in the house \n2. Search around for items.")
            decision = input("What should you do? Type '1' or '2': ")
            decision = validation_check(decision, two_possibility)
            print("+-----------------------------------------------------------------+")

            if decision == "1": # Go inside the house
                print("The door opens on its own. \n\"Were you not taught to not enter other's property without consent?\" A voice comes inside the house.")
                print("Upon you, a witch appears. \"Oh you must be new here. You see, this is no ordinary forest.\n This whole forest is an entity, hungrily sucking living beings from different dimensions to feel fulfilled.\"")
                print("\"If you want to escape. You must find the dungeon hidden somewhere in the center of the forest.\n Because I pity you, here are some items that can help you\"")
                strength += 3
                print(f"You gained 3 strength points! Now you have {strength} total.")
            else: # Search around for items
                print("You found nothing, but a piece of paper that might explain why you're here. Read it?\n1. Yes\n2. No")
                decision = input("Type '1' or '2'")
                print("+-----------------------------------------------------------------+")
                decision = validation_check(decision, two_possibility)

                if decision == "1": # Read the note
                    print("\"What a nuisance! This forest has been sucking creatures from all over the places. Monsters, humans, animals, nothing is safe.\n I wish the dungeon of the forest is upon me right now! So I can escape this wicked place.")

            print("You left the cabin. Following a path that seems to be leading to somewhere...")

        else: # Follow the dark path
            print("As you move forward. The path eventually branches out. You notice two paths\n1. A straight path\n2. A wavy path")
            decision = input("Which path should you take? Type '1' or '2': ")
            print("+-----------------------------------------------------------------+")
            decision = validation_check(decision, two_possibility)

            if decision == "1": # Follow the straight path
                print("You found a skeleton, full of gears. You decided to take it to your advantage\n As you take off its gears, you noticed a diary. Ready it?\n1. Yes\n2. No")
                decision = input("Type '1' or '2': ")
                print("+-----------------------------------------------------------------+")
                decision = validation_check(decision, two_possibility)

                if decision == "1": # Read the diary
                    print("\"Oh I wish what that witch said was true. I've been going everywhere to find the dungeon to escape.\n Guess there is no luck for me. I hope I can make it out. This forest sucked me and other horrible creatures in. I wonder what is up with it...")

                strength += 5
                print(f"You have successfully acquired new gears. Now you have {strength} strength points total.")
                print("You kept moving forward, making turns based on your intuition...")

            else: # Follow the wavy path
                print("The path gets darker and darker. Suddenly, you don't know where you are anymore. You are lost.")
                decision = game_over()
                if decision == "restart":
                    strength = starting_strength
                    continue
                else:
                    return # End the function while returning nothing
        status = ""
        for _ in range(3): # Intended 3 randomized events
            print("+-----------------------------------------------------------------+")
            print("continue? press '1'")
            one_possibility = ['1']
            decision = input()
            decision = validation_check(decision, one_possibility)
            status, strength = random_event(strength)

            if status != "alive":
                break

        if status == "restart": # Restarts the chapter
            strength = starting_strength
            continue
        elif status == "exit": # Exit the chapter
            return
        print("You finally found the dungeon hidden inside the forest. Wondering what's waiting for you... Chapter 1 complete!")
        
        print("\n1. Continue")
        print("2. Save and Exit")

        choice = input("Choose an option: ")
        choice = validation_check(choice, ["1", "2"])

        if choice == "2":
            save_and_exit(2)

        save_game(2)

        if not check_time():
            return

        return "complete"

def dungeon() -> str | None:
    """
    Runs a 'fair' game of blackjack

    Returns
    -------
    str
        returns either a win or loss; restart chapter or continue to next section
    """
    while True:
        print(f"\n{player_name}, You are in the Dungeon of ... Die")
        print("")
        print("Let's play a game of BlackJack. I assume you know the rules.")

        player = randint(2, 11) # Get a starting value for the player
        dealer = randint(17, 23) # Get a value for the dealer
        print(f" You currently on {player}")
        print("'Hit' or 'Stand'?")

        bet: str = input("Press '1' for Hit, press '2' for Stand: ")
        two_possibility: list[str] = ["1", "2"]
        bet = validation_check(bet, two_possibility)

        while bet == "1": # Hit
            draw = randint(2, 11) # Draw a random card
            player += draw
            print(f"You are on {player}")

            if player > 21:
                print("You Busted! Game Over!")
                break # Break the 'hit' loop because player has lost

            bet = input("Continue? Press '1' for Hit, press '2' for Stand: ")
            bet = validation_check(bet, two_possibility)

        if player <= 21:
            print(f"Dealer's total: {dealer}")

            if dealer > 21:
                print("Dealer busts! You win!")

                print("\n1. Continue")
                print("2. Save and Exit")

                choice = input("Choose an option: ")
                choice = validation_check(choice, ["1", "2"])

                if choice == "2":
                    save_and_exit(3)

                save_game(3)

                if not check_time():
                    return

                return "complete" # End the function while returning "complete"
            elif player > dealer:
                print("You win!")

                print("\n1. Continue")
                print("2. Save and Exit")

                choice = input("Choose an option: ")
                choice = validation_check(choice, ["1", "2"])

                if choice == "2":
                    save_and_exit(3)

                save_game(3)

                if not check_time():
                    return

                return "complete" # End the function while returning "complete"

            elif player < dealer:
                print("Dealer wins!")
            else:
                print("Tie! The house always wins!")

        decision = game_over()
        if decision == "restart":
            continue
        if decision == "exit":
            break
        return # End the function while returning nothing

def maze_section() -> str | None:
    """
    Runs the maze portion of the adventure game.

    Returns
    -------
    str
        choices based on the player's chosen path 
    """
    while True:
        print("\n=== THE ANCIENT MAZE ===")
        print("You leave the dungeon and enter a stone maze.")
        print("Find the exit before you get lost!\n")
        correct_paths: int = 0

        # Choice 1
        while True:
            choice1: str = input(
                "You reach your first intersection.\n"
                "Choose LEFT, RIGHT, or FORWARD: ").lower() # Converts user input to lowercase to prevent discrepancies

            if choice1 in ["left", "right", "forward"]:
                break # Break is used to stop the loop if user enters correct input

            print("Invalid choice. Please type LEFT, RIGHT, or FORWARD.")

        if choice1 == "left":
            print("You find strange footprints.")
            correct_paths += 1
        elif choice1 == "right":
            print("You walk into a dead end and must backtrack.")
        else:
            print("You discover a torch lighting the way.")
            correct_paths += 1

        print()

        # Choice 2
        while True:
            choice2: str = input(
                "A stone door blocks your path.\n"
                "Do you CLIMB over it, PUSH it open, or SEARCH for another way? "
            ).lower()

            if choice2 in ["climb", "push", "search"]:
                break
            print("Invalid choice. Please type CLIMB, PUSH, or SEARCH.")

        if choice2 == "search":
            print("You find a secret passage.")
            correct_paths += 1
        elif choice2 == "push":
            print("The door opens with great effort.")
        else:
            print("You slip but recover safely.")

        print()

        # Choice 3
        while True:
            choice3: str = input(
                "At the center of the maze is a glowing rune.\n"
                "Do you TOUCH it, IGNORE it, or READ it? "
            ).lower()

            if choice3 in ["touch", "ignore", "read"]:
                break 
            print("Invalid choice. Please type TOUCH, IGNORE, or READ.")

        if choice3 == "read":
            print("The rune reveals the way out!")
            correct_paths += 1
        elif choice3 == "touch":
            print("The maze shifts around you.")
        else:
            print("Nothing happens.")

        print()

        # Ending based on previous choices
        if correct_paths >= 3:
            print("Perfect navigation!")
            print("You quickly locate the maze exit and escape safely.")

            if not check_time():
                return
            if os.path.exists("save.txt"):
                os.remove("save.txt")
            return "complete"

        elif correct_paths == 2:
            print("After some wandering, you eventually find the exit.")

            if not check_time():
                return None
            if os.path.exists("save.txt"):
                os.remove("save.txt")
            return "complete"

        else:
            print("You become lost and are trapped in the maze forever.")
            decision = game_over()
            if decision == "restart":
                continue
            if decision == "exit":
                break
def start_menu() -> int:
    """
    Displays the menu.
    """
    global player_name, start_time
    while True:
        print("\n=== MAIN MENU ===")
        print("1. New Game")
        print("2. Load Game")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            player_name = input("Please enter your character's name: ")
            print(f"Welcome to the game, {player_name}!")
            start_time = time.time()
            return 1

        elif choice == "2":
            start_time = time.time()
            player_name, saved_chapter = load_game()
            return saved_chapter

        elif choice == "3":
            sys.exit()

        print("Please enter 1, 2 or 3.")

if __name__ == "__main__":
    chapter = start_menu()

    if chapter == 1:
        if dark_forest() == "complete":
            if dungeon() == "complete":
                if maze_section() == "complete":
                    print("== END OF MAZE ==")
                    print(f"Congrats {player_name}, you have beat the game!")

    elif chapter == 2:
        print("Loading Dungeon Chapter...")

        if dungeon() == "complete":
            if maze_section() == "complete":
                print("== END OF MAZE ==")
                print(f"Congrats {player_name}, you have beat the game!")

    elif chapter == 3:
        print("Loading Maze Chapter...")

        if maze_section() == "complete":
            print("== END OF MAZE ==")
            print(f"Congrats {player_name}, you have beat the game!")
