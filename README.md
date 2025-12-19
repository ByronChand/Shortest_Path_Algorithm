# Shortest Path Finder Using Dijkstra’s Algorithm

## Overview

This Python script implements **Dijkstra’s algorithm** to compute the shortest path(s) between nodes in a weighted, undirected graph. It works for graphs with positive edge weights and allows you to calculate:

1. The shortest distance from a starting node to **all other nodes**, or
2. The shortest distance to a **specific target node**.

It not only calculates distances but also **keeps track of the actual paths taken**, which makes it very useful for route planning, network analysis, or any application where knowing the path is as important as knowing the distance.

---

## Features

* **Distance Calculation:** Finds the minimum distance from a starting node to every other node.
* **Path Tracking:** Returns the actual sequence of nodes for the shortest path.
* **Flexible Targeting:** You can request paths to all nodes or a single node.
* **Handles Infinite Distances:** Uses `float('inf')` to represent unreachable nodes.

---

## How It Works

The core of the script is the `shortest_path()` function. Here's a step-by-step breakdown of what it does:

1. **Initialization**

   * `distances`: A list that stores the shortest known distance from the starting node to each node. Initialized to infinity (`INF`) except for the starting node, which is 0.
   * `paths`: A list of lists where each sublist stores the actual path taken to reach a node. Initially, each path contains only the node itself.
   * `visited`: A boolean list tracking which nodes have been processed.

2. **Main Loop**
   The algorithm iterates `n` times (where `n` is the number of nodes):

   * **Select the next node**: Pick the unvisited node with the smallest known distance.
   * **Mark as visited**: This node will not be revisited.
   * **Relax edges**: For each neighbor of the current node, calculate the distance if we go through the current node. If this new distance is smaller than the previously known distance, update both `distances` and `paths`.

3. **Handling Target Nodes**

   * If a specific `target_node` is provided, only the path and distance to that node are displayed.
   * If `target_node` is `None`, distances and paths for all reachable nodes are displayed.

4. **Output**

   * Prints the shortest path and distance for each relevant node.
   * Returns two lists: `distances` (minimum distances) and `paths` (shortest paths).

---

## Code Example

```python
INF = float('inf')  # Represents infinite distance

adj_matrix = [
    [0, 5, 3, INF, 11, INF],
    [5, 0, 1, INF, INF, 2],
    [3, 1, 0, 1, 5, INF],
    [INF, INF, 1, 0, 9, 3],
    [11, INF, 5, 9, 0, INF],
    [INF, 2, INF, 3, INF, 0]
]

shortest_path(adj_matrix, start_node=0, target_node=5)
```

**Sample Output:**

```
0-1 distance: 4
Path: 0 -> 2 -> 1

0-2 distance: 3
Path: 0 -> 2

0-3 distance: 4
Path: 0 -> 2 -> 3

0-4 distance: 8
Path: 0 -> 2 -> 4

0-5 distance: 6
Path: 0 -> 2 -> 1 -> 5
```

---

## How to Read the Output

* `0-5 distance: 6` → The shortest distance from node 0 to node 5 is 6.
* `Path: 0 -> 2 -> 1 -> 5` → The actual route taken to reach node 5.

---

## Why This Code Is Useful

* **Graph Analysis:** Quickly find shortest paths in networks like social networks, road maps, or computer networks.
* **Pathfinding Algorithms:** Useful in AI, robotics, and game development for navigation.
* **Educational Tool:** Clearly demonstrates Dijkstra’s algorithm with both distances and paths.

---

## Key Notes / Caveats

* **Only Works for Non-Negative Weights:** Dijkstra’s algorithm assumes all edges have positive weights. Negative weights will produce incorrect results.
* **Time Complexity:** `O(n^2)` due to the use of an adjacency matrix and linear search for the smallest distance. Can be optimized to `O((n + e) log n)` with a priority queue for sparse graphs.
* **Space Complexity:** `O(n^2)` for storing adjacency matrix and `O(n)` for paths and distances.

---

## Customization

* **Adjacency Matrix:** Replace `adj_matrix` with any graph represented as a 2D list of distances. Use `INF` for no connection.
* **Start Node:** Set `start_node` to your node of interest.
* **Target Node:** Optionally set `target_node` to focus on one node, or leave `None` for all nodes.

---

## Conclusion

This script is a clean, readable, and practical implementation of Dijkstra’s algorithm with **both distances and paths**, suitable for learning, experimentation, and small-scale graph analysis. It demonstrates fundamental graph concepts while being easily extensible for more advanced applications.