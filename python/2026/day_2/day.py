from collections import defaultdict
from enum import Enum
import pprint
import math


PRINT_ENABLED = False
file_name = './example.txt'
# file_name = './input.txt'

data = []

with open(file_name) as f:
    for line in f.read().strip().split('\n'):
        data.append(line)

if PRINT_ENABLED:
    pprint.pprint(data)

def part1():
    line  = data[0] * 10
    steps = 0
    prev = 0
    next = 0
    print(line[0], line[1])
    # command = "obbvb"
    # command = "roygbv"
    # command = "vbgyor"
    command = "ggyogrvoogvorryrvgogovvggrggogoogoyvgggyggyyvoorggogovgggoovyrgvgrgvygvggyggogrorrogovvovoyvgoogvogygovygovovrvgyvooyooggvrgvogvroovgoggooygygrogooyvooygygogyyoyoorgvvvggorygoogggogovvyroggoggoggyggogrggyvggvvggoorggogvggorvrgvvoogoyrggyyyyyorrrvvvogygyvrvgovrgygyvgoovorgoyggvoygyrgggggyggogvoyggrgyggvogooorgvyogyoorgygggovgrvyooygoyorogggygyroororroygroyroygoryyogooggyygggyovgggoygyvrovvgrvgovoooorgggyvogvvvorvooggovoyyovyvgovvggovgvooooogorogogooygyovyvorgvoooooyoygvyyggggyogrvoyogogvgyrrvggygggyvgvggyggvggyyorrrgogogogvyyvvogyvoygyvyvvoyrrgvgvgggrgoyyoyygooggorooyrgorvooyrrygoogyroogggrorgggygogyoovgyrgyovgrvgovogryyvgygvgyvoggyrygyrgvooyoygvyrorvyoogrooyvyogogyyoggvgoorovovrgggoggvgyrggoygyggyrrgygvyoyooygrgvvgovgygoogvyrrgoovgvgryoggoggrogoyyrrvggogogoogrorovoooooyoyooooogrvgororyvoggrovrooogyvggrgorgygryvogvgogvooovoovggrggvgyvgyvyogoyovgvgogorvgvyovyryyggyggvgrovrvgvrgroyyrvrgyggygoygyvggrygoygogoggyvroygvgooryrgyyygyroygyovgo"
    while prev < len(line) and len(command) > 0:
        while next < len(line):
            next += 1
            if line[next] == command[0]:
                steps += next - prev
                print(f"prev = {line[prev]}, next = {line[next]} steps += {next - prev}")
                prev = next
                command = command[1:]
                break

    print('steps=', steps)

def part2():
    line = data[0] * 10
    steps = 0
    prev = 0
    next = 0
    print(line[0], line[1])
    command = "rybryb"
    command_dict = {}
    # command = "ggyogrvoogvorryrvgogovvggrggogoogoyvgggyggyyvoorggogovgggoovyrgvgrgvygvggyggogrorrogovvovoyvgoogvogygovygovovrvgyvooyooggvrgvogvroovgoggooygygrogooyvooygygogyyoyoorgvvvggorygoogggogovvyroggoggoggyggogrggyvggvvggoorggogvggorvrgvvoogoyrggyyyyyorrrvvvogygyvrvgovrgygyvgoovorgoyggvoygyrgggggyggogvoyggrgyggvogooorgvyogyoorgygggovgrvyooygoyorogggygyroororroygroyroygoryyogooggyygggyovgggoygyvrovvgrvgovoooorgggyvogvvvorvooggovoyyovyvgovvggovgvooooogorogogooygyovyvorgvoooooyoygvyyggggyogrvoyogogvgyrrvggygggyvgvggyggvggyyorrrgogogogvyyvvogyvoygyvyvvoyrrgvgvgggrgoyyoyygooggorooyrgorvooyrrygoogyroogggrorgggygogyoovgyrgyovgrvgovogryyvgygvgyvoggyrygyrgvooyoygvyrorvyoogrooyvyogogyyoggvgoorovovrgggoggvgyrggoygyggyrrgygvyoyooygrgvvgovgygoogvyrrgoovgvgryoggoggrogoyyrrvggogogoogrorovoooooyoyooooogrvgororyvoggrovrooogyvggrgorgygryvogvgogvooovoovggrggvgyvgyvyogoyovgvgogorvgvyovyryyggyggvgrovrvgvrgroyyrvrgyggygoygyvggrygoygogoggyvroygvgooryrgyyygyroygyovgo"
    for c in command:
        command_dict[c] = command_dict.get(c, 0) + 1

    print(command_dict)
    print(f"commands-left = {anyCommandLeft(command_dict)}")

    while prev < len(line) and len(command) > 0:
        while next < len(line):
            next += 1
            if line[next] == command[0]:
                steps += next - prev
                print(f"prev = {line[prev]}, next = {line[next]} steps += {next - prev}")
                prev = next
                command = command[1:]
                break

    print('steps=', steps)

def anyCommandLeft(command_dict):
    return any(n != 0 for n in command_dict.values())

# roygbv
class Color(Enum):
    R = 1
    O = 2
    Y = 3
    G = 4
    B = 5
    V = 6

ORDER = list(Color)
N = len(ORDER)

def distance(a, b):
    return abs(ORDER.index(a) - ORDER.index(b))

def farthest(c):
    i = ORDER.index(Color(c))
    return ORDER[(i - 1) % N]

print("R -> ", farthest(Color.R))
print("B -> ", farthest(Color.B))

# print(farthest(Color.O))
# part2()