from collections import defaultdict
import pprint
import math
from itertools import combinations, permutations


PRINT_ENABLED = True
file_name = './example.txt'
# file_name = './puzzle.txt'

data = []
ids_freq = {}

with open(file_name) as f:
    for line in f.read().strip().split('\n'):
        data.append([int(c) for c in line.strip()])

if PRINT_ENABLED:
    pprint.pprint(data)

# TODO's :
# use a set instead of list
def part1():
    sum = 0
    for line in data:
        combinations = []
        for i, number in enumerate(line):
            # print("line=", i)
            for digit in line[i+1:]:
                combinations.append(int(f'{number}{digit}'))
        # print('combinations=', combinations)
        joltage = max(combinations)
        sum += joltage
        combinations = []
        print('max=', joltage, 'line=', i)
    print('res=', sum)

def part2():
    sum = 0
    for line in data:
        combinationss = []
        print('line=', line)
        for i, number in enumerate(line):
            print('number=', number)
            permut = list(permutations(line[i:], 12))
            print('permutations=', permut.__len__())
        # print('combinations=', combinationss)
        # joltage = max(combinations)
        # sum += joltage
        # combinations = []
        # print('max=', joltage, 'line=', i)
    print('res=', sum)

part2()