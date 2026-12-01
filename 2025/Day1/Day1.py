"""
Name: Day1.py
Author: C.Meechan
Date: 01/12/2025
Desc: Day 1 puzzle answer for Advent of Code 2025.
"""

import time


def get_data_input(input_type):
    """Get puzzle input from text file."""
    if input_type == "test":
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    # Parse Data
    data = file.read().strip().split("\n")

    file.close()

    rotations = []

    for line in data:
        rotations.append([line[0], int(line[1:])])

    return rotations


def puzzle1(rotations):
    dial = 50
    occur_0 = 0

    for line in rotations:
        if line[0] == "R":
            dial += line[1]
        else:
            dial -= line[1]

        dial = dial % 100

        if dial == 0:
            occur_0 += 1

    return occur_0


def puzzle2(rotations):
    current_dial = 50
    occur_0 = 0

    for line in rotations:
        prev_dial = current_dial
        if line[0] == "R":
            current_dial += line[1]
        else:
            current_dial -= line[1]

        if prev_dial > 0 > current_dial or current_dial < 0 < prev_dial:
            occur_0 += 1

        if current_dial == 0:
            occur_0 += 1

        occur_0 += abs(current_dial) // 100

        current_dial = current_dial % 100

    return occur_0


def main():
    for type in ["test", "input"]:
        data = get_data_input(type)

        start1 = time.perf_counter()
        p1_result = puzzle1(data)
        t1 = time.perf_counter() - start1

        start2 = time.perf_counter()
        p2_result = puzzle2(data)
        t2 = time.perf_counter() - start2

        print(type, "puzzle 1:", p1_result)
        print(type, "puzzle 2:", p2_result)

        print(f"Part 1 - {type}: {t1:.6f}s")
        print(f"Part 2 - {type}: {t2:.6f}s")


if __name__ == "__main__":
    main()
