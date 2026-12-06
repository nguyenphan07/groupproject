"""
    group_project.py
    Nguyen Jack Daniel
    Group 5 Project: Choose your own adventure game.
"""

# System Import
from random import randint, choice, shuffle
import time
import sys
import os

# Global Variable
player_name: str = "" # Stores the players name
TIME_LIMIT = 300  # 5 minute time limit to finish the adventure
start_time = 0 # Stores starting time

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

    while True: # Keep asking until the player chooses a valid option
        try:
            choice = int(input("Type '1' or '2': "))
            if choice == 1:
                return "restart"
            elif choice == 2:
                return "exit"
            else:
                print("Please type a valid number!")
        except ValueError: # Prevents the program from crashing if a non-integer is entered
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
    # Calculate elapsed time and subtract it from the total time limit
    elapsed = time.time() - start_time
    remaining = TIME_LIMIT - elapsed

    print("\n=== TIME CHECK ===")
    print(f"Time elapsed: {int(elapsed)} seconds")
    # Warnings to make the time limit more interesting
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

    elapsed = time.time() - start_time

    # Write the player's name, chapter, and elapsed time to the save file
    with open("save.txt", "w", encoding="utf-8") as file:
        file.write(f"{player_name}\n")
        file.write(f"{current_chapter}\n")
        file.write(str(elapsed))

    print("Game saved!")

def save_and_exit(current_chapter: int) -> None:
    """
    Saves the game and exits.
    """
    # Saves the player's progress before exiting the program
    save_game(current_chapter)

    print("Progress saved.")
    print("Thanks for playing!")

    sys.exit()

def load_game() -> tuple[str, int, float]:
    """
    Loads the player's saved progress.

    Returns
    -------
    tuple
        The player's name, saved chapter, and previously elapsed time.
    """
    try:
        # Read the saved information in the same order it was written
        with open("save.txt", "r", encoding="utf-8") as file:
            loaded_name = file.readline().strip()
            saved_chapter = int(file.readline().strip())
            saved_elapsed = float(file.readline().strip())

            print(f"Welcome back, {loaded_name}!")
            return loaded_name, saved_chapter, saved_elapsed

    except FileNotFoundError:
        # Start from Chapter 1 if no previous save exists
        print("No save file found.")
        return "Player", 1, 0.0

    except ValueError:
        # Start a new game if the saved data cannot be converted
        print("Save file is corrupted.")
        return "Player", 1, 0.0

class Treasure():
    """
    A class used to store treasures and how much points the player gets from a particular treasure. This class is used in random_event function

    Attributes:
    ---------
        name: str
            The treasure's name
        points: int
            The number of strength points rewarded to the player upon getting a particular treasure

    """
    def __init__(self, name: str, points: int):
        self.name = name
        self.points = points
    def handle_points(self, strength: int) -> int:
        """
        A function used to calculate the total strength points the player have after being rewarded

        Parameters
        ----------
        strength : int
            the number of strength the player currently has

        Returns
        -------
            int
                Returns the total strength points the player has after receiving a reward
        """
        return strength + self.points

