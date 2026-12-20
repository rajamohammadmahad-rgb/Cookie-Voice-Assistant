# Cookie – Python Voice Assistant

Cookie is a Python-based voice assistant that uses speech recognition and text-to-speech to interact with users and execute basic voice commands.

## Features

- Voice recognition using Google Speech Recognition.
- Text-to-speech responses using gTTS.
- Wake-word activation using "Cookie".
- Add tasks to a temporary task list.
- List pending tasks.
- Open Google and YouTube through voice commands.

## Technologies Used

- Python
- SpeechRecognition
- Google Text-to-Speech (gTTS)
- PyAudio
- Pydub
- PyAutoGUI
- Webbrowser

## Installation

1. Clone the repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python main.py
```

## Usage

Activate the assistant by saying "Cookie".

Once activated, you can use commands such as:

- "Add a task"
- "List tasks"
- "Open YouTube"
- "Open Google"
- "Exit"

## Future Improvements

- Persistent task storage.
- Additional voice commands.
- Improved wake-word detection.
- More advanced AI integration.
