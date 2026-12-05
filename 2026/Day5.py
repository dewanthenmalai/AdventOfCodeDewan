import re
from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input
from itertools import chain, product
from functools import lru_cache

def apply_button(sequence, button):
    match button:
        case _ if (m := re.match(r"\[(\d+)\]", button)):
            retval = sequence + m.group(1)
            return sequence if len(retval) > 4 else retval
        case _ if (m := re.match(r"\[\*(\d+)\]", button)):
            value = 0 if sequence == '' else int(sequence)
            retval = str(value * int(m.group(1)))
            return sequence if len(retval) > 4 else retval
        case _ if (m := re.match(r"\[\/(\d+)\]", button)):
            value = 0 if sequence == '' else int(sequence)
            retval = str(value // int(m.group(1)))
            return sequence if len(retval) > 4 else retval
        case _ if (m := re.match(r"\[(\d+)->(\d+)\]", button)):
            value = '0' if sequence == '' else sequence
            retval = value.replace(m.group(1), m.group(2))
            return sequence if len(retval) > 4 else retval
        case r"[oct]":
            value = 0 if sequence == '' else int(sequence)
            retval = format(value, "o")
            return sequence if len(retval) > 4 else retval
        case r"[bksp]":
            retval = sequence[:-1]
            return sequence if len(retval) > 4 else retval

def puzzle1(input):
    buttons = input.split()
    max_len = 3
    results = set()
    for combo in chain.from_iterable(product(buttons, repeat=r) for r in range(1, max_len + 1)):
        sequence = ''
        for button in combo:
            sequence = apply_button(sequence, button)
        value = 0 if sequence == '' else int(sequence)
        results.add(value)
    #print(sorted(results))
    print(sum(results))
    return

def puzzle2(input):
    buttons = input.split()
    all_seen = {0}
    current_layer = {0}
    while current_layer:
        next_layer = set()
        for val in current_layer:
            for button in buttons:
                new_sequence = apply_button(str(val), button)
                value = 0 if new_sequence == '' else int(new_sequence)
                if value not in all_seen:
                    next_layer.add(value)
                    all_seen.add(value)
        current_layer = next_layer
    print(sum(all_seen))
    return

def main():
    args = parse_arguments()
    is_test = args.test
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="none")
    

if __name__ == "__main__":
    main()
