import speech_recognition as sr 
from gtts import gTTS
import winsound
from pydub import AudioSegment
import pyautogui
import webbrowser
command_list = ["add a task","list tasks","open google","open youtube","exit"]
print("List of Possible Commands: " + f"{command_list}")
def listen_for_commands():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening for Commands..")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:",command)
        return command.lower()
    except sr.UnknownValueError:
        print("Could not understand audio, please try again.")
        return None
    except sr.RequestError:
        print("Unable to access the Google Speech Recognition API.")
        return None

def respond(response_text):
    print(response_text)
    tts = gTTS(text=response_text,lang='en')
    tts.save("response.mp3")
    sound = AudioSegment.from_mp3("response.mp3")
    sound.export("response.wav", format="wav")
    winsound.PlaySound("response.wav", winsound.SND_FILENAME)
def main():
    talking = True
    listening_to_task = False
    tasks = []
    assistant_active = False
    while talking:
        command = listen_for_commands()
        if command is None:
            continue
        triggerKeyWord = "cookie"
        if not assistant_active:
            if triggerKeyWord in command:
                assistant_active = True
                respond("yes sir")
                command = command.replace(triggerKeyWord, "").strip()
            else:
                print("Assistant is not Active, Activate it by calling its name (Cookie)")
        if triggerKeyWord == command:
             respond("yes sir")
        if listening_to_task and assistant_active:
                command = command.replace(triggerKeyWord, "").strip()
                tasks.append(command)
                listening_to_task = False
                respond("Adding " + command + " to your task list, you have " + str(len(tasks)) + " currently in your list.")
        elif assistant_active:
                    if "add a task" in command:
                        listening_to_task = True
                        respond("sure, what is the task?")
                    elif "list tasks" in command:
                        if len(tasks) == 0:
                            respond("currently you have no tasks pending")
                        else:
                            respond("sure, here are your current tasks: ")
                            for task in tasks:
                                respond("You currently have "  + f"{len(tasks)}" + " " + "pending")
                                respond(task)

                    elif "open google" in command:
                        respond("Opening Google")
                        webbrowser.open("https://www.google.com/")
                    elif "open youtube" in command:
                        webbrowser.open("https://www.youtube.com/")
                    elif "exit" in command:
                        talking = False
                    elif command != "cookie" and command not in command_list:
                        print("Sorry command not recognized")
        
if __name__ == "__main__":
    main()