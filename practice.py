def add_bread(bread):
    if bread == 's':
        return "Sourdough"
    elif bread == 'w':
        return "Wheat"
    elif bread == 'r':
        return "Rye"

def add_meat(kosher):
    if kosher:
        return "Chicken"
    return "Pork"

def bev(drink):
    if drink:
        return "and a drink"
    return ""

def with_side(side):
    if side == "y":
        return " with fries"
    return ""

    
def is_combo(drink, side):
    if drink and side:
        return True
    return False

def read_order(yuz, guz, quz, juz, fuz, koo):
    if is_combo(fuz, koo):
        order = guz + " on " + yuz + " sandwich " + " combo meal"
    elif fuz:
        order = guz + " on " + yuz + " sandwich " + quz
    elif koo:
        order = guz + " on " + yuz + " sandwich " + juz
    print(order)


bread = input("Bread (r for rye, w for wheat, s for sourdough): ")
kosher = input("Kosher? (y/n): ") == "y"
drink = input("With a drink? (y/n): ") == "y"
side = input("With fries? (y/n): ") == "y"

pax = add_bread(bread)

foo = add_meat(kosher)

quz = bev(drink)

juz = with_side(side)

read_order(pax, foo, quz, juz, drink, side)