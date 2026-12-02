from collections import defaultdict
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
        # print(f"from: {line[prev]}, command: ", command[0])
        # j=i
        while next < len(line):
            next += 1
            if line[next] == command[0]:
                steps += next - prev
                print(f"prev = {line[prev]}, next = {line[next]} steps += {next - prev}")
                prev = next
                command = command[1:]
                break
            # else:
            #     next+=1

    print('steps=', steps)

# def part2():
#     # for id in data:
#     #     ids_freq[id] = data.count(id)
#     # ids_sorted_by_freq = dict(sorted(ids_freq.items(), key=lambda item: item[1], reverse=False))
#     # # if PRINT_ENABLED:
#     # #     print('ids=', ids_sorted_by_freq)
#     # top_ids = list(map(int,ids_sorted_by_freq.keys()))[0:3]
#     # result = math.prod(top_ids)
#     # print('res=', result)

part1()