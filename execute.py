import os
import pyautogui as writer
from known_apps import apps

def do(text):
    if(text.startswith("open ")):
        task = text.replace("open", "", 1).strip()
        exe = apps.get(task)
        if(exe):
            os.system(f"start {exe}")
        else:
            os.system(f"start https://www.{task}.com")

    elif(text == "type"):
        to_type = text.replace("type", "", 1)
        print(f"Typing: {to_type}")
        writer.typewrite(to_type, interval=0.05)

    elif(text == "enter"):
        print("Pressing: enter")
        writer.press("enter")

    elif(text == "sleep"):
        print("Going into sleep mode")
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

    elif(text == "shutdown"):
        os.system("shutdown /s /t 1")
