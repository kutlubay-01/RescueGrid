import pandas as pd
import streamlit as st

from environment import create_grid, add_rubble, place_victim
from search1 import generate_grid_search_path
from sensor import read_sensor

THRESHOLD = 95 # Minimum sensor reading to detect a victim

# Creating a scenario with a grid, rubble, and a victim
def reset_grid():
    ss = st.session_state
    ss.grid = add_rubble(create_grid())
    ss.victim = place_victim()
    ss.planned_path = generate_grid_search_path()
    ss.step_index = 0
    ss.drone = ss.planned_path[0]
    ss.sensor_readings = [[None] * 10 for _ in range(10)]  # Initialize sensor readings grid
    ss.found = None
    ss.finished = False

if "grid" not in st.session_state:
    reset_grid()

# Step through the planned path
def step():
    ss = st.session_state
    if ss.finished:
        return
    x, y = ss.drone 
    ss.sensor_readings[y][x] = read_sensor(ss.drone, ss.victim)
    if ss.sensor_readings[y][x] >= THRESHOLD:
        ss.found = ss.drone
        ss.finished = True
        return
    ss.step_index += 1
    if ss.step_index >= len(ss.planned_path):
        ss.finished = True
    else:
        ss.drone = ss.planned_path[ss.step_index]

def run_simulation():
    while not st.session_state.finished:
        step()

st.title("RescueGrid", text_alignment = "center", icon = "🚁")
col1, col2, col3 = st.columns(3)
col1.button("Step by step search ", on_click = step, key= "step", icon = "⏭️")
col2.button("Run Search", on_click = run_simulation, key= "run", icon = "▶️")
col3.button("Reset the grid", on_click = reset_grid, key = "reset", icon = "🔄")

