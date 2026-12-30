import speech_recognition as sr
import webbrowser as web
import pyttsx3 as tts

from dotenv import dotenv_values
from datetime import datetime as time
from urllib.parse import quote
from difflib import get_close_matches

# ---------------------------------------------
# Environment Configuration
# ---------------------------------------------

config = dotenv_values(".env")

# ---------------------------------------------
# Speech Recognition Configuration
# ---------------------------------------------

recognizer = sr.Recognizer()

# ---------------------------------------------
# Text-to-Speech Configuration
# ---------------------------------------------

ttsEngine = tts.init()
voices = ttsEngine.getProperty('voices')

VOICE_ID = config.get("VOICE_ID")
VOICE_RATE = int(config.get("TTS_RATE") or "175")
VOICE_VOLUME = float(config.get("TTS_VOLUME") or "1.0")

if not VOICE_ID:
    raise ValueError("VOICE_ID is missing from .env")

ttsEngine.setProperty('voice', VOICE_ID)
ttsEngine.setProperty('rate', VOICE_RATE)
ttsEngine.setProperty('volume', VOICE_VOLUME)


# ---------------------------------------------
# Text-to-Speech Function
# ---------------------------------------------

def speak(text: str):
    ttsEngine.say(text)
    ttsEngine.runAndWait()


# ---------------------------------------------
# Greeting Function
# ---------------------------------------------

def greet() -> str:

    hour = time.now().hour

    if 5 <= hour < 12:
        return "Good morning"

    elif 12 <= hour < 17:
        return "Good afternoon"

    else:
        return "Good evening"


# ---------------------------------------------
# Wake Word Detection
# ---------------------------------------------

def is_wake_word(command: str) -> bool:

    wake_words = ["sia", "siya", "sya", "see ya"]

    command = command.lower().strip()

    words = command.split()

    for word in words:

        if word in wake_words:
            return True

        if get_close_matches(word, wake_words, n=1, cutoff=0.80):
            return True

    return False


# ---------------------------------------------
# YouTube Music Function
# ---------------------------------------------

def play_music(song: str):

    song = song.strip()

    if not song:
        speak("Please tell me which song you want to play.")
        return

    speak(f"Searching YouTube for {song}")

    youtube_url = (
        f"https://www.youtube.com/results?search_query={quote(song)}"
    )

    web.open(youtube_url)


# ---------------------------------------------
# Rule-Based Command Processing
# ---------------------------------------------

def process_command(command: str):

    command = command.lower().strip()

    if "open google" in command:

        speak("Opening Google")
        web.open("https://google.com")

    elif "open youtube" in command:

        speak("Opening YouTube")
        web.open("https://youtube.com")

    elif "open linkedin" in command:

        speak("Opening LinkedIn")
        web.open("https://linkedin.com")

    elif command.startswith("play "):

        song = command.removeprefix("play ").strip()
        play_music(song)

    else:

        speak("Please give an appropriate command")

    print(f"Command: {command}")


# ---------------------------------------------
# Main Execution
# ---------------------------------------------

if __name__ == "__main__":

    LOOP_STATE = True

    print("Sia is running...")

    while LOOP_STATE:

        try:

            with sr.Microphone() as source:

                print("\nListening for wake word...")

                recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.5
                )

                audio = recognizer.listen(
                    source=source,
                    timeout=5,
                    phrase_time_limit=3
                )

            print("Recognizing wake word...")

            command = recognizer.recognize_google(audio)

            print(f"Heard: {command}")

            if is_wake_word(command):

                speak(
                    f"{greet()} Ayush. "
                    "How may I help you today?"
                )

                with sr.Microphone() as source:

                    print("Sia is active. Listening for command...")

                    audio = recognizer.listen(
                        source=source,
                        timeout=5,
                        phrase_time_limit=7
                    )

                print("Recognizing command...")

                command = recognizer.recognize_google(audio)

                print(f"Heard command: {command}")

                process_command(command=command)

        except sr.WaitTimeoutError:

            print("No speech detected. Listening again...")

        except sr.UnknownValueError:

            print("Could not understand the audio.")

        except sr.RequestError as E:

            print(f"Speech recognition service error: {E}")

        except KeyboardInterrupt:

            print("\nSia is shutting down...")
            LOOP_STATE = False

        except Exception as E:

            print(f"Error: {E}")

    ttsEngine.stop()
