
"""
Name: Day3.py
Author: C.Meechan
Date: 03/12/2025
Desc: Day 3 puzzle answer for Advent of Code 2025.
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

    bank = []
    for line in data:
        bank_line = []
        for battery in line:
            bank_line.append(int(battery))
        bank.append(bank_line)

    return bank


def puzzle1(data):
    bank_max = []
    for line in data:
        first_max = max(line[:-1])
        first_max_index = line.index(first_max)
        second_max = max(line[first_max_index + 1:])

        bank_max.append(int(str(first_max) + str(second_max)))

    return sum(bank_max)


def puzzle2(data):
    bank_max = []
    for line in data:
        line_batteries = []
        first_max = max(line[:-11])
        previous_max_index = line.index(first_max)
        line_batteries.append(first_max)

        for counter in range(10):
            next_max = max(line[previous_max_index + 1: -(10-counter)])
            previous_max_index = previous_max_index + 1 + line[previous_max_index + 1: -(10-counter)].index(next_max)
            line_batteries.append(next_max)

        next_max = max(line[previous_max_index + 1:])
        line_batteries.append(next_max)

        bank_max.append(line_batteries)

    int_bank_max = []
    for line in bank_max:
        string_line = ""
        for battery in line:
            string_line += str(battery)
        int_bank_max.append(int(string_line))

    return sum(int_bank_max)


def main():
    for type in ["test", "input"]:
        data = get_data_input(type)

        p1_result = puzzle1(data)
        p2_result = puzzle2(data)

        print(type, "puzzle 1:", p1_result)
        print(type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
