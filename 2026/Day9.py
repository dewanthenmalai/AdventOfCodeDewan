import copy
from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input
from AdventOfCodeUtils import grid_module

TRACE_DIRS = {
    frozenset([(0,-1),(0,1)]): '|',
    frozenset([(-1,0),(1,0)]): '-',
    frozenset([(0,1),(1,0)]): 'F',
    frozenset([(0,1),(-1,0)]): '7',
    frozenset([(0,-1),(1,0)]): 'L',
    frozenset([(0,-1),(-1,0)]): 'J'
}

PIPE_DIRS = {pipe: directions for directions, pipe in TRACE_DIRS.items()}

PRINT_TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

ORTHO_DIRS = [(1,0),(0,1),(-1,0),(0,-1)]

def get_fillable(grid):
    empty_adj = dict()
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val != '.':
                continue

            empty_dirs = set()
            connected_dirs = set()
            for direction in ORTHO_DIRS:
                neighbor = grid_module.tuple_add(direction, (c, r))
                if not grid_module.valid_coord(grid, neighbor):
                    continue

                neighbor_val = grid_module.get_pos(grid, neighbor)
                if neighbor_val == '.':
                    empty_dirs.add(direction)
                elif neighbor_val in PIPE_DIRS and tuple(-d for d in direction) in PIPE_DIRS[neighbor_val]:
                    connected_dirs.add(direction)

            if len(connected_dirs) == 2:
                empty_adj[(c, r)] = frozenset(connected_dirs)
            elif len(connected_dirs) + len(empty_dirs) == 2:
                empty_adj[(c, r)] = frozenset(connected_dirs | empty_dirs)
    return empty_adj

def fill_grid(grid):
    grid_copy = copy.deepcopy(grid)
    max_x,max_y = grid_module.get_size(grid_copy)
    grid_module.set_pos(grid_copy,(0,0),'F')
    grid_module.set_pos(grid_copy,(0,max_y),'L')
    grid_module.set_pos(grid_copy,(max_x,0),'7')
    grid_module.set_pos(grid_copy,(max_x,max_y),'J')
    fillable = get_fillable(grid_copy)
    while fillable:
        for pos, adj in fillable.items():
            trace = TRACE_DIRS[adj]
            grid_module.set_pos(grid_copy,pos,trace)
        fillable = get_fillable(grid_copy)
    print(fillable)
    return grid_copy

def get_candidates(grid, pos):
    empty_dirs = set()
    connected_dirs = set()
    for direction in ORTHO_DIRS:
        neighbor = grid_module.tuple_add(direction, pos)
        if not grid_module.valid_coord(grid, neighbor):
            continue
        neighbor_val = grid_module.get_pos(grid, neighbor)
        if neighbor_val == '.':
            empty_dirs.add(direction)
        elif neighbor_val in PIPE_DIRS and tuple(-d for d in direction) in PIPE_DIRS[neighbor_val]:
            connected_dirs.add(direction)
    if len(connected_dirs) == 1:
        dir = connected_dirs.pop()
        return [TRACE_DIRS[frozenset([dir,e])] for e in empty_dirs]
    return []

def get_empty_traces(grid):
    empty_traces = dict()
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == '.':
                empty_traces[(c,r)] = get_candidates(grid, (c,r))
    return empty_traces

def do_bfs(grid):
    visited = set()
    empty_traces = get_empty_traces(grid)
    


def calculate_print_time(filled_grid):
    times = [PRINT_TIMES[val] * (1 + r + 1000*c) for r, row in enumerate(filled_grid) for c, val in enumerate(row) if val in PRINT_TIMES]
    return sum(times)

def puzzle1(input):
    filled_grid = fill_grid(input)
    print_time = calculate_print_time(filled_grid)
    print(print_time)
    return

def puzzle2(input):
    filled_grid = fill_grid(input)
    grid_module.grid_print(filled_grid)
    print()
    do_bfs(filled_grid)
    return

def main():
    args = parse_arguments()
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="grid")
    

if __name__ == "__main__":
    main()