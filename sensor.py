import math
import random

def calculate_distance(drone_position, victim_position):
    dx , dy = drone_position
    vx , vy = victim_position
    distance = math.sqrt((dx - vx) ** 2 + (dy - vy) ** 2)
    return distance

def read_sensor(drone_position, victim_position):
    distance = calculate_distance(drone_position, victim_position)
    
    noise = random.randint(-10,10) #I added some noise to the make sensor reading more realistic.
    
    signal = 100 - distance * 20 + noise #I tried some other formulas.But this seems simple and correct.
    
    return max(0,min(100,signal))
