import random

def roll_dice():
        print("Dice Roller")
        while True:
            sides = input("how many sides should the die have? (e.g., 6): ")
            if not sides.isdigit():
                print("Please enter a number.")
                continue
            sides = int(sides)
            result = random.randint(1, sides)
            print(f"you rolled a {result}!")

            again = input("Roll again? (y/n): ").lower()
            if again != "y":
                 print("Goodbye!")
                 break
            
roll_dice()