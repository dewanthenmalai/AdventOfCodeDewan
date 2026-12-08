from math import isqrt

from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input

def get_inputs(input):
    return (s.split(':')[1].strip() for s in input)

def get_password(seed,start,length):
    ret_string = seed
    i = 1
    min_length = start + length
    while len(ret_string) < min_length:
        segment = ret_string[i-1:(2*i)-1]
        ret_string = ret_string + segment[::-1]
        i += 1
    return ret_string[start-1:min_length-1]

def backtrack_sequence(seed, position):
    if not seed:
        raise ValueError("seed must not be empty")
    if position < 1:
        raise ValueError("position must be positive")

    seed_length = len(seed)
    while position > seed_length:
        if seed_length == 1:
            return 1

        offset = position - seed_length
        step = (isqrt(8 * offset + 1) - 1) // 2
        if step * (step + 1) // 2 < offset:
            step += 1

        previous_length = seed_length + step * (step - 1) // 2
        position = 2 * step - (position - previous_length)
    return position
    

def puzzle1(input):
    seed, start, length = get_inputs(input)
    password = get_password(seed,int(start),int(length))
    print(password)
    return

def puzzle2(input):
    seed, start, length = get_inputs(input)
    actual_start = int(start)+100000000000000
    password = ''.join(
        seed[backtrack_sequence(seed, position) - 1]
        for position in range(actual_start, actual_start + int(length))
    )
    print(password)
    return

def main():
    args = parse_arguments()
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="line")
    

if __name__ == "__main__":
    main()
