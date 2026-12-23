import time

import pyautogui


def show():
    while True:
        try:
            x,y = pyautogui.position()
            print(x,y)
            time.sleep(0.5)
        except:
            break

show()  