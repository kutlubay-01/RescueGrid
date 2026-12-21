from search import generate_grid_search_path
path=generate_grid_search_path()
print=(path)
print=("Total coordinates:",len(path))
print("First coordinate:",path[0])
print("Last coordinate :",path[-1])
print("Unique coordinates :",len(set(path)))