"""
Name: Day6.py
Author: C.Meechan
Date: 12/12/2025
Desc: Day 6 puzzle answer for Advent of Code 2025.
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

    return data


def puzzle1(data):
    for counter in range(len(data)):
        data[counter] = data[counter].split()
    totals = []
    for col in range(len(data[0])):
        current_total = int(data[0][col])
        maths = data[-1][col]
        for row in range(1, len(data)-1):
            if maths == "+":
                current_total += int(data[row][col])
            elif maths == "*":
                current_total *= int(data[row][col])
        totals.append(current_total)

    return sum(totals)


def puzzle2(data):
    problem_nums = []
    col_numbers = []
    for col in range(len(data[0])):
        col_number = ""
        for row in range(len(data)):
            if data[row][col] != "+" and data[row][col] != "*" and data[row][col] != " ":
                col_number += data[row][col]
        if col_number != "":
            col_numbers.append(int(col_number))
        else:
            problem_nums.append(col_numbers)
            col_numbers = []
    problem_nums.append(col_numbers)
    
    signs = data[-1].split()
    final_total = 0
    for set in range(len(signs)):
        if signs[set] == "+":
            total = 0
            for number in problem_nums[set]:
                total += number
        else:
            total = problem_nums[set][0]
            for number in problem_nums[set][1:]:
                total *= number
                
        final_total += total
        
    return final_total


def main():
    for type in ["test", "input"]:
        main_data = get_data_input(type)

        p1_result = puzzle1(main_data.copy())
        p2_result = puzzle2(main_data.copy())

        print(type, "puzzle 1:", p1_result)
        print(type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
