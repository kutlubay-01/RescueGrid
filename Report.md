# RescueGrid - Project Report

## 1. Introduction

RescueGrid is a Python-based drone simulation designed to locate trapped survivors in disaster areas. The main goal is to compare Systematic Grid Search and Adaptive Search algorithms using simulated sensor data and evaluate their efficiency.

## 2. Related Work

Unmanned Aerial Vehicles (UAVs) are increasingly used in search and rescue operations. They help rescue teams monitor areas and detect possible victims [1].

Lyu et al. [1] discuss UAV technologies and their applications in search and rescue. Choset and Pignon [2] introduce a systematic coverage path planning method based on back-and-forth movement.

RescueGrid applies these concepts in a simplified simulation using a virtual drone, a 10×10 grid, and a serpentine search path.


## 3. Requirements and Scope

### Functional requirements

- A 10x10 grid with rubble density from 0 to 3 in each cell.
- One victim at a random cell.
- A drone that starts at (0,0) and a noisy sensor that gives a score from 0 to 100.
- Two search algorithms: Grid Search and Adaptive Search.
- A basic streamlit interface that shows the grid, the drone and the search result.

### Non-functional requirements

- Simple to use, readable code, repeatable test.

### Scope

- MVP: grid, one sensor, Grid search, simple interface.
- Final version: Adaptive search, heatmap, comparison of two algorithms.
- Out of scope: real drones, real sensors, real rubble, and devices carried by the victim.

## 4. Design

### 4.1 Environment

RescueGrid uses a 10×10 grid. Each cell is represented by an (x, y) coordinate, where x represents the column and y represents the row. In Python, cells are accessed using `grid[y][x]`.

### 4.2 Search Algorithm

The drone follows a serpentine search pattern. It moves from left to right on even rows and from right to left on odd rows.

The algorithm generates 100 unique coordinates, covering the entire grid. The drone starts at (0, 0) and finishes at (0, 9).

### 4.3 Sensor and Detection

A simulated sensor calculates readings based on the distance between the drone and the hidden victim. Random noise is added to the readings.

If the sensor reading reaches or exceeds 95, the victim is considered detected and the search stops.

### 4.4 Testing

The algorithm was tested for path length, unique coordinates, valid boundaries, and adjacent movements.

## 5. Team Contributions

## 6. Testing

## 7. AI Usage

## 8. Conclusion

## 9.References

[1] Lyu, M., Zhao, Y., Huang, C., and Huang, H. (2023). "Unmanned Aerial Vehicles for Search and Rescue: A Survey." *Remote Sensing*, 15(13), 3266. https://doi.org/10.3390/rs15133266

[2] Choset, H., and Pignon, P. (1997). "Coverage Path Planning: The Boustrophedon Decomposition." *Proceedings of the 1st International Conference on Field and Service Robotics*, 216–222.
