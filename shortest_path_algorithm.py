INF = float('inf') # represents infinity

adj_matrix = [
    [0, 5, 3, INF, 11, INF],
    [5, 0, 1, INF, INF, 2],
    [3, 1, 0, 1, 5, INF],
    [INF, INF, 1, 0, 9, 3],
    [11, INF, 5, 9, 0, INF],
    [INF, 2, INF, 3, INF, 0]
]

def shortest_path(matrix, start_node, target_node=None): # The target_node parameter is set to None by default, indicating that if no target node is specified, the function should compute the shortest paths from the starting node to all other nodes in the graph.
    n = len(matrix)
    distances = [INF] * n # to keep track of the shortest known distance from the start node to every other node in the graph. Multiplying by 2 adds one distance value for each node in the graph.
    distances[start_node] = 0 # Since the distance from the starting node to itself is always 0, this sets the value at the start_node index in the distances list to 0.
    paths = [[node_no] for node_no in range(n)] # In addition to tracking distances, you also need to keep track of the actual paths taken to reach each node. This creates a list where each entry stores the path taken to reach that node. Initially, each node's path will just contain itself.
    visited = [False] * n # This keeps track of which nodes you've already visited, so you don't process them more than once as the algorithm runs.
    
    # a loop that will run once for each node in the graph. This loop will allow the algorithm to update distances and paths over multiple passes.
    for _ in range(n):
        min_distance = INF # variable to store the index of the node that has this smallest distance.
        current = -1 # variable to hold the smallest distance found so far in the current iteration

        # This loop checks every node to find the one with the smallest known distance that has not been visited yet.
        for node_no in range(n):
            if not visited[node_no] and distances[node_no] < min_distance: # decides whether the current node is a better choice than the one you've already found (if any). The condition does two things: Checks if the node has not been visited yet. Compares the known distance to the current min_distance
                
                # If the conditional you just added is true, that means the current node is the best unvisited option you've found so far and these two lines 29 and 30 update your variables to reflect that.
                min_distance = distances[node_no]
                current = node_no

    # checks whether a valid node was actually found. If no such node exists, that means the remaining nodes are unreachable from the start node, and the algorithm should stop early.
        if current == -1:
            break

        visited[current] = True # If a valid node was found in the pass, this marks it as visited so it won't be considered again in future iterations.

        # looks at all of its neighbors to see if you can find shorter paths to them.
        for node_no in range(n):
            distance = matrix[current][node_no]

            # Before trying to update the distance to a neighbor, this verifies that the neighbor is both reachable and unvisited. Then it calculates what the total distance would be to reach that neighbor through the current node.
            if distance != INF and not visited[node_no]: # if statement checks: The distance is not equal to INF (meaning there's an edge between the nodes) and The neighbor node_no has not been visited yet
                new_distance = distances[current] + distance

                # checks if it's better than the one currently stored in the distances list. If it is, update the distance.
                if new_distance < distances[node_no]:
                    distances[node_no] = new_distance
                    paths[node_no] = paths[current] + [node_no] # When you find a shorter path to a node, this line updates the actual path taken to reach it.

    targets = [target_node] if target_node is not None else range(n) # If a specific target_node was provided, you'll only show the distance and path to that node. Otherwise, you'll show results for all nodes.

    # loops through nodes you want to display results for
    for node_no in targets:
        
        # displays results for nodes that are not the start node and are reachable from it.
        if node_no == start_node or distances[node_no] == INF:
            continue # skip to the next iteration of the loop.

        string_path = (str(n) for n in paths[node_no])
        path = ' -> '.join(string_path)
        print(f'\n{start_node}-{node_no} distance: {distances[node_no]}\nPath: {path}')
    return distances, paths

shortest_path(adj_matrix, 0, 5)