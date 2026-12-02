"""
Name: Day2.py
Author: C.Meechan
Date: 02/12/2026
Desc: Day 2 puzzle answer for Advent of Code 2026.
"""


def get_data_input(input_type):
    """Get puzzle input from text file."""
    file = open(input_type+".txt", "r")

    # Parse Data
    data = file.read().strip().split("\n")

    file.close()

    return data


def puzzle1(data):
    return None


def puzzle2(data):
    return None


def main():
    for type in ["test", "input"]:
        data = get_data_input(type)

        p1_result = puzzle1(data)
        p2_result = puzzle2(data)

        print(type, "puzzle 1:", p1_result)
        print(type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
