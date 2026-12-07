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

class Point:
    def __init__(self, name, x=None, y=None, from_=None):
        self.name, self.x, self.y, self.from_ = name, x, y, from_
        self.betweenX = None
        self.betweenY = None

    def isDefined(self):
        return self.x is not None and self.y is not None and isinstance(self.x, int) and isinstance(self.y, int)

    def __str__(self):
        s = f"{self.name} (x={self.x}, y={self.y})"
        if self.from_ is not None:
            s += f" from {self.from_}"
        if self.betweenX is not None:
            s += f" between {self.betweenX} and {self.betweenY}"
        return s

with open(file_name) as f:
    for line in f.read().strip().split('\n'):
        data.append(line)
if PRINT_ENABLED:
    pprint.pprint(data)

instructions = {}
def part1():
    # print(["".join(p) for p in permutations("BGV")])
    mapInput()
    for i in instructions.keys():
        if instructions[i].isDefined():
            print(f"defined: {instructions[i]}")

def mapInput():
    for line in data:
        if "at" in line:
            splitted = line.split(',')
            name = splitted[0].split(' ')[0]
            point = Point(name, int(splitted[0].split(' ')[-1]),int(splitted[1]))
            instructions[name] = point
            print(f"found: ", point.__str__())
        if "from" in line:
            splitted = line.split(',')
            name = splitted[0].split(' ')[0]
            point = Point(name, splitted[0].split(' ')[-1], splitted[1].split(' ')[0], splitted[1].split(' ')[-1])
            instructions[name] = point
            print(f"found: ", point.__str__())
        if "between" in line and "SHOVEL" not in line:
            splitted = line.split(' ')
            name = splitted[0]
            first = splitted[-3]
            second = splitted[-1]
            print(f"{name} between {first} and {second}")
            point = Point(name)
            point.betweenX = first
            point.betweenY = second
            instructions[name] = point
            print(f"found: ", point.__str__())
        # if "SHOVEL" in line:





part1()
print(f"\n took {time.perf_counter() - start:.3f}s")
# part2()

