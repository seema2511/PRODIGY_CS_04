
import tkinter as tk

window = tk.Tk()
window.title("Simple Keylogger")
window.geometry("450x350")

recording = False

def start_recording():
    global recording
    recording = True
    status_label.config(text="Recording Started")

def stop_recording():
    global recording
    recording = False
    status_label.config(text="Recording Stopped")

def on_key_press(event):
    if recording:
        key = event.keysym
        with open("keylog.txt", "a") as file:
            file.write(key + "\n")
            file.flush()

def clear_input():
    input_box.delete("1.0", tk.END)

heading = tk.Label(
    window,
    text="Simple Keyboard Input Logger",
    font=("Arial", 14, "bold")
)
heading.pack(pady=15)

instruction = tk.Label(
    window,
    text="Type sample text in the box below:"
)
instruction.pack()

input_box = tk.Text(window, height=7, width=40)
input_box.pack(pady=10)

input_box.bind("<KeyPress>", on_key_press)

start_button = tk.Button(
    window,
    text="Start Recording",
    command=start_recording
)
start_button.pack(pady=5)

stop_button = tk.Button(
    window,
    text="Stop Recording",
    command=stop_recording
)
stop_button.pack(pady=5)

clear_button = tk.Button(
    window,
    text="Clear Text",
    command=clear_input
)
clear_button.pack(pady=5)

status_label = tk.Label(
    window,
    text="Status: Not Recording"
)
status_label.pack(pady=10)

window.mainloop()