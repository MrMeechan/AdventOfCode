"""
Name: Day6.py
Author: C.Meechan
Date: 11/12/2024
Description: Day 6 of Advent of code 2024
"""

def get_puzzle(filename):
    file = open(filename, "r")
    data = file.read().strip().split("\n")
    file.close()
    return data


def run_map(map):
    map_copy = map.copy()
    map_copy = [list(map_copy[i]) for i in range(len(map_copy))]
    rotations = ""
    for row in range(len(map)):
        for col in range(len(map[0])):
            if map[row][col] != "." and map[row][col] != "#":
                coords = [row, col]
                break
    rotation = map[coords[0]][coords[1]]
    try:
        while 0 <= coords[0] < len(map)and 0 <= coords[1] < len(map[0]):
            if rotation == "^":
                if map[coords[0] - 1][coords[1]] == "#":
                    rotation = ">"
                else:
                    map_copy[coords[0]][coords[1]] = "X"
                    rotations += rotation
                    coords = [coords[0] - 1, coords[1]]
            elif rotation == "v":
                if map[coords[0] + 1][coords[1]] == "#":
                    rotation = "<"
                else:
                    map_copy[coords[0]][coords[1]] = "X"
                    rotations += rotation
                    coords = [coords[0] + 1, coords[1]]
            elif rotation == "<":
                if map[coords[0]][coords[1] - 1] == "#":
                    rotation = "^"
                else:
                    map_copy[coords[0]][coords[1]] = "X"
                    rotations += rotation
                    coords = [coords[0], coords[1] - 1]
            elif rotation == ">":
                if map[coords[0]][coords[1] + 1] == "#":
                    rotation = "v"
                else:
                    map_copy[coords[0]][coords[1]] = "X"
                    rotations += rotation
                    coords = [coords[0], coords[1] + 1]
    except IndexError:
        map_copy[coords[0]][coords[1]] = "X"

    positions = 0
    for row in map_copy:
        for col in row:
            if col == "X":
                positions += 1
    return positions, map_copy, rotations


def check_loops(rotates):
    up, down, left, right = 0, 0, 0, 0
    loop_num = 0
    counter = 0
    while counter < len(rotates):
        while counter < len(rotates) and rotates[counter] == "^":
            up += 1
            counter += 1
        if counter < len(rotates) and rotates[counter] == ">":
            while counter < len(rotates) and rotates[counter] == ">":
                right += 1
                counter += 1
            if counter < len(rotates) and rotates[counter] == "v":
                while counter < len(rotates) and rotates[counter] == "v":
                    down += 1
                    counter += 1
                    if counter < len(rotates) and rotates[counter] == "<":
                        while counter < len(rotates) and rotates[counter] == "<":
                            left += 1
                            counter += 1
        if up <= down:
            loop_num += 1
        up, down, left, right = 0, 0, 0, 0
    return loop_num


if __name__ == "__main__":
    for text_file in ["example.txt"]:
        print(text_file)
        input_data = get_puzzle(text_file)
        positions, map2, rotates = run_map(input_data)
        print("Part 1:", positions)
        # for p_row in map2:
        #     print("".join(p_row))
        loops = check_loops(rotates)
        # for p_row in map2:
        #     print("".join(p_row))
        print("Part 2:", loops)

