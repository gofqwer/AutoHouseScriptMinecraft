import pyperclip

from auto_house.other import copy_paste


def window(x, y, z):
    x1 = x - 3
    y1 = y + 1
    z1 = z + 5
    x2 = x - 4
    y2 = y + 1
    z2 = z + 5
    #1
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:glass_pane replace")
    copy_paste()
    #2
    pyperclip.copy(f"/fill {x1+6} {y1} {z1} {x2+6} {y2} {z2} minecraft:glass_pane replace")
    copy_paste()
    #3
    pyperclip.copy(f"/fill {x1-2} {y1} {z1-5} {x2-1} {y2} {z2-4} minecraft:glass_pane replace")
    copy_paste()
    #4
    pyperclip.copy(f"/fill {x1-2} {y1} {z1-2} {x2-1} {y2} {z2-1} minecraft:glass_pane replace")
    copy_paste()
    #5
    pyperclip.copy(f"/fill {x1-2} {y1} {z1-7} {x2-1} {y2} {z2-8} minecraft:glass_pane replace")
    copy_paste()
    #6
    pyperclip.copy(f"/fill {x1-1} {y1} {z1-9} {x2+1} {y2} {z2-9} minecraft:glass_pane replace")
    copy_paste()
    #7
    pyperclip.copy(f"/fill {x1+2} {y1} {z1-9} {x2+4} {y2} {z2-9} minecraft:glass_pane replace")
    copy_paste()
    #8
    pyperclip.copy(f"/fill {x1+5} {y1} {z1-9} {x2+7} {y2} {z2-9} minecraft:glass_pane replace")
    copy_paste()
    #9
    pyperclip.copy(f"/fill {x1-2+9} {y1} {z1-5} {x2-1+9} {y2} {z2-4} minecraft:glass_pane replace")
    copy_paste()
    #10
    pyperclip.copy(f"/fill {x1-2+9} {y1} {z1-2} {x2-1+9} {y2} {z2-1} minecraft:glass_pane replace")
    copy_paste()
    #11
    pyperclip.copy(f"/fill {x1-2+9} {y1} {z1-7} {x2-1+9} {y2} {z2-8} minecraft:glass_pane replace")
    copy_paste()
    
