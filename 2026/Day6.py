import numpy as np
from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input
from collections import defaultdict, deque
from scipy.sparse.csgraph import shortest_path

def create_graph(input):
    graph = defaultdict(list)
    for line in input:
        start, end_list = line.split('-')
        ends = end_list.split(',')
        graph[start].extend(ends)
    return graph

def create_adjacency_matrix(graph):
    vertices = list(set(list(graph.keys()) + list(set(v for ends in graph.values() for v in ends))))
    size = len(vertices)
    adjacency_matrix = [[0] * size for _ in range(size)]
    
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    
    for start, ends in graph.items():
        for end in ends:
            adjacency_matrix[vertex_index[start]][vertex_index[end]] = 1
            
    return np.array(adjacency_matrix), vertex_index

def get_central_vertex(graph):
    adj_matrix, vertex_index = create_adjacency_matrix(graph)
    dist_matrix = shortest_path(adj_matrix, directed=False, unweighted=True)
    eccentricities = np.max(dist_matrix, axis=1)
    radius = np.min(eccentricities)
    central_vertices = np.where(eccentricities == radius)[0]
    central_vertex = next(vertex for vertex, index in vertex_index.items() if index == central_vertices[0])
    return central_vertex

def get_relative_coordinates(graph, known_coords, target):
    """Embed a full rectangular grid graph and align it to known coordinates."""
    if target in known_coords:
        return known_coords[target]
    if not known_coords:
        raise ValueError("At least one known coordinate is required")

    adjacency = defaultdict(set)
    for vertex, neighbors in graph.items():
        adjacency[vertex].update(neighbors)
        for neighbor in neighbors:
            adjacency[neighbor].add(vertex)

    if target not in adjacency:
        raise ValueError(f"Target vertex {target!r} is not in the graph")
    missing_anchors = known_coords.keys() - adjacency.keys()
    if missing_anchors:
        raise ValueError(f"Known vertices are missing from the graph: {missing_anchors}")

    corners = [vertex for vertex, neighbors in adjacency.items() if len(neighbors) == 2]
    if len(corners) != 4:
        raise ValueError("Expected a rectangular grid graph with four corners")

    def get_distances(start):
        distances = {start: 0}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            for neighbor in adjacency[vertex]:
                if neighbor not in distances:
                    distances[neighbor] = distances[vertex] + 1
                    queue.append(neighbor)
        if len(distances) != len(adjacency):
            raise ValueError("The grid graph must be connected")
        return distances

    corner_distances = {corner: get_distances(corner) for corner in corners}
    diameter = max(
        corner_distances[origin][corner]
        for origin in corners
        for corner in corners
    )
    solutions = set()

    for origin in corners:
        adjacent_corners = [
            corner
            for corner in corners
            if corner != origin and corner_distances[origin][corner] < diameter
        ]
        if len(adjacent_corners) != 2:
            continue

        for x_corner, y_corner in (
            adjacent_corners,
            adjacent_corners[::-1],
        ):
            width = corner_distances[origin][x_corner] + 1
            height = corner_distances[origin][y_corner] + 1
            origin_distances = corner_distances[origin]
            x_corner_distances = corner_distances[x_corner]
            y_corner_distances = corner_distances[y_corner]
            coordinates = {}

            for vertex in adjacency:
                x_numerator = (
                    origin_distances[vertex]
                    - x_corner_distances[vertex]
                    + width
                    - 1
                )
                y_numerator = (
                    origin_distances[vertex]
                    - y_corner_distances[vertex]
                    + height
                    - 1
                )
                if x_numerator % 2 or y_numerator % 2:
                    break

                x = x_numerator // 2
                y = y_numerator // 2
                if not (0 <= x < width and 0 <= y < height):
                    break
                coordinates[vertex] = (x, y)

            if len(coordinates) != len(adjacency):
                continue
            if len(set(coordinates.values())) != len(adjacency):
                continue
            if len(adjacency) != width * height:
                continue

            edge_count = sum(len(neighbors) for neighbors in adjacency.values()) // 2
            expected_edge_count = width * (height - 1) + height * (width - 1)
            if edge_count != expected_edge_count:
                continue
            if any(
                abs(coordinates[vertex][0] - coordinates[neighbor][0])
                + abs(coordinates[vertex][1] - coordinates[neighbor][1])
                != 1
                for vertex, neighbors in adjacency.items()
                for neighbor in neighbors
            ):
                continue

            anchor = next(iter(known_coords))
            offset_x = known_coords[anchor][0] - coordinates[anchor][0]
            offset_y = known_coords[anchor][1] - coordinates[anchor][1]
            if not all(
                (
                    coordinates[vertex][0] + offset_x,
                    coordinates[vertex][1] + offset_y,
                )
                == anchor_coordinates
                for vertex, anchor_coordinates in known_coords.items()
            ):
                continue

            target_x, target_y = coordinates[target]
            solutions.add((target_x + offset_x, target_y + offset_y))

    if len(solutions) != 1:
        raise ValueError(
            f"Expected one coordinate for target {target!r}, found {len(solutions)}"
        )
    return solutions.pop()

def puzzle1(input):
    graph = create_graph(input)
    central_vertex = get_central_vertex(graph)
    print(central_vertex)
    return

def puzzle2(input):
    graph = create_graph(input)
    known_coords = { '1': (47,30), '2': (29,59), '3': (56,35) }
    relative_coords = get_relative_coordinates(graph, known_coords, '2026')
    print(relative_coords)
    return

def main():
    args = parse_arguments()
    is_test = args.test
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="line")
    

if __name__ == "__main__":
    main()
