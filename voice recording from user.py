import sounddevice as sd
from scipy.io.wavfile import write

# Settings
duration = 5  # seconds
fs = 44100    # sample rate

# Record audio
print("Recording...")
audio = sd.rec(int(duration * fs), samplerate=fs, channels=2)
sd.wait()  # Wait until recording is finished

# Save audio to a WAV file
write('output.wav', fs, audio)

print(f"Audio recorded and saved as 'output.wav'")
