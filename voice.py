import speech_recognition as sr
import pyttsx3
import time

speaking = False  # stays global

WAKE_WORD = "jarvis"

# Text-to-Speech
def speak(text):


    print(text)
    engine = pyttsx3.init("sapi5")
    engine.setProperty("rate", 175)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

    time.sleep(0.4)            
    



# Speech Recognition
def listen():

    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 0.8
    recognizer.dynamic_energy_threshold = True

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text.lower()

    except sr.UnknownValueError:
        print("Couldn't understand audio")
    except sr.RequestError:
        print("Network / Google API error")

    return ""


# Assistant Loop
def assistant():
    speak("Assistant ready. Say the wake word.")

    active = False

    while True:
        command = listen()

        if not command:
            continue

        # jarvis sleeping
        if not active:
            if WAKE_WORD in command:
                speak("Yes?")
                active = True
            continue

        # jarvis awake
        if "exit" in command or "quit" in command:
            speak("Goodbye!")
            break

        speak(command)   # do something cool here later
        active = False   # go back to sleep



# Main
if __name__ == "__main__":
    assistant()
