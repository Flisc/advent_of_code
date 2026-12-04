import math
import pprint
import os
import pprint
import time
from itertools import product

os.system("")
start = time.perf_counter()

PRINT_ENABLED = False
file_name = './example.txt'
# file_name = './input.txt'

data = []

with open(file_name) as f:
    for line in f.read().strip().split('\n'):
        data.append(list(line))
if PRINT_ENABLED:
    pprint.pprint(data)


def part1():
    global_counter = 0
    comb_counter = 0
    # print(["".join(p) for p in permutations("BGV")])
    # print(["".join(p) for p in product("RGB", repeat=3)])
    # print(["".join(p) for p in product("RV", repeat=3)])
    # print(["".join(p) for p in product("BGV", repeat=4)])
    for line in data:
        print('\n format', line)
        seq = set()
        for c in line:
            seq.add(c)
        print('sequence-list', seq)
        seq_list = list(seq)
        combinations = ["".join(p) for p in product("".join(seq), repeat=len(seq))]
        # print("combinations:", combinations)
        """
        tre sa modific size-ul la repeat sa fie format din seq_list, si apoi pentru fiecare combinatie trebuie sa dau repeat
        pana la len(line), si apoi sa dau match /index
        """
        for i, combination in enumerate(combinations):
            match = True
            combination_mux = combination * math.ceil(len(line)/len(combination))
            for j, c in enumerate(line):
                if c != "?":
                    if combination_mux[j] != line[j]:
                        match = False
            if match:

                print("original line  = ", "".join(line))
                print("combination_mux= ", combination_mux)
                min_command = len([x for x in seq_list if x != "?"])
                if len(seq_list) == 1 and "?" in seq_list :
                    min_command = 1
                global_counter += min_command
                comb_counter += len(set(combination))
                print('match', combination, 'size=', min_command, 'combination-size=', len(combination))

                break


    print("commands= ", global_counter)
    print("comb_counter= ", comb_counter)


part1()
print(f"\n took {time.perf_counter() - start:.3f}s")
# part2()
