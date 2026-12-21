from environment import create_grid
grid =create_grid()

def generate_grid_search_path(size=10):
    path=[]
    for y in range(size):
        if y%2 == 0:
            for x in range(size):
                path.append((x,y))
        else:
            for x in range(size -1 ,-1,-1):
                path.append((x,y)) 
    return path
