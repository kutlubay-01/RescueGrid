# RescueGrid

RescueGrid is a Python-based search and rescue simulation
designed to locate trapped survivors in disaster areas
using simulated drone movements and sensor data.

The project aims to compare Systematic Grid Search and
Adaptive Search algorithms in terms of search efficiency.

## Current Features

- 10x10 disaster environment
- Random rubble density and victim placement
- Systematic Grid Search
- Distance-based sensor simulation with random noise
- Interactive Streamlit interface
- Victim location estimation

## Screenshot
<img width="1068" height="797" alt="Ekran görüntüsü 2026-12-23 151305" src="https://github.com/user-attachments/assets/0bef5187-997f-4449-aebd-efd85c1dad2d" />

![RescueGrid Interface]

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/kutlubay-01/RescueGrid.git
```

### 2. Navigate to the project folder

```bash
cd RescueGrid
```

### 3. Install the required libraries

```bash
python -m pip install streamlit pandas
```

## How to Run

Start the application using:

```bash
python -m streamlit run main.py
```

The application will open in your web browser.

## How to Use

- **Step by Step Search:** Scan one cell at a time.(first version only contains systematic grid search)
- **Run Search:** Run the search automatically.
- **Reset the Grid:** Generate a new disaster scenario.
- **Development Mode:** Display the actual victim position
  and check the detection accuracy.

## Future Development

- Adaptive Search algorithm
- Search algorithm performance comparison
- Further testing and optimization
