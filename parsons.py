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




#TODO: change this (likely changing these lines and possibly adding new functions) to check for edge cases for the inputs. Also, make sure that all code used is novice-friendly (e.g. sometimes .strip().lower() would be useful to check for things like the == “y” line, but this might not be something they’ve learned in 8A).
 
age = int(input("Age (years): "))
has_waiver = input("Waiver for minor? (y/n): ") == "y"
water_liters = float(input("Water carried (liters): "))
has_flashlight = input("Flashlight? (y/n): ") == "y"
arrival_hour = int(input("Arrival hour (0-23): "))
distance_km = float(input("Planned distance (km): "))


result = ""
if not passes_eligibility(age, has_waiver):
        result = "DENIED"


elif not passes_safety_gear(water_liters, has_flashlight, arrival_hour):
       result = "DENIED"
else:
       result = assign_zone(distance_km)
print(result)




#TODO: Try running the entire program and testing it with many different examples. We don’t want to confuse our participants by giving them unintentionally buggy
