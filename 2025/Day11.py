from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input

def find_paths_recursive(graph, current, end, current_path, paths_found, depth):
    current_path.append(current)
    if current == end:
        paths_found.append(current_path.copy())
        del current_path[-1]
        return
    else:
        for next in graph[current]:
            find_paths_recursive(graph, next, end, current_path, paths_found, depth+1)
        del current_path[-1]

def find_all_paths(graph, start, end):
    paths_found = []
    find_paths_recursive(graph, start, end, [], paths_found, 0)
    return paths_found

def count_paths(graph, current, end, visited, scores):
    if current == end:
        return 1
    if current in visited:
        return 0
    if current in scores:
        return scores[current]
    visited.add(current)
    total = sum([count_paths(graph, next, end, visited, scores) for next in graph[current]])
    visited.remove(current)
    scores[current] = total
    return total

def puzzle1(input):
    graph = {line.split(":")[0]: line.split(":")[1].split() for line in input}
    graph["out"] = []
    paths = find_all_paths(graph, "you", "out")
    #print(paths)
    print(len(paths))
    return

def puzzle2(input):
    graph = {line.split(":")[0]: line.split(":")[1].split() for line in input}
    graph["out"] = []
    a1 = count_paths(graph, "svr", "fft", set(), {})
    a2 = count_paths(graph, "fft", "dac", set(), {})
    a3 = count_paths(graph, "dac", "out", set(), {})
    b1 = count_paths(graph, "svr", "dac", set(), {})
    b2 = count_paths(graph, "dac", "fft", set(), {})
    b3 = count_paths(graph, "fft", "out", set(), {})
    print(a1*a2*a3 + b1*b2*b3)
    return

def main():
    args = parse_arguments()
    is_test = args.test
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="line")
    

if __name__ == "__main__":
    main()