class Monster(Treasure):
    """
    A function used to store treasures and it's associated attributes, like strength points gain and requirement for beating a particular monster. This class is used in the random_event function.

    Attributes:
    -----------
        name: str
            the name of the monster
        points: int
            the number of strength points the player gets upon defeating a particular monster
        requirement: int
            the minimum total strength points needed to defeat a particular monster
    """
    def __init__(self, name: str, points: int, requirement: int):
        Treasure.__init__(self, name, points)
        self.requirement = requirement
    def monster_compare(self, strength: int) -> bool:
        """
        A function to compare the total strength point the player currently has and minimum points needed to defeat a monster

        Parameters
        ----------
        strength : int
            the total number of strength point the player currently has

        Returns
        -------
        bool
            False if the strength point the player has is lower than minimum requirement, True otherwise
        """
        if self.requirement > strength:
            return False
        else:
            return True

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
    # Creates lists of possible monsters and treasures
    TREASURES: list[Treasure] = [
        Treasure("sword", 10),
        Treasure("shield", 5),
        Treasure("bow & arrows", 3)
    ]
    MONSTERS: list[Monster] = [
        Monster("wolf", 4, 10),
        Monster("piranha plant", 8, 15),
        Monster("bear", 12, 20)
    ]
    i = randint(1,100) # Use to generate probability; (30% that a treasure will be found, 70% to encounter a random monster)

    if i <= 30: # 30% (gets treasure)
        treasure = choice(TREASURES) # pick a random treasure (same probability)
        print(f"You found a treasure!. it was a {treasure.name}.\nYou gained {treasure.points} strength points!. You now have {treasure.handle_points(strength_random)} total.")
        strength_random = treasure.handle_points(strength_random)

    else: # 70% (faces monster)
        monster = choice(MONSTERS) # pick a random monster (same probability)
        print(f"A monster appeared! You are facing a {monster.name}\n you need at least {monster.requirement} strength points to beat it, you currently have {strength_random} points total.")
        print("Fight it?\n1. Fight\n2. Run")
        decision: str = input()
        possibility = ["1", "2"]
        decision = validation_check(decision, possibility)

        if decision == "1" and monster.monster_compare(strength_random): # Player choose to fight and has enough or more points to defeat the monster
            print(f"You have defeated the {monster.name}! You have gained {monster.points} strength points from successfully defeating the monster.")
            strength_random = monster.handle_points(strength_random)
            print(f"You now have {strength_random} strength points total.")
        elif decision == "2": # Player choose to run
            print("You ran away successfully. What an inconvenience!")
        else: # Player choose to fight but does not have enough strength points
            print(f"You have been slain by the {monster.name}.")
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
        # Run checks if player wants to leave, or if they have ran out of time
        if choice == "2":
            save_and_exit(2)
        if not check_time():
            return
        save_game(2) # Auto-saves if player continues
        return "complete" # Ends the function while returning "complete"

class Card():
    """
    Represents playing cards with no suits
    -------
    """
    def __init__(self, rank: str) -> None:
        self.rank = rank

    def __str__(self) -> str:
        return self.rank

    def get_value(self) -> int:
        """
        Allows non number cards to have numerical values

        Returns
        -------
        int
            Numerical value of the card
        """
        if self.rank in ["Jack", "Queen", "King"]: # Value at 10 but shows card name to the user
            return 10
        elif self.rank == "Ace":
            return 1
        else:
            return int(self.rank)

class Deck():
    """
    52 card deck without suits
    -------
    Includes shuffling and drawing cards
    """
    def __init__(self) -> None:
        self.cards: list[Card] = []
        ranks: list[str] = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
        for rank in ranks:
            for _ in range(4):
                card: Card = Card(rank)
                self.cards.append(card)

    def shuffle(self) -> None:
        """
        "shuffle" is apart of random module and shuffles collections
        """
        shuffle(self.cards)

    def deal_card(self) -> Card:
        """
        Deals out a card

        Returns
        -------
        Card
            Removes the card from the deck
        """
        return self.cards.pop()

def calculate_total(hand: list[Card]) -> int:
    """
    Adds together the cards of the player and/or the dealer

    Parameters
    ----------
    hand: list[Card]
        The card total for the player and dealer

    Returns
    -------
    int
        Returns cards as an integer
    """
    total: int = 0
    for card in hand:
        total += card.get_value()
    return total

