"""
Name: Day7.py
Author: C.Meechan
Date: 24/06/2026
Desc: Day 7 puzzle answer for Advent of Code 2025.
"""


def get_data_input(input_type):
    """Get puzzle input from text file."""
    if input_type == "test":
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    # Parse Data
    data = file.read().split("\n")

    file.close()

    return tuple(data)


# This is now broken I dunno why it should work
def puzzle1(data, coordinates):
    while coordinates[1] < len(data) - 1 and data[coordinates[1]][coordinates[0]] == ".":
        coordinates = (coordinates[0], coordinates[1] + 1)

    if data[coordinates[1]][coordinates[0]] == "^":
        left = [coordinates[0] - 1, coordinates[1]]
        left_total = puzzle1(data, left)
        right = [coordinates[0] + 1, coordinates[1]]
        right_total = puzzle1(data, right)
        return 1 + left_total + right_total
    else:
        return 0


KNOWN_COORDS = {}


def puzzle2(data, coordinates):
    if coordinates[1] >= len(data):
        return 1
    elif coordinates in KNOWN_COORDS.keys():
        return KNOWN_COORDS[coordinates]
    elif data[coordinates[1]][coordinates[0]] == "^":
        left = puzzle2(data, (coordinates[0]-1, coordinates[1] + 1))
        right = puzzle2(data, (coordinates[0]+1, coordinates[1] + 1))
        KNOWN_COORDS[(coordinates[0], coordinates[1])] = left + right
        return left + right
    else:
        return puzzle2(data, (coordinates[0], coordinates[1] + 1))


def main():
    for file_type in ["test"]:

        main_data = get_data_input(file_type)

        start_place = (main_data[0].index("S"), 1)

        p1_result = puzzle1(main_data, start_place)
        print(file_type, "puzzle 1:", p1_result)

        p2_result = puzzle2(main_data, start_place)
        print(file_type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
