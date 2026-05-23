import speech_recognition as sr

print("Starting the script...")

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Microphone activated, listening...")
        audio = recognizer.listen(source)

    try:
        print("Recognizing speech...")
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
    except sr.RequestError:
        print("Could not request results; check your network connection.")

if __name__ == "__main__":
    print("Running the listen function...")
    listen()


# cheak microphone 
import speech_recognition as sr

recognizer = sr.Recognizer()
with sr.Microphone() as source:
    print("Say something!")
    audio = recognizer.listen(source)

print("Done listening!")

#basic test
import speech_recognition as sr

recognizer = sr.Recognizer()
with sr.Microphone() as source:
    print("Please speak something:")
    audio = recognizer.listen(source)
    print("Audio captured, processing...")

try:
    print("You said: " + recognizer.recognize_google(audio))
except sr.UnknownValueError:
    print("Could not understand audio")
except sr.RequestError:
    print("Error with the Google API")