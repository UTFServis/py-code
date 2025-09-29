import time

def decrement_numbers(initial_number):
    """
    Decrements the given number by 1 every second.
    Args:
        initial_number (int): The starting number.
    """
    current_number = initial_number
    while current_number >= 0:
        print(f" second : {current_number}")
        time.sleep(1)  # Wait for 1 second
        current_number -= 1

try:
    initial_num = int(input("Enter an initial number: "))
    decrement_numbers(initial_num)
except ValueError:
    print("Invalid input. Please enter an integer.")

