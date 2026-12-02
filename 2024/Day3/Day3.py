"""
Name: Day4.py
Author: C.Meechan
Date: 04/12/2024
Description: Day 3 of Advent of code 2024
"""

import re

def get_puzzle(filename):
    file = open(filename, "r")
    data = file.read().strip()
    file.close()
    return data

def match(regex, string):
    return re.findall(regex, string)

def multiple(array_of_calcs):
    total = 0
    pause = False
    for calc in array_of_calcs:
        if calc == "don't()":
            pause = True
            continue
        elif calc == "do()":
            pause = False
            continue
        if not pause:
            numbers = calc[4:-1]
            numbers = numbers.split(',')
            total += int(numbers[0]) * int(numbers[1])
    return total

if __name__ == "__main__":
    for text_file in ["example.txt", "puzzle.txt"]:
        print(text_file)
        text = get_puzzle(text_file)
        matches = match(r"mul\([0-9]{1,3},[0-9]{1,3}\)", text)
        result = multiple(matches)
        print("Part 1:",result)
        part_two_matches = match(r"mul\([0-9]{1,3},[0-9]{1,3}\)|do\(\)|don\'t\(\)", text)
        result = multiple(part_two_matches)
        print("Part 2:", result)
