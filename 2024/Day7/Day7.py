"""
Name: Day7.py
Author: C.Meechan
Date: 11/12/2024
Description: Day 7 of Advent of code 2024
"""
from itertools import product


def get_puzzle(filename):
    file = open(filename, "r")
    data = file.read().strip().split("\n")
    file.close()
    return data


def get_combo(data, op_types):
    return_sum = 0
    for line in data:
        line = line.split(": ")
        aim = line[0]
        numbers = line[1].split()
        operations_combos = product(op_types, repeat=len(numbers) - 1)
        worked = False
        for operation in operations_combos:
            result = int(numbers[0])
            temp = numbers[0]
            op_pointer = 0
            for number in numbers[1:]:
                if operation[op_pointer] == "*":
                    result *= int(number)
                    op_pointer += 1
                elif operation[op_pointer] == "+":
                    result += int(number)
                    op_pointer += 1
                elif operation[op_pointer] == "||":
                    result = int(str(result) + number)
                    op_pointer += 1
            if result == int(aim):
                worked = True
                break
        if worked:
            return_sum += int(aim)
    return return_sum



if __name__ == "__main__":
    for text_file in ["example.txt", "puzzle.txt"]:
        print(text_file)
        input_data = get_puzzle(text_file)
        part_one_sum = get_combo(input_data, ["+", "*"])
        print(part_one_sum)
        part_two_sum = get_combo(input_data, ["+", "*", "||"])
        print(part_two_sum)

