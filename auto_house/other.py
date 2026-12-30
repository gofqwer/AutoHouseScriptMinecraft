import time

import pydirectinput

pydirectinput.PAUSE = 0.0

def copy_paste(delay=0.2):

    pydirectinput.press("t")
    time.sleep(delay)

    pydirectinput.keyDown("ctrl")
    pydirectinput.press("v")
    pydirectinput.keyUp("ctrl")

    time.sleep(0.1)

    pydirectinput.press("enter")

    # print(pyperclip.paste())
    
def reg_data():
    while True:
        i = str(input("Enter cords(x y z): "))
        parts = i.split(" ")
        if len(parts) < 3:
            print("The coordinates must consist of 3 parts!")
            continue
        try:
            cords = list(map(int, parts))
        except ValueError:
            print("The coordinates must be integers!")
            continue
        
        return cords