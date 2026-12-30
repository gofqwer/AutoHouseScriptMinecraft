import pyperclip

from auto_house.other import copy_paste




def front(x, y, z, fence, light, trapdoor):
    x1 = x - 2
    y1 = y
    z1 = z + 6
    
    #fence
    #1
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{fence}")
    copy_paste()
    #2
    pyperclip.copy(f"/setblock {x1} {y1+1} {z1} minecraft:{fence}")
    copy_paste()
    #3
    pyperclip.copy(f"/setblock {x1} {y1} {z1 + 1} minecraft:{fence}")
    copy_paste()
    #4
    pyperclip.copy(f"/setblock {x1 + 3} {y1} {z1} minecraft:{fence}")
    copy_paste()
    #5
    pyperclip.copy(f"/setblock {x1 + 3} {y1+1} {z1} minecraft:{fence}")
    copy_paste()
    #6
    pyperclip.copy(f"/setblock {x1 + 3} {y1} {z1 + 1} minecraft:{fence}")
    copy_paste()
    
    #light
    x1 = x - 2
    y1 = y + 1
    z1 = z + 7
    #1
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{light}")
    copy_paste()
    #2
    pyperclip.copy(f"/setblock {x1 + 3} {y1} {z1} minecraft:{light}")
    copy_paste()
    #3
    x1 = x - 5 #-10
    y1 = y + 5 #69
    z1 = z + 5 #25
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{light}")
    copy_paste()
    #4
    pyperclip.copy(f"/setblock {x1} {y1} {z1 - 9} minecraft:{light}")
    copy_paste()
    #5
    pyperclip.copy(f"/setblock {x1+9} {y1} {z1-9} minecraft:{light}")
    copy_paste()
    #6
    pyperclip.copy(f"/setblock {x1+9} {y1} {z1} minecraft:{light}")
    copy_paste()
    
    
    #trapdoor
    x1 = x - 6
    y1 = y + 1
    z1 = z + 5
    #1
    pyperclip.copy(f"/setblock {x1} {y1} {z1} minecraft:{trapdoor}[open=true, facing=west]")
    copy_paste()
    #2
    pyperclip.copy(f"/setblock {x1} {y1} {z1-3} minecraft:{trapdoor}[open=true, facing=west]")
    copy_paste()
    #3
    pyperclip.copy(f"/setblock {x1} {y1} {z1-6} minecraft:{trapdoor}[open=true, facing=west]")
    copy_paste()
    #4
    pyperclip.copy(f"/setblock {x1} {y1} {z1-9} minecraft:{trapdoor}[open=true, facing=west]")
    copy_paste()
    #5
    pyperclip.copy(f"/setblock {x1+1} {y1} {z1-10} minecraft:{trapdoor}[open=true, facing=north]")
    copy_paste()
    #6
    pyperclip.copy(f"/setblock {x1+4} {y1} {z1-10} minecraft:{trapdoor}[open=true, facing=north]")
    copy_paste()
    #7
    pyperclip.copy(f"/setblock {x1+7} {y1} {z1-10} minecraft:{trapdoor}[open=true, facing=north]")
    copy_paste()
    #8
    pyperclip.copy(f"/setblock {x1+10} {y1} {z1-10} minecraft:{trapdoor}[open=true, facing=north]")
    copy_paste()
    #9
    pyperclip.copy(f"/setblock {x1+11} {y1} {z1-9} minecraft:{trapdoor}[open=true, facing=east]")
    copy_paste()
    #10
    pyperclip.copy(f"/setblock {x1+11} {y1} {z1 - 6} minecraft:{trapdoor}[open=true, facing=east]")
    copy_paste()
    #11
    pyperclip.copy(f"/setblock {x1+11} {y1} {z1 - 3} minecraft:{trapdoor}[open=true, facing=east]")
    copy_paste()
    #12
    pyperclip.copy(f"/setblock {x1+11} {y1} {z1} minecraft:{trapdoor}[open=true, facing=east]")
    copy_paste()
    #13
    pyperclip.copy(f"/setblock {x1+10} {y1} {z1+1} minecraft:{trapdoor}[open=true, facing=south]")
    copy_paste()
    #14
    pyperclip.copy(f"/setblock {x1+1} {y1} {z1+1} minecraft:{trapdoor}[open=true, facing=south]")
    copy_paste()   

    