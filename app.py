import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

# Define confusing characters
confusing_chars = "l1O0"

# Function to generate password
def generate_password():
    length = int(length_slider.get())
    char_set = ''

    if letters_var.get():
        char_set += string.ascii_letters
    if numbers_var.get():
        char_set += string.digits
    if symbols_var.get():
        char_set += string.punctuation

    if exclude_confusing_var.get():
        char_set = ''.join(c for c in char_set if c not in confusing_chars)

    if not char_set:
        messagebox.showerror("Error", "Select at least one character type!")
        return

    password = ''.join(random.choice(char_set) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    # Update strength
    update_strength(password)

# Function to copy password to clipboard
def copy_to_clipboard():
    pyperclip.copy(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# Function to calculate strength
def update_strength(password):
    strength = "Weak"
    if len(password) >= 12 and any(c.isupper() for c in password) and any(c.islower() for c in password) \
        and any(c.isdigit() for c in password) and any(c in string.punctuation for c in password):
        strength = "Strong"
    elif len(password) >= 8:
        strength = "Medium"
    strength_label.config(text=f"Strength: {strength}")

# GUI setup
root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("400x400")
root.resizable(False, False)

tk.Label(root, text="Password Length:").pack(pady=5)
length_slider = tk.Scale(root, from_=4, to=32, orient=tk.HORIZONTAL)
length_slider.set(12)
length_slider.pack()

letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)
exclude_confusing_var = tk.BooleanVar(value=False)

tk.Checkbutton(root, text="Include Letters", variable=letters_var).pack()
tk.Checkbutton(root, text="Include Numbers", variable=numbers_var).pack()
tk.Checkbutton(root, text="Include Symbols", variable=symbols_var).pack()
tk.Checkbutton(root, text="Exclude Confusing Characters (l,1,O,0)", variable=exclude_confusing_var).pack(pady=5)

tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)

password_entry = tk.Entry(root, width=30, font=("Arial", 12))
password_entry.pack(pady=5)

tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard).pack(pady=5)

strength_label = tk.Label(root, text="Strength: ", font=("Arial", 10))
strength_label.pack(pady=5)

root.mainloop()
