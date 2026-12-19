# Campus-Navigation-System 
# Campus Navigation with Dynamic Road Restrictions

# Project Description

Campus Navigation with Dynamic Road Restrictions is a Python-based navigation system designed to help users find suitable routes between different locations within a college campus.

The project represents the college campus as a weighted graph, where locations are represented as vertices and roads connecting them are represented as edges.

Each road contains information about distance, estimated travelling time, wheelchair accessibility, and road availability.

The system uses **Dijkstra's Algorithm** to find the shortest-distance route and **Breadth First Search (BFS)** to find a route with the minimum number of roads. It also allows users to specify mandatory intermediate locations, choose wheelchair-accessible routes, and block roads dynamically.

# Features

- Campus Graph Representation: Represents campus locations and connecting roads using Python dictionaries and lists.
- Shortest Route Calculation:Uses Dijkstra's Algorithm to find the route with minimum total distance.
- Alternative Route: Uses Breadth First Search (BFS) to find a route with the minimum number of roads.
- Mandatory Intermediate Locations: Allows users to specify locations that must be visited in a given order.
- Wheelchair Accessibility: Filters out roads that are not wheelchair-accessible when required.
- Dynamic Road Restrictions: Allows users to block a road and recalculate the route.
- Route Information:Displays the selected route, total travelling distance, estimated travelling time, and number of intermediate locations.
- Invalid Input Handling: Checks whether entered campus locations and roads are valid.

# Technologies Used

- **Programming Language:** Python
- **Data Structures:** Lists and Dictionaries
- **Algorithms:** Dijkstra's Algorithm and Breadth First Search (BFS)
- **Python Concepts:** Functions, Loops, Conditional Statements, and String Operations

No external Python libraries are required.

# ▶️ Run Instructions

Follow these steps to run the project on your computer.

**Step 1: Clone the repository**

Open your terminal or command prompt and execute:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Open the project folder**

```bash
cd YOUR_PROJECT_FOLDER
```

**Step 3: Run the Python program**

```bash
python main.py
```

If your system uses `python3`, run:

```bash
python3 main.py
```

**Step 4: Enter the required information**

- Enter your starting location.
- Enter your destination.
- Specify whether you need a wheelchair-accessible route.
- Enter mandatory intermediate locations if required.
- Choose whether to block a road.

The program will display the shortest route, alternative route, and updated route after road blockage when requested.

#📍 Sample Campus Locations

The project currently includes the following campus locations:

1. Main Gate
2. CSE
3. Library
4. Canteen
5. Auditorium

# 🎯 Learning Outcomes

Through this project, I learned about:

- Representing real-world problems using graphs.
- Implementing graph traversal and shortest-path algorithms.
- Working with Python lists and dictionaries.
- Applying Python fundamentals to solve a real-world navigation problem.




