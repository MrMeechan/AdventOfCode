"""
Name: Day1.py
Author: C.Meechan
Date: 02/12/2024
Description: Day 1 of Advent of code 2024
"""

def get_puzzle():
    file = open("puzzle.txt", "r")
    data = file.read().strip().split("\n")
    left = []
    right = []
    for line in data:
        line = line.split()
        left.append(int(line[0]))
        right.append(int(line[1]))
    return left, right

def differences(left, right):
    differences = []
    for index in range(len(left)):
        if right[index] > left[index]:
            differences.append(right[index] - left[index])
        else:
            differences.append(left[index] - right[index])
    return differences

def similarity(left, right):
    similarity = []
    for left_number in left:
        current_occurrences = 0
        for right_number in right:
            if left_number == right_number:
                current_occurrences += 1
        similarity.append(current_occurrences * left_number)
    return similarity


if __name__ == "__main__":
    left_numbers, right_numbers = get_puzzle()
    left_numbers.sort()
    right_numbers.sort()
    diff = differences(left_numbers, right_numbers)
    print("Part 1:",sum(diff))
    similar = similarity(left_numbers, right_numbers)
    print("Part 2:",sum(similar))


