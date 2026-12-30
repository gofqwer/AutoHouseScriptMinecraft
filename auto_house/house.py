import pydirectinput
import pyperclip
from auto_house.other import copy_paste

pydirectinput.PAUSE = 0.0

def house(x: float, y: float, z: float, block: str):
    
    #floor
    x1 = x + 4
    y1 = y - 1
    z1 = z - 4
    x2 = x - 5
    y2 = y - 1
    z2 = z + 5
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    

    #wall 1
    x1 = x + 4
    y1 = y + 3
    z1 = z + 5
    x2 = x - 5
    y2 = y 
    z2 = z + 5
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    
    #wall 2
    x1 = x - 5
    y1 = y
    z1 = z + 5
    x2 = x - 5
    y2 = y + 3
    z2 = z - 4
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    
    # wall 3
    x1 = x + 4 
    y1 = y + 3
    z1 = z + 5
    x2 = x + 4
    y2 = y
    z2 = z - 4
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    # wall 4
    x1 = x + 4
    y1 = y + 3
    z1 = z - 4
    x2 = x - 5
    y2 = y
    z2 = z - 4
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    
    #ceiling
    x1 = x + 4
    y1 = y + 3
    z1 = z - 4
    x2 = x - 5
    y2 = y + 3
    z2 = z + 5
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    
    #for ladder
    # pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    # copy_paste()

