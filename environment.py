import random

def create_grid():
    grid = [[0 for x in range (10)]
            for y in range(10)]
    return grid

def add_rubble(grid):
        for y in range(10):
                for x in range(10):
                        grid[y][x] = random.randint(0 , 3)
                        
        return grid
     
def place_victim():
        x= random.randint(0,9)
        y= random.randint(0,9)
        return (x,y)