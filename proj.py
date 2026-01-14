import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import datetime


engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id) 

def speak(text):
    
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def take_command():
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return query.lower()

# Main Program Loop
if __name__ == "__main__":
    speak("salaam everyone ! , I am a desktop assistant. maked by group second?")
    
    while True:
        query = take_command()

        # Commands check 
        if 'open google' in query:
            speak("Opening Google")
            webbrowser.open("google.com")

        elif 'open youtube' in query:
            speak("Opening Youtube")
            webbrowser.open("youtube.com")

        elif  'time' in query:
           strTime = datetime.datetime.now().strftime("%H:%M:%S")
           speak(f"Sir, the time is {strTime}")

        elif 'open notepad' in query:
            speak("Opening Notepad")
            os.system("notepad.exe")

        elif 'exit' in query or 'stop' in query:
            speak("Goodbye everyone! Have a nice day.")
            break