def add_bread(bread):
    if bread == 's':
        return "Sourdough"
    elif bread == 'w':
        return "Wheat"
    elif bread == 'r':
        return "Rye"

def add_meat(veg):
    if veg:
        return " with Imitation Chicken"
    return " with Chicken"

def with_side(side):
    if side:
        return " with fries"
    return ""
   
def read_order(yuz, guz, quz):
    print(yuz + guz)
    if side:
        vuz = with_side(quz)
        print(vuz)

bread = input("Bread (r for rye, w for wheat, s for sourdough): ")
veg = input("Vegetarian? (y/n): ") == "y"
side = input("With fries? (y/n): ") == "y"

pax = add_bread(bread)

foo = add_meat(veg)

read_order(pax, foo, side)