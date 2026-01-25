def good_to_go(foo, var):
    if foo and var:
        return True
    return False
   
def passes_eligibility(age, has_waiver):
    """
    Stage 1: Determine if the hiker passes the eligibility gate.
    Returns:
        bool: True if eligible, False otherwise.
    """
    if age < 12:
        return False
    if 12 <= age < 18 and not has_waiver:
        return False
    return True


def arriving_at_night(arrival_hour):
    """
    Helper: Return True if arrival time is considered night (flashlight required).
    Night is arrival at or after 18, or before 6.
    """
    return (arrival_hour >= 18) or (arrival_hour < 6)


def passes_safety_gear(water_liters, has_flashlight, arrival_hour):
    """
    Stage 2: Determine if the hiker passes the safety gear gate.
    Returns:
        bool: True if sufficiently prepared, False otherwise.
    """
    if water_liters < 1.0:
        return False
    if arriving_at_night(arrival_hour) and not has_flashlight:
        return False
    return True

def assign_zone(distance_km):
    """
    Stage 3: Assign a zone based on planned distance.
    Returns:
        str: "LONG HIKE", "MEDIUM HIKE", or "SHORT HIKE"
    """
    if distance_km >= 16:
        return "LONG HIKE"
    elif distance_km >= 8:
        return "MEDIUM HIKE"
    else:
        return "SHORT HIKE "

def verdict(bax, bar, qux):
    if bax:
        print(qux)
    else:
        print(bar)

def denial_reason(foo, var): 
    if not foo and not var:
        return "Failed Eligibility and Safety"
    elif not foo:
        return "Failed Eligibility"
    elif not var: 
        return "Failed Safety"
    else:
        return ""
    
age = int(input("Age (years): "))
has_waiver = input("Waiver for minor? (y/n): ") == "y"
water_liters = float(input("Water carried (liters): "))
has_flashlight = input("Flashlight? (y/n): ") == "y"
arrival_hour = int(input("Arrival hour (0-23): "))
distance_km = float(input("Planned distance (km): "))

foo = passes_eligibility(age, has_waiver)

var = passes_safety_gear(water_liters, has_flashlight, arrival_hour)

bar = denial_reason(foo, var)

bax = good_to_go(foo, var) 

qux = assign_zone(distance_km)

if bax:
    print(qux)
else: 
    print(bar)