import time
from auto_house.front import front
from auto_house.door import door
from auto_house.ladder import ladder
from auto_house.window import window
from auto_house.house import house
from auto_house.alttabminecraft import activate_minecraft
from auto_house.other import reg_data
from auto_house.roof import create_roof


def main():
    #пока дом будет из одних блоков, потом мб сделаю если захочу выбор
    #дом всегда направлен дверью на юг (south)
    cords = reg_data()
    x = cords[0]
    y = cords[1]
    z = cords[2]
    is_active = activate_minecraft()
    if is_active == False:
        print("Perhaps you haven’t launched Minecraft.")
    else:
        time.sleep(1.5)
        print("Сreating parts of a house..")
        house(x=x, y=y, z=z, block ="spruce_planks")
        print("Creating roof..")
        create_roof(x=x, y=y, z=z, block="spruce_fence", stairs="stone_brick_stairs")
        print("Creating other parts house..")
        door(x=x, y=y, z=z, block="spruce_door")
        ladder(x=x, y=y, z=z)
        window(x=x, y=y, z=z)
        front(x=x, y=y, z=z, fence="spruce_fence", light="lantern", trapdoor="spruce_trapdoor")
        print("The construction is completed.")

        
    

if __name__ == "__main__":
    main()
    
#по планам доделать крышу дома, и освещение, чтобы само добовлялось
