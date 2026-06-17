# Large-Scale Train Route Planner: Dijkstra vs BFS 🚆

This repository contains the Final Exam Capstone Project for the Design and Analysis of Algorithms (DAA) course. It implements and compares two fundamental graph traversal algorithms—**Dijkstra's Algorithm** and **Breadth-First Search (BFS)**—on a massive, real-world spatial graph of the German railway network.

## 📌 Project Overview
When planning a train journey, passengers face a trade-off between:
1. **Minimum Cost/Distance:** Finding the shortest physical path in kilometers (Solved using Dijkstra's Algorithm).
2. **Minimum Hops/Transits:** Finding a route that requires the fewest station transfers (Solved using BFS).

This project models this dilemma using a generated sparse graph of **~13,700 train stations** (Vertices) and their geographical connections (Edges) calculated via the Haversine formula and K-Nearest Neighbors (KNN).

## 🗂️ Project Structure
Ensure your directories are structured as follows before running the scripts:

    train_route_planner/
    │
    ├── data/
    │   ├── train_stations_europe.csv    # (Required) Raw dataset
    │   ├── filtered_vertices_DE.csv     # (Auto-generated) German stations
    │   └── generated_edges_DE.csv       # (Auto-generated) Station connections
    │
    ├── src/
    │   ├── generator.py                 # Graph pre-processing (Haversine + KNN)
    │   ├── graph_loader.py              # Parses CSVs into Python Dictionary (Adjacency List)
    │   ├── algorithms.py                # Core Dijkstra, BFS, and backtracking logic
    │   ├── main.py                      # Interactive CLI to find routes
    │   └── benchmark.py                 # Empirical performance testing & plotting
    │
    ├── README.md
    └── Laporan_Final_DAA.pdf            # Final analysis report


## ⚙️ Prerequisites
- **Python 3.8+** installed on your machine.
- The raw dataset `train_stations_europe.csv` must be placed inside the `data/` folder.
- Install the required library for data visualization:
  
      pip install matplotlib

## 🚀 How to Run the Program

You must execute the scripts in the following order. All commands should be run from the **root directory** of the project (`train_route_planner/`).

### Step 1: Generate the Spatial Graph
Before running any algorithms, you must generate the nodes and edges for the German railway network. This script processes the raw CSV, calculates geographical distances, and creates a sparse graph.

    python src/generator.py

*Note: This process may take 1-2 minutes. Once finished, it will output `filtered_vertices_DE.csv` and `generated_edges_DE.csv` into the `data/` folder.*

### Step 2: Run the Interactive Route Planner (Demo)
To test the correctness of the algorithms, launch the interactive Command Line Interface.

    python src/main.py

- **Manual Input:** You can type the exact Station IDs to find a route between them.
- **Auto Mode:** Simply type `auto` when prompted for the Origin ID. The program will automatically find a guaranteed connected pair of stations and demonstrate the differing routes chosen by Dijkstra (shortest distance) and BFS (fewest transits). Type `keluar` to exit.

### Step 3: Run the Performance Benchmark
To measure the empirical time complexity across 5 different input sizes (V = 1000 to 13700) and generate the performance graph:

    python src/benchmark.py

*Note: The script will print the execution times in the terminal and automatically display a Matplotlib line chart comparing the O(E log V) curve of Dijkstra against the O(V + E) linear line of BFS. The chart is also saved as `benchmark_plot.png`.*

## 🔬 Algorithmic Complexity
* **Dijkstra's Algorithm (Min-Priority Queue):** `O(E log V)` — Optimizes for physical distance. Slower at massive scales due to binary heap reorganization overhead.
* **Breadth-First Search (Deque):** `O(V + E)` — Optimizes for minimum hops. Strictly linear and faster as it ignores edge weights.

## 👤 Author
* **[Nama Lengkap Kamu]** - Sole Contributor (Full Project Lifecycle: Design, Prove, Build, Measure).
