import numpy as np
from AdventOfCodeUtils import grid_module
from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input
from itertools import combinations

WEIGHTS = {
    'r': 1.0,
    'o': 2.0,
    'y': 3.0,
    'g': 4.0,
    'b': 5.0,
    'v': 6.0,
    '?': 0.0
}

def is_wildcard(c):
    return 0.0 if c == '?' else 1.0

def correlate(x, y, fft_size):
    fx = np.fft.rfft(x[::-1], n=fft_size)
    fy = np.fft.rfft(y, n=fft_size)
    return np.fft.irfft(fx*fy, n=fft_size)

def get_shortest_pattern(code):
    n = len(code)
    w = np.array([is_wildcard(c) for c in code])
    a = np.array([WEIGHTS[c] for c in code])
    wa = w*a
    wa2 = w*(a**2)
    fft_size = 1 << (2*n - 1).bit_length()
    
    c1 = correlate(wa2,w,fft_size)
    c2 = correlate(wa,wa,fft_size)
    c3 = correlate(w,wa2,fft_size)
    
    valid_shift = [True] * n
    for d in range(1, n):
        idx = n - 1 - d
        mismatch = c1[idx] - 2.0 * c2[idx] + c3[idx]
        if round(mismatch) != 0:
            valid_shift[d] = False
    
    best_length = n
    for i in range(1,n):
        if all(valid_shift[mult] for mult in range(i, n, i)):
            best_length = i
            break
    
    pattern = ['?'] * best_length
    for i,ch in enumerate(code):
        if ch != '?':
            pattern[i % best_length] = ch
    return ''.join(pattern)

def puzzle1(input):
    sequences = [get_shortest_pattern(c) for c in input]
    print(sum(len(s) for s in sequences))
    return

def puzzle2(input):
    code = ''.join(input)
    pattern = get_shortest_pattern(code)
    print(len(pattern))
    return

def main():
    args = parse_arguments()
    is_test = args.test
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="line")
    

if __name__ == "__main__":
    main()
