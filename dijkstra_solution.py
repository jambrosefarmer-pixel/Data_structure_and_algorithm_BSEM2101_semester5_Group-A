import heapq

# ==========================================
# GRAPH DEFINITIONS (Based on your PDF images)
# ==========================================

# Figure 1 (Nodes A through L)
figure1_graph = {
    'A': {'D': 4},
    'B': {'C': 2, 'D': 8},
    'C': {'B': 2, 'E': 5, 'J': 10},
    'D': {'A': 4, 'B': 8, 'F': 6, 'G': 3, 'H': 9, 'K': 6},
    'E': {'C': 5, 'H': 4, 'I': 9, 'J': 2},
    'F': {'D': 6, 'G': 1, 'K': 7},
    'G': {'D': 3, 'F': 1, 'K': 4},
    'H': {'D': 9, 'E': 4, 'I': 3, 'K': 6},
    'I': {'E': 9, 'H': 3, 'J': 7},
    'J': {'C': 10, 'E': 2, 'I': 7, 'L': 1},
    'K': {'D': 6, 'F': 7, 'G': 4, 'H': 6},
    'L': {'J': 1}
}

# Figure 2 (Nodes A through J)
figure2_graph = {
    'A': {'B': 2, 'D': 15, 'I': 9},
    'B': {'A': 2, 'C': 3, 'D': 5, 'E': 17},
    'C': {'B': 3, 'E': 12, 'F': 18},
    'D': {'A': 15, 'B': 5, 'E': 4, 'G': 6},
    'E': {'B': 17, 'C': 12, 'D': 4, 'F': 13, 'G': 11, 'H': 7},
    'F': {'C': 18, 'E': 13, 'H': 14},
    'G': {'D': 6, 'E': 11, 'H': 19, 'I': 8},
    'H': {'E': 7, 'F': 14, 'G': 19, 'J': 16},
    'I': {'A': 9, 'G': 8, 'J': 1},
    'J': {'H': 16, 'I': 1}
}

# Helper function to ensure graphs are undirected (both ways)
def make_undirected(g):
    for u in list(g):
        for v, w in list(g[u].items()):
            g.setdefault(v, {})
            g[v].setdefault(u, w)
    return g

make_undirected(figure1_graph)
make_undirected(figure2_graph)


# ==========================================
# ALGORITHM 1: DIJKSTRA (Shortest Path)
# ==========================================

def dijkstra(graph, start):
    """Finds shortest paths from start node to all other nodes."""
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {node: None for node in graph}
    pq = [(0, start)]

    while pq:
        current_dist, current = heapq.heappop(pq)
        
        if current_dist > distances[current]:
            continue
            
        for neighbor, weight in graph[current].items():
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))
                
    return distances, previous

def reconstruct_path(previous, start, end):
    """Builds the path list from the 'previous' dictionary."""
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path if path and path[0] == start else []


# ==========================================
# ALGORITHM 2: PRIM'S (Minimum Spanning Tree)
# ==========================================

def prims_algorithm(graph, start='A'):
    """Finds the Minimum Spanning Tree (MST) connecting all nodes."""
    visited = set([start])
    edges = [(weight, start, neighbor) for neighbor, weight in graph[start].items()]
    heapq.heapify(edges)
    
    mst_edges = []
    total_cost = 0
    
    while edges:
        weight, parent, current = heapq.heappop(edges)
        
        if current not in visited:
            visited.add(current)
            mst_edges.append((parent, current, weight))
            total_cost += weight
            
            for neighbor, next_weight in graph[current].items():
                if neighbor not in visited:
                    heapq.heappush(edges, (next_weight, current, neighbor))
                    
    return total_cost, mst_edges


# ==========================================
# ADJACENCY MATRIX PRINTER
# ==========================================

def print_adjacency_matrix(graph):
    nodes = sorted(list(graph.keys()))
    print("     " + " ".join(f"{n:>4}" for n in nodes))
    for row_node in nodes:
        row_values = []
        for col_node in nodes:
            if row_node == col_node:
                row_values.append(f"{0:>4}")
            elif col_node in graph[row_node]:
                row_values.append(f"{graph[row_node][col_node]:>4}")
            else:
                row_values.append(f"{'INF':>4}")
        print(f"{row_node:>3}: " + " ".join(row_values))


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    print("=============================================")
    print("              FIGURE 1 RESULTS               ")
    print("=============================================")
    
    # 1. Dijkstra
    dist1, prev1 = dijkstra(figure1_graph, 'A')
    path1 = reconstruct_path(prev1, 'A', 'L')
    print("\n--- DIJKSTRA'S ALGORITHM ---")
    print(f"Shortest path A -> L: {' -> '.join(path1)}")
    print(f"Total cost: {dist1['L']}")
    
    # 2. Prim's
    mst_cost1, mst_edges1 = prims_algorithm(figure1_graph, 'A')
    print("\n--- PRIM'S ALGORITHM (MST) ---")
    print(f"Total Cost to connect all nodes: {mst_cost1}")
    print("Edges in the MST:")
    for parent, child, weight in mst_edges1:
        print(f"  {parent} -- {child}  (Weight: {weight})")
        
    # 3. Matrix
    print("\n--- ADJACENCY MATRIX ---")
    print_adjacency_matrix(figure1_graph)
    
    print("\n\n")


    print("=============================================")
    print("              FIGURE 2 RESULTS               ")
    print("=============================================")
    
    # 1. Dijkstra (Using J since L doesn't exist)
    dist2, prev2 = dijkstra(figure2_graph, 'A')
    path2 = reconstruct_path(prev2, 'A', 'J')
    print("\n--- DIJKSTRA'S ALGORITHM ---")
    print(f"Shortest path A -> J (furthest node): {' -> '.join(path2)}")
    print(f"Total cost: {dist2['J']}")
    
    # 2. Prim's
    mst_cost2, mst_edges2 = prims_algorithm(figure2_graph, 'A')
    print("\n--- PRIM'S ALGORITHM (MST) ---")
    print(f"Total Cost to connect all nodes: {mst_cost2}")
    print("Edges in the MST:")
    for parent, child, weight in mst_edges2:
        print(f"  {parent} -- {child}  (Weight: {weight})")
        
    # 3. Matrix
    print("\n--- ADJACENCY MATRIX ---")
    print_adjacency_matrix(figure2_graph)