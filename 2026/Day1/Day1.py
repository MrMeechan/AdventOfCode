"""
Name: Day1.py
Author: C.Meechan
Date: 01/12/26
Desc: Day 1 puzzle answer for Advent of Code 2026.
"""


def get_data_input(input_type):
    """Get puzzle input from text file."""
    file = open(input_type+".txt", "r")

    # Parse Data
    data = file.read().strip().split("\n")

    file.close()

    values = {}
    for line in data:
        if line in values.keys():
            values[line] += 1
        else:
            values[line] = 1

    values = sorted(values.items(), key=lambda x: x[1], reverse=True)

    return values


def puzzle1(data):
    return_value = int(data[0][0]) * int(data[1][0]) * int(data[2][0])

    return return_value


def puzzle2(data):
    return_value = int(data[-1][0]) * int(data[-2][0]) * int(data[-3][0])

    return return_value


def main():
    for type in ["test", "input"]:
        data = get_data_input(type)

        p1_result = puzzle1(data)
        p2_result = puzzle2(data)

        print(type, "puzzle 1:", p1_result)
        print(type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
