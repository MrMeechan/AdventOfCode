"""
Name: Day4.py
Author: C.Meechan
Date: 04/12/2025
Desc: Day 4 puzzle answer for Advent of Code 2025.
"""


def get_data_input(input_type):
    """Get puzzle input from text file."""
    if input_type == "test":
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    # Parse Data
    data = file.read().strip().split("\n")

    file.close()

    paper = ["X" * (len(data[0])+2)]
    for line in data:
        temp = ["X"]
        for char in line:
            temp.append(char)
        temp.append("X")
        paper.append(temp)
    paper.append("X" * (len(data[0])+2))

    return paper


def num_surrounding(data, coord):
    num = -1
    for y_change in [-1, 0, 1]:
        for x_change in [-1, 0, 1]:
            if data[coord[1]+y_change][coord[0]+x_change] == "@":
                num += 1
    return num


def print_rolls(data):
    for shelf in data:
        print(shelf)


def puzzle1(data):
    rolls_accessible = 0
    for y_counter in range(1, len(data)-1):
        for x_counter in range(1, len(data)-1):
            if data[y_counter][x_counter] == "@":
                surrounding = num_surrounding(data, [x_counter, y_counter])
                if surrounding < 4:
                    rolls_accessible += 1
    return rolls_accessible


def puzzle2(data):
    rolls_removed = 0
    rolls_accessible = 1
    accessible_coords = []
    while rolls_accessible > 0:
        for coords in accessible_coords:
            rolls_removed += 1
            data[coords[1]][coords[0]] = "."
        accessible_coords = []
        rolls_accessible = 0
        for y_counter in range(1, len(data) - 1):
            for x_counter in range(1, len(data) - 1):
                if data[y_counter][x_counter] == "@":
                    surrounding = num_surrounding(data, [x_counter, y_counter])
                    if surrounding < 4:
                        rolls_accessible += 1
                        accessible_coords.append([x_counter, y_counter])
    return rolls_removed


def main():
    for type in ["test", "input"]:
        data = get_data_input(type)

        p1_result = puzzle1(data)
        p2_result = puzzle2(data)

        print(type, "puzzle 1:", p1_result)
        print(type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
