import pandas as pd
import streamlit as st

from environment import create_grid, add_rubble, place_victim
from search import generate_grid_search_path
from sensor import read_sensor

THRESHOLD = 95 # Minimum sensor reading to detect a victim

# Creating a scenario with a grid, rubble, and a victim
def reset_grid():
    ss = st.session_state #We use session state to in each rerun it would't be create a new grid and victim.
    ss.grid = add_rubble(create_grid())
    ss.victim = place_victim()
    ss.planned_path = generate_grid_search_path()
    ss.step_index = 0
    ss.drone = ss.planned_path[0]
    ss.sensor_readings = [[None] * 10 for _ in range(10)]  # Initialize sensor readings grid
    ss.victim_score = round(read_sensor(ss.victim, ss.victim))
    ss.found = None
    ss.finished = False

if "grid" not in st.session_state:
    reset_grid()
if "victim_score" not in st.session_state:
    st.session_state.victim_score = round(read_sensor(st.sessions_state.victim, st.session_state.victim))

# Step through the planned path
def step():
    ss = st.session_state
    if ss.finished:
        return
    x, y = ss.drone 
    ss.sensor_readings[y][x] = round(read_sensor(ss.drone, ss.victim))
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
st.markdown(
    '<div style= "text-align: center; font-size: 18px; color: #FFF8E7";>A python-based search and rescue simulation in a disaster area .</div>',
    unsafe_allow_html = True,)
col1, col2, col3 = st.columns(3)
col1.button("Step by step search ", on_click = step, key= "step", icon = "⏭️")
col2.button("Run Search", on_click = run_simulation, key= "run", icon = "▶️")
col3.button("Reset the grid", on_click = reset_grid, key = "reset", icon = "🔄")

# Display the grid and sensor readings
DRONE = "🚁"
def display_cell(x, y):
    if (x, y) == st.session_state.drone:
        return DRONE
    value = st.session_state.sensor_readings[y][x]
    return " " if value is None else str(value)

def color(v):
    if v == DRONE:
        return "background-color: #800020"
    if v == " ":
        return "background-color: #FDBCB4"
    return "background-color: #F08080"

table = pd.DataFrame([[display_cell(x, y) for x in range(10)] for y in range(10)])
st.dataframe(table.style.map(color))

#Search result
ss = st.session_state
scanned = sum(v is not None for row in ss.sensor_readings for v in row)
if ss.found:
    st.success(f"Estimated location: {ss.found} ({scanned} cell scanned)")
elif ss.finished:
    st.warning("No cell exceeding the threshold was found.")
else:
    st.info(f"Scanned cell: {scanned}")

if st.checkbox("Development mode", key = "dev"):
    st.write("Real victim:", ss.victim)
    st.write("Score of victim:", ss.victim_score)
    if ss.found:
        st.write("Is the prediction correct?", ss.found == ss.victim)