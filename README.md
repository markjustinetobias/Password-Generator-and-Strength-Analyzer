# Password Strength Checker and Generator

## Description

The Password Strength Checker and Generator is a Python desktop application built with Tkinter. It allows users to generate secure passwords and analyze their strength based on password length, uppercase letters, numbers, and special characters. The application supports both user interface input and file-based input/output using object-oriented programming principles and abstract classes.

## Features

* Check password strength
* Generate secure random passwords
* Support for UI and file input modes
* Save password strength results to a file
* Customizable password length
* Optional symbol inclusion
* Color-coded strength indicators
* Object-Oriented Programming (OOP) implementation
* Uses abstract classes for input and output handling

## Technologies Used

* Python 3
* Tkinter
* Object-Oriented Programming (OOP)
* Abstract Base Classes (ABC)

## How to Use

### UI Mode

1. Launch the application.
2. Select **UI** mode.
3. Enter a password in the input field.
4. Click **Check Password**.
5. View the password strength result.

### Generate Password

1. Select the desired password length.
2. Choose whether to include symbols.
3. Click **Generate Password**.
4. The generated password will appear in the input field.
5. The application automatically analyzes its strength.

### File Mode

1. Create a file named `password.txt`.
2. Enter a password inside the file.
3. Select **FILE** mode.
4. Click **Check Password**.
5. The result will be saved to `result.txt`.

## Password Strength Criteria

The application evaluates passwords using the following criteria:

* Password length of at least 12 characters
* Contains uppercase letters
* Contains numbers
* Contains special characters

### Strength Ratings

| Score | Rating          |
| ----- | --------------- |
| 0 - 1 | Weak Password   |
| 2 - 3 | Medium Password |
| 4     | Strong Password |

## Class Structure

### Abstract Classes

* `InputHandler`
* `OutputHandler`

### Input Classes

* `UIInputHandler`
* `FileInputHandler`

### Output Classes

* `UIOutputHandler`
* `FileOutputHandler`

### Core Classes

* `PasswordGenerator`
* `PasswordAnalyzer`

## Project Objectives

* Demonstrate Object-Oriented Programming concepts
* Implement abstraction using abstract classes
* Create a user-friendly password security tool
* Support multiple input and output methods
* Encourage stronger password practices

## Future Improvements

* Password history
* Password entropy calculation
* Dark mode interface
* Additional password strength rules
* Export results to different file formats
* Improved graphical interface

## Author

Developed as a Python OOP project using Tkinter for password generation and strength analysis.

## License

This project is intended for educational purposes only.
