import networkx as nx
import math

# Create road network
graph = nx.Graph()

positions = {
    "A": (0, 0),
    "B": (2, 2),
    "C": (2, 0),
    "D": (4, 2),
    "E": (4, 0),
    "Hospital": (6, 1)
}

graph.add_weighted_edges_from([
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "D", 3),
    ("B", "C", 3),
    ("C", "E", 2),
    ("D", "E", 3),
    ("D", "Hospital", 4),
    ("E", "Hospital", 3)
])


# BFS Algorithm
def bfs_route(start, end):
    return nx.shortest_path(graph, start, end)


# DFS Algorithm
def dfs_route(start, end):
    tree = nx.dfs_tree(graph, source=start)
    return nx.shortest_path(tree, start, end)


# Heuristic function
def heuristic(a, b):
    return math.dist(positions[a], positions[b])


# A* Algorithm
def astar_route(start, end):
    return nx.astar_path(
        graph,
        start,
        end,
        heuristic=heuristic,
        weight="weight"
    )


# Calculate route distance
def route_distance(path):
    return sum(
        graph[a][b]["weight"]
        for a, b in zip(path, path[1:])
    )


if __name__ == "__main__":

    print("TrafficVision AI - Route Planning")

    for name, function in [
        ("BFS", bfs_route),
        ("DFS", dfs_route),
        ("A*", astar_route)
    ]:
        path = function("A", "Hospital")

        print("\nAlgorithm:", name)
        print("Route:", " -> ".join(path))
        print("Distance:", route_distance(path), "km")