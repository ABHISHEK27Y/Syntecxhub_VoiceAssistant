import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import subprocess
import wikipedia

# Initialize text-to-speech engine
# SAPI5 is the Speech API on Windows
engine = pyttsx3.init('sapi5') 
voices = engine.getProperty('voices')
if voices:
    # Set to female voice if available (index 1 is often female on Windows), otherwise use default
    engine.setProperty('voice', voices[1].id if len(voices) > 1 else voices[0].id)
    
def speak(text):
    """Convert text to speech"""
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen to microphone and return recognized text"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        # Adjust for ambient noise
        recognizer.pause_threshold = 1
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            # Listen to the user
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            print("Recognizing...")
            # Use Google's Speech Recognition API
            query = recognizer.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
        except sr.WaitTimeoutError:
            print("Listening timed out while waiting for phrase to start.")
            return "None"
        except sr.UnknownValueError:
            print("Could not understand the audio. Please say that again.")
            return "None"
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            return "None"
        except Exception as e:
            print(f"An error occurred during recognition: {e}")
            return "None"
    return query.lower()

def execute_command(query):
    """Map commands to actions via rule mapping"""
    if query == "none":
        return True # Keep listening if nothing was understood

    # Action: Tell time
    if 'time' in query:
        strTime = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {strTime}")

    # Action: Search web (Wikipedia)
    elif 'wikipedia' in query:
        speak('Searching Wikipedia...')
        query = query.replace("wikipedia", "").strip()
        try:
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(results)
        except wikipedia.exceptions.DisambiguationError as e:
            speak("There are multiple results for this query. Please be more specific.")
        except wikipedia.exceptions.PageError:
            speak("I could not find any page matching your query.")
        except Exception as e:
            speak(f"An error occurred while fetching wikipedia: {e}")

    # Action: Search web (Google)
    elif 'search' in query or 'google' in query:
        query = query.replace("search", "").replace("google", "").strip()
        speak(f"Searching Google for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    # Action: Open a website
    elif 'open youtube' in query:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    # Action: Open Desktop App (Notepad, Calculator)
    elif 'open notepad' in query:
        speak("Opening Notepad")
        try:
            subprocess.Popen(['notepad.exe'])
        except Exception as e:
            speak("Failed to open notepad.")
        
    elif 'open calculator' in query:
        speak("Opening Calculator")
        try:
            subprocess.Popen(['calc.exe'])
        except Exception as e:
            speak("Failed to open calculator.")

    # Action: Stop / Exit
    elif 'stop' in query or 'exit' in query or 'quit' in query or 'goodbye' in query:
        speak("Goodbye! Have a great day.")
        return False
        
    else:
        speak("I am not sure how to help with that. Please try another command.")

    return True

def main():
    speak("Hello! I am your personal voice assistant. How can I help you today?")
    running = True
    while running:
        query = listen()
        running = execute_command(query)

if __name__ == "__main__":
    # Robust start check: ensure PyAudio is installed correctly
    try:
        import pyaudio
    except ImportError:
        print("=====================================================")
        print("CRITICAL ERROR: PyAudio is not installed or configured.")
        print("PyAudio is required by SpeechRecognition to access your microphone.")
        print("Please install it using: pip install PyAudio")
        print("If you are on Windows and getting C++ errors, try: pip install pipwin && pipwin install pyaudio")
        print("=====================================================")
        exit(1)
        
    main()
