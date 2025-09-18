import speech_recognition as sr
import time
from execute import do

print("Hello sir! How may i help you?")

r = sr.Recognizer()
mic = sr.Microphone()
r.pause_threshold = 0.5

with mic as source:
    r.adjust_for_ambient_noise(source)

def callback(recognizer, audio):
    try:
        text = recognizer.recognize_google(audio).lower()
        print(text)
        do(text)
    except sr.UnknownValueError:
        return
    except sr.RequestError:
        print("Sorry, an error occurred...")

r.listen_in_background(mic, callback)


while True:
    time.sleep(1)
