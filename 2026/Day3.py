import math
from AdventOfCodeUtils import grid_module
from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input
from itertools import combinations

def puzzle1(input):
    squares = 0
    points_set = {(r,c) for r, row in enumerate(input) for c, val in enumerate(row) if val == '#'}
    for p1, p2 in list(combinations(points_set,2)):
        x1, y1 = p1
        x2, y2 = p2
        dx = abs(x1-x2)
        dy = abs(y1-y2)
        if dx > 0 and dx == dy:
            if (x1, y2) in points_set and (x2, y1) in points_set:
                print(p1, p2, (y2, x1), (y1, x2))
                squares += 1
    print(squares//2)
    return

def puzzle2(input):
    squares = 0
    points_set = {(r,c) for r, row in enumerate(input) for c, val in enumerate(row) if val == '#'}
    for p1, p2 in list(combinations(points_set,2)):
        x1, y1 = p1
        x2, y2 = p2
        dx = x2-x1
        dy = y2-y1
        for offset_x, offset_y in ((-dy, dx), (dy, -dx)):
            c1 = (x1+offset_x, y1+offset_y)
            c2 = (x2+offset_x, y2+offset_y)
            if c1 in points_set and c2 in points_set:
                squares += 1
    print(squares//4)
    return

def main():
    args = parse_arguments()
    is_test = args.test
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="grid")
    

if __name__ == "__main__":
    main()