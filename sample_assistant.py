import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("How can I assist you today?")

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language="en-in")
        print(f"You said: {command}\n")
    except Exception as e:
        print("Could not understand. Please say that again.")
        return ""
    return command.lower()

def run_assistant():
    greet()
    while True:
        command = take_command()

        if 'google' in command:
            speak("What should I search on Google?")
            query = take_command()
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Searching Google for {query}")

        elif 'youtube' in command:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")

        elif 'time' in command:
            strTime = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {strTime}")

        elif 'play music' in command:
            music_dir = "C:\\Users\\YourName\\Music"  # Change this to your music folder path
            songs = os.listdir(music_dir)
            if songs:
                os.startfile(os.path.join(music_dir, songs[0]))
                speak("Playing music")
            else:
                speak("No music files found in your directory")

        elif 'wikipedia' in command:
            speak("What should I search on Wikipedia?")
            topic = take_command()
            try:
                # result = wikipedia.summary(topic, sentences=2)
      
                speak("According to Wikipedia")
                # speak(result)
            except:
                speak("Sorry, I couldn't find that on Wikipedia.")

        elif 'exit' in command or 'bye' in command:
            speak("Goodbye! Have a nice day.")
            break

        elif command != "":
            speak("I'm sorry, I didn't get that. Can you please repeat?")

# Start assistant
run_assistant()
