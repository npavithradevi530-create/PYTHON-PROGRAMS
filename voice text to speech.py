import tkinter as tk
from tkinter import messagebox
import pyttsx3

# Function to convert text to speech
def speak_text():
    text = text_entry.get()
    if text:
        engine.say(text)
        engine.runAndWait()
    else:
        messagebox.showwarning("Input Error", "Please enter some text to speak.")

# Initialize the pyttsx3 engine
engine = pyttsx3.init()
engine.setProperty('rate', 100)    # Speed percent (can go over 100)
engine.setProperty('volume', 1.0)  # Volume 0-1

# Create the main window
root = tk.Tk()
root.title("Text-to-Speech Application")

# Create and place the label
label = tk.Label(root, text="Enter text to speak:")
label.pack(pady=10)

# Create and place the text entry
text_entry = tk.Entry(root, width=100)
text_entry.pack(pady=20)

# Create and place the speak button
speak_button = tk.Button(root, text="Speak", command=speak_text)
speak_button.pack(pady=10)

# Run the main loop
root.mainloop()
