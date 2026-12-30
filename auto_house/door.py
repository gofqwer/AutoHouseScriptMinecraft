import pyperclip

from auto_house.other import copy_paste


def door(x, y, z, block):
    x1 = x - 1
    y1 = y
    z1 = z + 5
    
    #left low
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{block}[facing=north, half=lower] replace")
    copy_paste()
    #right low
    pyperclip.copy(f"/setblock {x1+1} {y1} {z1} minecraft:{block}[facing=north, half=lower, hinge=right] replace")
    copy_paste()
    #left top
    pyperclip.copy(f"/setblock {x1} {y1+1} {z1} minecraft:{block}[facing=north, half=upper] replace")
    copy_paste()
    #right top
    pyperclip.copy(f"/setblock {x1+1} {y1+1} {z1} minecraft:{block}[facing=north, half=upper, hinge=right] replace")
    copy_paste()