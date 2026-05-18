#  Python User Authentication System

A simple command-line user authentication system built with Python.  
It allows users to register, login, and change their password with strong password validation rules.

---

## Features

- User registration system
- Login authentication
- Password change functionality
- Strong password validation system:
  - At least 10 characters
  - At least 3 uppercase letters
  - At least 3 lowercase letters
  - At least 3 digits
  - At least 1 special character
  - No spaces allowed
- User data is stored in a local `users.txt` file

---

## Project Structure

project-folder/

   main.py        # Main program file
   users.txt      # User database file (auto-created)
   README.md      # Project documentation

---

## How It Works

### 1. Register
- User enters username and password
- Password is checked against security rules
- If valid, user is saved to `users.txt`

### 2. Login
- User enters credentials
- System checks stored data
- Login is successful if credentials match

### 3. Change Password
- User enters username and old password
- If correct, new password is validated and updated

---

## How to Run

Make sure Python is installed:

python --version

Run the program:

python main.py

---

## Menu

1-Register  
2-Login  
3-Change Password  
4-Exit  

---

## Learning Goals

This project helps you understand:

- File handling in Python
- String operations
- Loops and conditionals
- Basic authentication logic
- Input validation systems

---

## Future Improvements

- Password hashing (security upgrade)
- Session system (login state tracking)
- GUI version (Tkinter)
- Database integration (SQLite)
- Password recovery system

---

## Author

Python practice project for learning authentication systems.