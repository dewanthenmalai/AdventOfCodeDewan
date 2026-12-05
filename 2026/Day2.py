from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input
from itertools import pairwise

waypoints = [c for c in 'roygbv']

distances = {
    ('r','r'): 6,
    ('r','o'): 1,
    ('r','y'): 2,
    ('r','g'): 3,
    ('r','b'): 4,
    ('r','v'): 5,
    ('o','o'): 6,
    ('o','y'): 1,
    ('o','g'): 2,
    ('o','b'): 3,
    ('o','v'): 4,
    ('o','r'): 5,
    ('y','y'): 6,
    ('y','g'): 1,
    ('y','b'): 2,
    ('y','v'): 3,
    ('y','r'): 4,
    ('y','o'): 5,
    ('g','g'): 6,
    ('g','b'): 1,
    ('g','v'): 2,
    ('g','r'): 3,
    ('g','o'): 4,
    ('g','y'): 5,
    ('b','b'): 6,
    ('b','v'): 1,
    ('b','r'): 2,
    ('b','o'): 3,
    ('b','y'): 4,
    ('b','g'): 5,
    ('v','v'): 6,
    ('v','r'): 1,
    ('v','o'): 2,
    ('v','y'): 3,
    ('v','g'): 4,
    ('v','b'): 5
}

def puzzle1(input):
    full_input = 'r' + input
    step_distances = [distances.get((a, b), 0) for a, b in pairwise(full_input)]
    print(sum(step_distances))

def puzzle2(input):
    step_distances = []
    a = 'r'
    remaining = list(input)
    path = ['r']
    while remaining:
        max_waypoint = max(remaining, key=lambda x: distances.get((a, x), 0))
        step_distances.append(distances.get((a, max_waypoint), 0))
        path.append(max_waypoint)
        a = max_waypoint
        remaining.remove(max_waypoint)
    print(sum(step_distances))

def main():
    args = parse_arguments()
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="none")
    

if __name__ == "__main__":
    main()