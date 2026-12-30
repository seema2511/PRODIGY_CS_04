# PRODIGY_CS_04 – Simple Keylogger

## Project Overview

This project is developed as part of the **Cyber Security Internship at Prodigy InfoTech**.

The Simple Keylogger is a Python-based keyboard input logging application that detects and records keystrokes entered within its own graphical interface. The recorded key information is stored in a text file for demonstration and analysis.

## Features

- Detects keyboard events within the application.
- Identifies individual keys using Python's Tkinter event handling.
- Records pressed keys in a text file (`keylog.txt`).
- Saves entries immediately using file handling.
- Provides Start Recording and Stop Recording controls.
- Includes a Clear Text option.
- Simple and user-friendly graphical interface.

## Technologies Used

- **Python 3** – Core programming language.
- **Tkinter** – GUI development and keyboard event handling.
- **File Handling** – Storing recorded keystrokes in a text file.

## Project Structure

```text
PRODIGY_CS_04/
│
├── Simple_Keylogger.py
├── README.md
├── .gitignore
└── screenshots/
```

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/PRODIGY_CS_04.git
```

**2. Navigate to the project directory**

```bash
cd PRODIGY_CS_04
```

**3. Run the Python program**

```bash
python Simple_Keylogger.py
```

**4. Test the application**

- Click on Start Recording.
- Enter sample text in the text box.
- Click on Stop Recording.
- Check `keylog.txt` to view the recorded key information.

## Screenshots

## Screenshots

### 1. Application Output
![Application Output](screenshot/Keylogger_result.png)

### 2. Recorded Keystrokes
![Recorded Keystrokes](screenshot/keylogger.txt.png) 

### 3. Source Code
![Source Code](screenshot/Simple_keylogger_code.png) 

## Learning Outcomes

Through this project, I gained practical experience with:

- Keyboard event handling.
- Python functions and callbacks.
- Tkinter GUI development.
- File creation and writing.
- Real-time input recording within a controlled application.

## Ethical Considerations

This project is designed strictly for educational and demonstration purposes. It records keyboard input only within its own visible application window and does not perform hidden or system-wide keyboard monitoring.

**Developed as part of the Prodigy InfoTech Cyber Security Internship – Task 04.**