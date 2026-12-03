from collections import defaultdict
from enum import Enum
import pprint
import math
import os

os.system("")

PRINT_ENABLED = False
file_name = './example.txt'
# file_name = './input.txt'

data = []

with open(file_name) as f:
    for line in f.read().strip().split('\n'):
        data.append(list(line))
if PRINT_ENABLED:
    pprint.pprint(data)


global_counter = 0

def part1():
    for r, row in enumerate(data):
        for c, item in enumerate(row):
            if item == "#":
                checkCornersFrom(r, c)
    print("normal-squares= ", global_counter)


def checkCornersFrom(row, col):
    global global_counter
    for shift in range(1, len(data)):
        if row + shift < len(data) and col + shift < len(data):
            if (data[row][col + shift] == "#" and data[row + shift][col] == "#" and data[row + shift][col + shift] == "#"):
                global_counter += 1

def checkRotatedCornersFrom(row, col):
    global global_counter
    rotated_squares = 0
    # right_rotate with 1 row = 1
    """
    .#...
    ....#
    .....
    #....
    ...#.
    """
    # for shift in range(1, len(data)):
    #     if row + shift < len(data) and col + shift < len(data):
    #         if (data[row+1][col + shift] == "#" and data[row + shift][col-1] == "#" and data[row + shift+1][col + shift-1] == "#"):
    #             global_counter += 1
    # _rotate = 2, shift = 2
    for s in range(1, len(data)):
        if (is_tree(row + s, col - s) and is_tree(row + s, col + s)
                and is_tree(row + 2 * s, col)):
            global_counter += 1
            rotated_squares += 1

    print("rotated-squares= ", rotated_squares)


def is_tree(r, c):
    return 0 <= r < len(data) and 0 <= c < len(data[0]) and data[r][c] == "#"

def displayTrees():
    GREEN = "\033[32m"
    RESET = "\033[0m"
    for row in data:
        out = ""
        for col in row:
            if col == "#":
                out += f"{GREEN}{RESET}"  # or f"{GREEN}#{RESET}"
            else:
                out += col
        print(out)


def part2():
    part1()
    for r, row in enumerate(data):
        for c, item in enumerate(row):
            if item == "#":
                checkRotatedCornersFrom(r, c)
    print('total-squares=', global_counter)


displayTrees()
# part1()
part2()
