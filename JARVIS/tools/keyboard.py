import pyautogui
import time


def type_text(text):
    time.sleep(1)
    pyautogui.write(text, interval=0.01)

    return "Text typed successfully."