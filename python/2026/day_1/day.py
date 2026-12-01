from collections import defaultdict
import pprint
import math


PRINT_ENABLED = False
# file_name = './example.txt'
file_name = './input.txt'

data = []
ids_freq = {}


with open(file_name) as f:
    for line in f.read().strip().split('\n'):
        data.append(line)

if PRINT_ENABLED:
    pprint.pprint(data)

def part1():
    for id in data:
        ids_freq[id] = data.count(id)
    ids_sorted_by_freq = dict(sorted(ids_freq.items(), key=lambda item: item[1], reverse=True))
    top_ids = list(map(int,ids_sorted_by_freq.keys()))[0:3]
    result = math.prod(top_ids)
    print('res=', result)

def part2():
    for id in data:
        ids_freq[id] = data.count(id)
    ids_sorted_by_freq = dict(sorted(ids_freq.items(), key=lambda item: item[1], reverse=False))
    # if PRINT_ENABLED:
    #     print('ids=', ids_sorted_by_freq)
    top_ids = list(map(int,ids_sorted_by_freq.keys()))[0:3]
    result = math.prod(top_ids)
    print('res=', result)

part2()