import pyperclip

from auto_house.other import copy_paste


def ladder(x, y, z):
    x1 = x - 1
    y1 = y + 3
    z1 = z - 1
    x2 = x
    y2 = y
    z2 = z - 1
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} ladder[facing=south] replace")
    copy_paste()
    
    
    
