from search import generate_grid_search_path
import random
def is_valid_position(x,y,size=10):
    return 0 <= x < size and 0 <= y < size
path=generate_grid_search_path()
print(path)
assert len(path) == 100
assert len(set(path))==100

for x,y in path:
    assert 0 <= x < 10
    assert 0 <= y < 10

for i in range (len(path)-1):
    x1,y1 = path[i]
    x2,y2 = path[i+1]

    distance =abs(x2-x1)+abs(y2-y1)
    assert distance ==1
print("ALL GRID SEARCH TESTS PASSED!")

valid_count=0
invalid_count=0
for i in range(100):
    x=random.randint(-2,12)
    y=random.randint(-2,12)
    result = is_valid_position(x,y)
    if result:
        valid_count +=1
    else:
        invalid_count +=1
    expected= 0 <= x < 10 and 0 <= y <10
    assert result == expected
print("valid coordinates:",valid_count)
print("Invalid coordinates :",invalid_count)
print("100 random boundary tests passed!")

visited =set()
for coordinate in path:
    if coordinate not in visited:
        visited.add(coordinate)
    else:
        print("Already visited:",coordinate)
print("Total visited cells:",len(visited))
