from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input
from collections import Counter
import heapq
import math

def puzzle1(input):
    int_input = [int(x) for x in input]
    counts = Counter(int_input)
    top3 = heapq.nlargest(3, counts, key=counts.get)
    result = math.prod(top3)
    print(result)

def puzzle2(input):
    int_input = [int(x) for x in input]
    counts = Counter(int_input)
    top3 = heapq.nsmallest(3, counts, key=counts.get)
    result = math.prod(top3)
    print(result)

def main():
    args = parse_arguments()
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="line")
    

if __name__ == "__main__":
    main()