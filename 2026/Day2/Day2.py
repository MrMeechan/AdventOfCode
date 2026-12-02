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
    waypoints = "roygbv"
    distances = []

    # This outer loop isn't needed for real input for the test I am checking all three of the examples to see if I am
    # correct. So need to go for each row in my test.txt file
    for row in data:
        distance = 0
        pointer = 0
        for next_pos in row:
            pointer = (pointer + 1) % len(waypoints)
            distance += 1
            while waypoints[pointer] != next_pos:
                pointer = (pointer + 1) % len(waypoints)
                distance += 1
        distances.append(distance)

    return distances


def puzzle2(data):
    waypoints_sort = "rvbgyo"
    waypoints = "roygbv"

    distances = []
    for row in data:
        sorted_row = sorted(row, key=lambda word: [waypoints_sort.index(letter) for letter in word])
        distance = 0
        pointer = 0
        for next_pos in sorted_row:
            pointer = (pointer + 1) % len(waypoints)
            distance += 1
            while waypoints[pointer] != next_pos:
                pointer = (pointer + 1) % len(waypoints)
                distance += 1
        distances.append(distance)

    return distances


def main():
    for type in ["test", "input"]:
        data = get_data_input(type)

        p1_result = puzzle1(data)
        p2_result = puzzle2(data)

        print(type, "puzzle 1:", *p1_result)
        print(type, "puzzle 2:", *p2_result)


if __name__ == "__main__":
    main()