def dungeon() -> str | None:
    """
    Runs a game of blackjack.

    Returns
    -------
    str
        Returns complete if the player wins.
    """
    while True:
        print(f"\n{player_name}, You are in the Dungeon of ... Die")
        print("")
        print("Let's play a game of BlackJack. I assume you know the rules.")
        deck = Deck()
        deck.shuffle()
        # Gets starting card for player and dealer
        player_hand: list[Card] = [deck.deal_card()]
        dealer_hand: list[Card] = [deck.deal_card()]

        player = calculate_total(player_hand)
        dealer = calculate_total(dealer_hand)
        print("Your card:", player_hand[0])
        print(f"You are currently on {player}")
        print("'Hit' or 'Stand'?")

        bet: str = input("Press '1' for Hit, press '2' for Stand: ")
        two_possibility: list[str] = ["1", "2"]
        bet = validation_check(bet, two_possibility)

        while bet == "1":  # Hit loop
            draw = deck.deal_card()
            player_hand.append(draw)
            player = calculate_total(player_hand)
            print(f"You drew: {draw.rank}")
            print(f"You are on {player}")

            if player > 21: # Instant lose on bust, dealer plays second
                print("You Busted! Game Over!")
                break
            bet = input("Continue? Press '1' for Hit, press '2' for Stand: ")
            bet = validation_check(bet, two_possibility)

        if player <= 21:
            while dealer < 17: # Dealer will always stand on 17 regardless of player score
                draw = deck.deal_card()
                dealer_hand.append(draw)
                dealer = calculate_total(dealer_hand)
            print("\nDealer's cards:", end=" ")
            for card in dealer_hand:
                print(card.rank, end=" ")
            print()

            if dealer > 21:
                print("Dealer busts! You win!")
                print("\n1. Continue")
                print("2. Save and Exit")
                choice = input("Choose an option: ")
                choice = validation_check(choice, ["1", "2"])
                # Player wins, run same checks as done previously
                if choice == "2":
                    save_and_exit(3)
                if not check_time():
                    return
                save_game(3)
                return "complete"

            elif player > dealer:
                print("You win!")
                print("\n1. Continue")
                print("2. Save and Exit")
                choice = input("Choose an option: ")
                choice = validation_check(choice, ["1", "2"])
                # Player wins, run same checks as done previously
                if choice == "2":
                    save_and_exit(3)
                if not check_time():
                    return
                save_game(3)
                return "complete"

            elif player < dealer:
                print("You lose!")
            else:
                print("Tie! The house always wins!")

        decision = game_over()
        if decision == "restart":
            continue
        if decision == "exit":
            break
        return

def maze_section() -> str | None:
    """
    Runs the maze portion of the adventure game.

    Returns
    -------
    str
        choices based on the player's chosen path 
    """
    while True: # Allows the player to restart the maze if they fail
        print("\n=== THE ANCIENT MAZE ===")
        print("You leave the dungeon and enter a stone maze.")
        print("Find the exit before you get lost!\n")
        correct_paths: int = 0 # Stores successful decisions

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

        # Ending based on previous choices, must have 2 or more to pass
        if correct_paths >= 3:
            print("Perfect navigation!")
            print("You quickly locate the maze exit and escape safely.")
            # Player wins, run same checks done previously
            if not check_time():
                return
            if os.path.exists("save.txt"): # Remove existing save file once game is completed
                os.remove("save.txt")
            return "complete"

        elif correct_paths == 2:
            print("After some wandering, you eventually find the exit.")
            # PLayer wins, run same checks done previously
            if not check_time():
                return None
            if os.path.exists("save.txt"):
                os.remove("save.txt")
            return "complete"

        else: # Less than 2 correct choices means player loses
            print("You become lost and are trapped in the maze forever.")
            decision = game_over()
            if decision == "restart":
                continue # Restarts maze and correct path count
            if decision == "exit":
                break # Exits the maze and ends program

def start_menu() -> int:
    """
    Displays the menu.
    """
    global player_name, start_time # Allows modifications of global variables in this function
    while True: # Repeats the menu until a valid choice is entered
        print("\n=== MAIN MENU ===")
        print("1. New Game")
        print("2. Load Game")
        print("3. Exit")

        choice = input("Choose an option: ")
        # Start a new game, get new name and reset timer
        if choice == "1":
            player_name = input("Please enter your character's name: ")
            print(f"Welcome to the game, {player_name}!")
            start_time = time.time()
            return 1 # Begin adventure at chapter 1
        # Resume previous game, get previous name, chapter, and time elapsed
        elif choice == "2":
            player_name, saved_chapter, saved_elapsed = load_game()
            start_time = time.time() - saved_elapsed
            return saved_chapter # Begin adventure at saved chapter

        elif choice == "3":
            sys.exit() # Terminates the program

        print("Please enter 1, 2 or 3.")

# Main
if __name__ == "__main__": # Game only runs if this file is executed
    chapter = start_menu() # Uses main menu to determine chapter

    if chapter == 1: # Begin from chapter one. Each chapter must return complete before moving on
        if dark_forest() == "complete":
            if dungeon() == "complete":
                if maze_section() == "complete":
                    print("== END OF MAZE ==")
                    print(f"Congrats {player_name}, you have beat the game!")

    elif chapter == 2: # Resumes saved progress from chapter 2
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
