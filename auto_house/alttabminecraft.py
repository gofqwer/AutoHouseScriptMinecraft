
import time
import pygetwindow as gw
import pydirectinput

pydirectinput.PAUSE = 0.0

def close_menu_minecraft():
    pydirectinput.press("esc")
    
def activate_minecraft():
    try:
        # Найти окно, заголовок которого содержит "Minecraft"
        mc_windows = gw.getWindowsWithTitle("Minecraft")
        if mc_windows:
            mc_window = mc_windows[0]
            # Если окно свёрнуто, сначала восстановить
            if mc_window.isMinimized:
                mc_window.restore()
            # Активировать окно (вывести на передний план и дать фокус ввода)
            mc_window.activate()
            time.sleep(0.2)  # Подождать завершения переключения фокуса
            close_menu_minecraft()
        else:
            print("Window Minecraft not found")
            return False
    except Exception as e:
        print(f"The window could not be activated.: {e}")