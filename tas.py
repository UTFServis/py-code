import random

def generate_random_dice_roll():
    return random.randint(1, 6)

try:
    while True:
        input("Press any key to roll the dice: ")
        random_number = generate_random_dice_roll()
        print(f"Rolled: {random_number}")
except KeyboardInterrupt:
    print("\nExiting...")
