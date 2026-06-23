# Personal Voice Assistant

This is an end-to-end Personal Voice Assistant created as part of the Syntecxhub Artificial Intelligence Internship (Task 4, Project 1).

## Features
- **Speech-to-Text**: Listens to user voice commands using the `SpeechRecognition` library and Google's recognition API.
- **Text-to-Speech**: Responds back using the `pyttsx3` library.
- **Rule Mapping**: Recognizes specific command phrases and performs corresponding actions.
- **Robust Error Handling**: Gracefully handles unrecognized audio, timeouts, and API request errors.

## Prerequisites & Installation

1. Ensure you have Python 3.x installed.
2. Ensure you have a working microphone.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

> **Note for Windows Users**: Installing `PyAudio` via pip can sometimes fail due to missing C++ build tools. If `pip install PyAudio` fails, you can download the appropriate pre-compiled wheel file (`.whl`) from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) (unofficial binaries) or use `pipwin`:
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```

## How to Run

1. Open your terminal or command prompt.
2. Navigate to this project directory.
3. Run the script:
   ```bash
   python assistant.py
   ```
4. Wait for the assistant to greet you and print "Listening...".

## Sample Commands

Try saying any of the following commands clearly into your microphone:

- **"What is the time?"** or **"Tell me the time"** -> The assistant will speak the current local time.
- **"Open notepad"** -> The assistant will launch the Windows Notepad application.
- **"Open calculator"** -> The assistant will launch the Windows Calculator.
- **"Open YouTube"** -> The assistant will open YouTube in your default web browser.
- **"Search [topic]"** or **"Google [topic]"** -> The assistant will perform a Google search for the specified topic.
- **"[topic] Wikipedia"** -> The assistant will summarize the Wikipedia page for the specified topic.
- **"Stop"** or **"Exit"** -> The assistant will say goodbye and terminate the program.

## Architecture & Modular Design

- `listen()`: Captures audio and handles API errors or unintelligible speech.
- `execute_command(query)`: Maps parsed text commands to physical actions.
- `speak(text)`: Provides audible feedback to the user.
