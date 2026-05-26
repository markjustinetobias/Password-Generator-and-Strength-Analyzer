import tkinter as tk
from tkinter import messagebox
import random
import string
from abc import ABC, abstractmethod


# ==================================================
# ABSTRACT CLASSES
# ==================================================


class InputHandler(ABC):
    @abstractmethod
    def read(self):
        pass


class OutputHandler(ABC):
    @abstractmethod
    def write(self, result):
        pass


# ==================================================
# UI INPUT
# ==================================================


class UIInputHandler(InputHandler):
    def __init__(self, entry_widget):
        self.entry_widget = entry_widget

    def read(self):
        return self.entry_widget.get()


# ==================================================
# FILE INPUT
# ==================================================


class FileInputHandler(InputHandler):
    def __init__(self, filepath):
        self.filepath = filepath

    def read(self):

        try:
            with open(self.filepath, "r") as file:
                return file.read().strip()

        except FileNotFoundError:
            messagebox.showerror("Error", "password.txt not found")
            return ""


# ==================================================
# UI OUTPUT
# ==================================================


class UIOutputHandler(OutputHandler):
    def __init__(self, label_widget):
        self.label_widget = label_widget

    def write(self, result):

        if result == "Weak Password":
            color = "red"

        elif result == "Medium Password":
            color = "orange"

        else:
            color = "green"

        self.label_widget.config(text=f"Strength: {result}", fg=color)


# ==================================================
# FILE OUTPUT
# ==================================================


class FileOutputHandler(OutputHandler):
    def __init__(self, filepath):
        self.filepath = filepath

    def write(self, result):

        with open(self.filepath, "w") as file:
            file.write(f"Password Strength: {result}")


# ==================================================
# PASSWORD GENERATOR
# ==================================================


class PasswordGenerator:
    def __init__(self, length=12, use_symbols=True):
        self.length = length
        self.use_symbols = use_symbols

    def generate(self):

        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        symbols = "!@#$%^&*()_+-="

        password = [
            random.choice(lowercase),
            random.choice(uppercase),
            random.choice(digits),
        ]

        if self.use_symbols:
            password.append(random.choice(symbols))

        all_chars = lowercase + uppercase + digits

        if self.use_symbols:
            all_chars += symbols

        while len(password) < self.length:
            password.append(random.choice(all_chars))

        random.shuffle(password)

        return "".join(password)


# ==================================================
# PASSWORD ANALYZER
# ==================================================


class PasswordAnalyzer:
    def analyze(self, password):

        score = 0

        if len(password) >= 12:
            score += 1

        if any(char.isdigit() for char in password):
            score += 1

        if any(char.isupper() for char in password):
            score += 1

        if any(char in "!@#$%^&*()_+-=" for char in password):
            score += 1

        if score <= 1:
            return "Weak Password"

        elif score <= 3:
            return "Medium Password"

        else:
            return "Strong Password"


# ==================================================
# MAIN WINDOW
# ==================================================

root = tk.Tk()

root.title("Password Checker")

root.geometry("400x420")

root.resizable(False, False)

analyzer = PasswordAnalyzer()


# ==================================================
# FUNCTIONS
# ==================================================


def check_password():

    mode = mode_var.get()

    if mode == "UI":
        reader = UIInputHandler(password_entry)

        writer = UIOutputHandler(result_label)

    else:
        reader = FileInputHandler("password.txt")

        writer = FileOutputHandler("result.txt")

    password = reader.read()

    # ERROR MESSAGE FOR EMPTY UI INPUT
    if mode == "UI" and password == "":
        messagebox.showerror("Input Error", "Please enter a password.")

        return

    result = analyzer.analyze(password)

    writer.write(result)

    # COLOR RESULT
    if result == "Weak Password":
        result_label.config(text=f"Strength: {result}", fg="red")

    elif result == "Medium Password":
        result_label.config(text=f"Strength: {result}", fg="orange")

    else:
        result_label.config(text=f"Strength: {result}", fg="green")

    # SHOW RESULT IN UI TOO
    if result == "Weak Password":
        result_label.config(text=f"Strength: {result}", fg="red")

    elif result == "Medium Password":
        result_label.config(text=f"Strength: {result}", fg="orange")

    else:
        result_label.config(text=f"Strength: {result}", fg="green")


def generate_password():

    length = int(length_var.get())

    use_symbols = symbols_var.get()

    generator = PasswordGenerator(length, use_symbols)

    password = generator.generate()

    password_entry.delete(0, tk.END)

    password_entry.insert(0, password)

    check_password()


# ==================================================
# UI
# ==================================================

title_label = tk.Label(
    root, text="Password Strength Checker", font=("Arial", 16, "bold")
)

title_label.pack(pady=15)


# MODE SELECTION

mode_var = tk.StringVar(value="UI")

mode_label = tk.Label(root, text="Choose Mode")

mode_label.pack()

mode_menu = tk.OptionMenu(root, mode_var, "UI", "FILE")

mode_menu.pack(pady=5)


# PASSWORD INPUT

password_entry = tk.Entry(root, width=30, font=("Arial", 14))

password_entry.pack(pady=10)


# BUTTONS

check_button = tk.Button(root, text="Check Password", width=20, command=check_password)

check_button.pack(pady=5)


generate_button = tk.Button(
    root, text="Generate Password", width=20, command=generate_password
)

generate_button.pack(pady=5)


# PASSWORD LENGTH

length_var = tk.StringVar(value="12")

length_label = tk.Label(root, text="Password Length")

length_label.pack(pady=(15, 5))

length_menu = tk.OptionMenu(root, length_var, "12", "18", "24")

length_menu.pack()


# SYMBOL OPTION

symbols_var = tk.BooleanVar(value=True)

symbols_checkbox = tk.Checkbutton(root, text="Include Symbols", variable=symbols_var)

symbols_checkbox.pack(pady=10)


# RESULT LABEL

result_label = tk.Label(root, text="Strength: ", font=("Arial", 14, "bold"))

result_label.pack(pady=20)


# RUN PROGRAM

root.mainloop()
