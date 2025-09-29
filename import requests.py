
import tkinter as tk

def increment_number():
    global num
    num += 1
    label.config(text=f"Number: {num}")

def save_number():
    with open("number.txt", "w") as file:
        file.write(str(num))
    print(f"Number {num} saved!")

def load_number():
    global num
    try:
        with open("number.txt", "r") as file:
            num = int(file.read())
        label.config(text=f"Number: {num}")
    except FileNotFoundError:
        print("No saved number found.")

# Initialize the main window
root = tk.Tk()
root.title("Number Incrementer")

# Create a label to display the number
num = 0
label = tk.Label(root, text=f"Number: {num}")
label.pack()

# Create buttons
increment_button = tk.Button(root, text="Increment", command=increment_number)
increment_button.pack()

save_button = tk.Button(root, text="Save Number", command=save_number)
save_button.pack()

load_button = tk.Button(root, text="Load Number", command=load_number)
load_button.pack()

# Start the GUI event loop
root.mainloop()
