"""
Name: Day7.py
Author: C.Meechan
Date: 24/06/2026
Desc: Day 7 puzzle answer for Advent of Code 2025.
"""
from math import dist


def get_data_input(input_type):
    """Get puzzle input from text file."""
    if input_type == "test":
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    # Parse Data
    data = file.read().split("\n")

    file.close()

    return data


def puzzle1(data):
    connections = []
    for line1 in range(len(data)):
        for line2 in range(line1 + 1, len(data)):
            point1 = [int(value) for value in data[line1].split(",")]
            point2 = [int(value) for value in data[line2].split(",")]

            distance = dist(point1, point2)
            connections.append((line1, line2, distance))
    connections.sort(key=lambda x: x[2])

    # print(connections)

    circuits = []
    for connection in connections:
        point1_found = -1
        point2_found = -1
        point1 = connection[0]
        point2 = connection[1]
        for counter in range(len(circuits)):
            for point in circuits[counter]:
                if point == point1:
                    point1_found = counter
                if point == point2:
                    point2_found = counter


def puzzle2(data):
    pass


def main():
    for file_type in ["test"]:

        main_data = get_data_input(file_type)

        p1_result = puzzle1(main_data.copy())
        print(file_type, "puzzle 1:", p1_result)

        p2_result = puzzle2(main_data.copy())
        print(file_type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
