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

    def isBetween(self):
        return self.betweenX is not None and self.betweenY is not None

    def isFrom(self):
        return self.from_ is not None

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
    shovelPoints = instructions['SHOVEL']
    print("shovel: ", shovelPoints)
    neededPoints = set()
    resolvedPoints = [p for p in instructions.values() if isinstance(p, Point) and p.isDefined()]
    print("resolved points: ", resolvedPoints)
    # for i in instructions.keys():
    #     if i != 'SHOVEL':
    #         if instructions.get(i) is not None:
    if instructions[shovelPoints[0]].isDefined():
        print("shovel start: ", instructions.get(shovelPoints[0]))
    else:
        neededPoints.add(instructions.get(shovelPoints[0]))
    if instructions[shovelPoints[1]].isDefined():
        print("shovel end : ", instructions.get(shovelPoints[1]))
    else:
        print("shovel end not defined: ", instructions.get(shovelPoints[1]))
        neededPoints.add(instructions.get(shovelPoints[1]))
    i = 0
    while len(neededPoints) > 0 and i < 100:
        new = set()
        for point in neededPoints:
            if point.isFrom():
                fromPoint = instructions.get(point.from_)
                if fromPoint in resolvedPoints:
                    print('calc relative point: ', point)
                else:
                    new.add(instructions.get(point.from_))
            elif point.isBetween():
                betweenX = instructions.get(point.betweenX)
                if not betweenX.isDefined():
                    new.add(instructions.get(point.betweenX))
                betweenY = instructions.get(point.betweenY)
                if not betweenY.isDefined():
                    new.add(instructions.get(point.betweenY))
        neededPoints |= new
        i+=1
    print("needed points: ", neededPoints)


# first map everything then filter what's not needed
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
        if "SHOVEL" in line:
            shovelPoints = [c for c in line.split(' ') if len(c) == 1 ]
            if shovelPoints[0] in instructions:
                print(f"{shovelPoints[0]} defined={instructions.get(shovelPoints[0]).isDefined()}")
            if shovelPoints[1] in instructions:
                print(f"{shovelPoints[1]} defined={instructions.get(shovelPoints[1]).isDefined()}")
            instructions['SHOVEL'] = shovelPoints








part1()
print(f"\n took {time.perf_counter() - start:.3f}s")
# part2()

