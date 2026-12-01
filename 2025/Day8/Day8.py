"""
Name: Day7.py
Author: C.Meechan
Date: 24/06/2026
Desc: Day 8 puzzle answer for Advent of Code 2025.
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


def puzzle1(data, limit):
    connections = []
    for line1 in range(len(data)):
        for line2 in range(line1 + 1, len(data)):
            point1 = [int(value) for value in data[line1].split(",")]
            point2 = [int(value) for value in data[line2].split(",")]

            distance = dist(point1, point2)
            connections.append((line1, line2, distance))
    connections.sort(key=lambda x: x[2])

    circuits = []
    for connection in connections[:limit]:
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

        if point1_found == -1 and point2_found == -1:
            circuits.append([point1, point2])
        elif point1_found != -1 and point2_found == -1:
            circuits[point1_found].append(point2)
        elif point1_found == -1 and point2_found != -1:
            circuits[point2_found].append(point1)
        elif point1_found != point2_found:
            circuits[point1_found] += circuits[point2_found]
            circuits.pop(point2_found)

    circuit_length = []
    for circuit in circuits:
        circuit_length.append(len(circuit))
    circuit_length.sort(reverse=True)

    return circuit_length[0] * circuit_length[1] * circuit_length[2]



def puzzle2(data):
    connections = []

    for line1 in range(len(data)):
        for line2 in range(line1 + 1, len(data)):
            point1 = [int(value) for value in data[line1].split(",")]
            point2 = [int(value) for value in data[line2].split(",")]

            distance = dist(point1, point2)
            connections.append((line1, line2, distance))

    connections.sort(key=lambda x: x[2])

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

        if point1_found == -1 and point2_found == -1:
            circuits.append([point1, point2])

        elif point1_found != -1 and point2_found == -1:
            circuits[point1_found].append(point2)

        elif point1_found == -1 and point2_found != -1:
            circuits[point2_found].append(point1)

        elif point1_found != point2_found:
            circuits[point1_found] += circuits[point2_found]
            circuits.pop(point2_found)

        if len(circuits) == 1 and len(circuits[0]) == len(data):
            point1_end = int(data[point1].split(",")[0])
            point2_end = int(data[point2].split(",")[0])

            return point1_end * point2_end


def main():
    for file_type in ["test", "input"]:
        if file_type == "test":
            connections_limit = 10
        else:
            connections_limit = 1000

        main_data = get_data_input(file_type)

        p1_result = puzzle1(main_data.copy(), connections_limit)
        print(file_type, "puzzle 1:", p1_result)

        p2_result = puzzle2(main_data.copy())
        print(file_type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
