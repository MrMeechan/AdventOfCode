"""
Name: Day2.py
Author: C.Meechan
Date: 03/12/2025
Desc: Day 2 puzzle answer for Advent of Code 2025.
"""
import re


def get_data_input(input_type):
    """Get puzzle input from text file."""
    if input_type == "test":
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    # Parse Data
    data = file.read().strip().split(",")

    file.close()

    return data


def puzzle1(data):
    invalid_numbers = []
    for line in data:
        first = int(line.split("-")[0])
        last = int(line.split("-")[1])
        for number in range(first, last + 1):
            number = str(number)
            if len(number) % 2 == 0:
                match_object = re.match(r"^(.+)\1+$", number)
                if match_object is not None:
                    match = match_object.group(1)
                    if len(number) / len(match) == 2:
                        invalid_numbers.append(number)

    sum = 0
    for number in invalid_numbers:
        sum += int(number)

    return sum


def puzzle2(data):
    invalid_numbers = []
    for line in data:
        first = int(line.split("-")[0])
        last = int(line.split("-")[1])
        for number in range(first, last + 1):
            number = str(number)
            match_object = re.match(r"^(.+)\1+$", number)
            if match_object is not None:
                invalid_numbers.append(number)

    sum = 0
    for number in invalid_numbers:
        sum += int(number)

    return sum


def main():
    for type in ["test", "input"]:
        data = get_data_input(type)

        p1_result = puzzle1(data)
        p2_result = puzzle2(data)

        print(type, "puzzle 1:", p1_result)
        print(type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
