from environment import create_grid
grid =create_grid()

def generate_grid_search_path(size=10):
    path=[]
    for y in range(size):
        if y%2==0:
            for x in range(size):
                path.append((x,y))
        else:
            for x in range(size -1 ,-1,-1):
                path.append((x,y)) 
    return path
path = generate_grid_search_path()
print(path)

print("Total coordinate:",len(path))
print("First coordinate:",path[0])
print("Last coordinate:",path[-1])

print("DRONE MOVEMENT STARTED")
for coordinate in path:
    print("Drone position:",coordinate)

for coordinate in path:
    x,y = coordinate
    print("Drone position:",(x,y))
    print("Grid cell:",grid[y][x])


visited=set()
for coordinate in path :
    if coordinate not in visited:
        visited.add(coordinate)
        print("New cell visited:",coordinate)
    else:
        print("Alread visited:",coordinate)

print("Total visited cells:",len(visited))
