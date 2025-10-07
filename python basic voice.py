##import pyttsx3

# Initialize the TTS engine
#engine = pyttsx3.init()

# Set properties before adding anything to the queue
#engine.setProperty('rate', 150)    # Speed percent (can go over 100)
#engine.setProperty('volume', 0.9)  # Volume 0-1

# Queue the entered text
#engine.say("Hello, how are you doing today?")

# Blocks while processing all the currently queued commands
#engine.runAndWait()


import pyttsx3

engine = pyttsx3.init()

# Get details of all voices available
voices = engine.getProperty('voices')
for voice in voices:
    print(f"Voice: {voice.name}, ID: {voice.id}")

# Use a specific voice
engine.setProperty('voice', voices[1].id)  # 0 for male, 1 for female

engine.say("Hello, this is a female voice.")
engine.runAndWait()

