
import speech_recognition as sr # user input recognizer
import pyaudio as pa
import webbrowser as web # web support
import pyttsx3 as tts # text to speech
from dotenv import dotenv_values

import logging

# ---------------------------------------------
# Environment Configuration
# ---------------------------------------------

config = dotenv_values(".env")

# initialized voice recognizer
recoginizer = sr.Recognizer()

# initialized engine Text - To - Voice
ttsEngine = tts.init()
voices = ttsEngine.getProperty('voices')

# ---------------------------------------------
# Logging Configuration
# ---------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

# ---------------------------------------------
# Text-to-Speech Configuration
# ---------------------------------------------

VOICE_ID = config.get("VOICE_ID")
VOICE_RATE = int(config.get("TTS_RATE"))
VOICE_VOLUME = float(config.get("TTS_VOLUME"))

if not VOICE_ID:
    raise ValueError("TTS_VOICE_ID is missing from .env")

ttsEngine.setProperty('voice', VOICE_ID)
ttsEngine.setProperty('rate', VOICE_RATE)
ttsEngine.setProperty('volume', VOICE_VOLUME)


def speak(text: str):
    ttsEngine.say(text)
    ttsEngine.runAndWait()


if __name__ == "__main__":
    speak(text="Hello Ayush. I am Sia, your rule-based voice agent.")
