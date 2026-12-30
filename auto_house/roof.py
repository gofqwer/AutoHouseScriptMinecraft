
import pyperclip

from auto_house.other import copy_paste


def create_roof(x: float, y: float, z: float, block: str, stairs: str):
    #1 side
    x1 = x + 4
    y1 = y + 4
    z1 = z + 5
    x2 = x - 5
    y2 = y + 4
    z2 = z + 5
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    
    #2 side
    x1 = x - 5
    y1 = y + 4
    z1 = z + 5
    x2 = x - 5
    y2 = y + 4
    z2 = z - 4
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    
    #3 side
    x1 = x + 4
    y1 = y + 4
    z1 = z - 4
    x2 = x - 5
    y2 = y + 4
    z2 = z - 4
        
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    
    #4 side
    x1 = x + 4
    y1 = y + 4
    z1 = z + 5
    x2 = x + 4
    y2 = y + 4
    z2 = z - 4
    
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{block} replace")
    copy_paste()
    
    #stairs lvl 1
    x1 = x - 6
    y1 = y + 3
    z1 = z + 6
    x2 = x - 6
    y2 = y + 3
    z2 = z - 5
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    
    #left
    #stairs lvl 2 
    x1 = x - 5
    y1 = y + 4
    z1 = z + 6
    
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #lvl 3
    pyperclip.copy(f"/setblock {x1+1} {y1+1} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #lvl 4
    pyperclip.copy(f"/setblock {x1+2} {y1+2} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #lvl 5
    pyperclip.copy(f"/setblock {x1+3} {y1+3} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #lvl 6
    pyperclip.copy(f"/setblock {x1+4} {y1+4} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    
    #right
    z1 -= 11
    
    #stairs lvl 2   
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #lvl 3
    pyperclip.copy(f"/setblock {x1+1} {y1+1} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #lvl 4
    pyperclip.copy(f"/setblock {x1+2} {y1+2} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #lvl 5
    pyperclip.copy(f"/setblock {x1+3} {y1+3} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #lvl 6
    pyperclip.copy(f"/setblock {x1+4} {y1+4} {z1} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    
    #fill east side
    #1
    x1 = x - 1 
    y1 = y + 8
    z1 = z - 5
    x2 = x - 1
    y2 = y + 8
    z2 = z + 6
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #2
    pyperclip.copy(f"/fill {x1-1} {y1-1} {z1} {x2-1} {y2-1} {z2} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    #3
    pyperclip.copy(f"/fill {x1-2} {y1-2} {z1} {x2-2} {y2-2} {z2} minecraft:{stairs}[facing=east] replace")
    copy_paste()
    
    
    #side west
    #stairs lv1 1
    x1 = x + 5
    y1 = y + 3
    z1 = z + 6
    x2 = x + 5
    y2 = y + 3
    z2 = z - 5
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    
    #left
    #stairs lvl 2 
    x1 = x + 4
    y1 = y + 4
    z1 = z + 6
    
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #lvl 3
    pyperclip.copy(f"/setblock {x1-1} {y1+1} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #lvl 4
    pyperclip.copy(f"/setblock {x1-2} {y1+2} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #lvl 5
    pyperclip.copy(f"/setblock {x1-3} {y1+3} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #lvl 6
    pyperclip.copy(f"/setblock {x1-4} {y1+4} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    
    #right
    z1 -=11
    
    #stairs lvl 2   
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #lvl 3
    pyperclip.copy(f"/setblock {x1-1} {y1+1} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #lvl 4
    pyperclip.copy(f"/setblock {x1-2} {y1+2} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #lvl 5
    pyperclip.copy(f"/setblock {x1-3} {y1+3} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #lvl 6
    pyperclip.copy(f"/setblock {x1-4} {y1+4} {z1} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    
    #fill west side
    #1
    x1 = x
    y1 = y + 8
    z1 = z + 6
    x2 = x 
    y2 = y + 8
    z2 = z - 5
    pyperclip.copy(f"/fill {x1} {y1} {z1} {x2} {y2} {z2} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #2
    pyperclip.copy(f"/fill {x1+1} {y1-1} {z1} {x2+1} {y2-1} {z2} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    #3
    pyperclip.copy(f"/fill {x1+2} {y1-2} {z1} {x2+2} {y2-2} {z2} minecraft:{stairs}[facing=west] replace")
    copy_paste()
    
    
    #under 1
    #right
    x1 = x + 4  
    y1 = y + 3
    z1 = z - 5
    #1
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    #2
    pyperclip.copy(f"/setblock {x1-1} {y1+1} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    #3
    pyperclip.copy(f"/setblock {x1-2} {y1+2} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    #4
    pyperclip.copy(f"/setblock {x1-3} {y1+3} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    #5
    pyperclip.copy(f"/setblock {x1-4} {y1+4} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    
    #left
    x1 = x - 5  
    y1 = y + 3
    z1 = z - 5
    #1
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    #2
    pyperclip.copy(f"/setblock {x1+1} {y1+1} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    #3
    pyperclip.copy(f"/setblock {x1+2} {y1+2} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    #4
    pyperclip.copy(f"/setblock {x1+3} {y1+3} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    #5
    pyperclip.copy(f"/setblock {x1+4} {y1+4} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    
    #under 2
    #right
    x1 = x - 5  
    y1 = y + 3
    z1 = z + 6
    #1
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    #2
    pyperclip.copy(f"/setblock {x1+1} {y1+1} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    #3
    pyperclip.copy(f"/setblock {x1+2} {y1+2} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    #4
    pyperclip.copy(f"/setblock {x1+3} {y1+3} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    #5
    pyperclip.copy(f"/setblock {x1+4} {y1+4} {z1} minecraft:{stairs}[half=top, facing=west] replace")
    copy_paste()
    
    #left
    x1 = x + 4 
    y1 = y + 3
    z1 = z + 6
    #1
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    #2
    pyperclip.copy(f"/setblock {x1-1} {y1+1} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    #3
    pyperclip.copy(f"/setblock {x1-2} {y1+2} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    #4
    pyperclip.copy(f"/setblock {x1-3} {y1+3} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    #5
    pyperclip.copy(f"/setblock {x1-4} {y1+4} {z1} minecraft:{stairs}[half=top, facing=east] replace")
    copy_paste()
    
    
    #porch
    
    x1 = x - 1
    y1 = y + 2
    z1 = z + 6
    #1
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{stairs}[half=bottom, facing=north] replace")
    copy_paste()
    #2
    pyperclip.copy(f"/setblock {x1+1} {y1} {z1} minecraft:{stairs}[half=bottom, facing=north] replace")
    copy_paste()
    #3
    pyperclip.copy(f"/setblock {x1+2} {y1} {z1} minecraft:{stairs}[half=bottom, facing=west] replace")
    copy_paste()
    #4
    pyperclip.copy(f"/setblock {x1-1} {y1} {z1} minecraft:{stairs}[half=bottom, facing=east] replace")
    copy_paste()
    
    
    
    
    
    
    
    
    
    
    

 
    
    
    
    
    
    
    
    
    
