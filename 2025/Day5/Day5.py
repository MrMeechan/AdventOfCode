"""
Name: Day5.py
Author: C.Meechan
Date: 12/12/25
Desc: Day 5 puzzle answer for Advent of Code 2025.
"""

class FreshRange:
    def __init__(self, start: int, end: int):
        self.start = start
        self.end = end

    def within(self, new_number):
        return self.start <= new_number <= self.end


def get_data_input(input_type):
    """Get puzzle input from text file."""
    if input_type == "test":
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    # Parse Data
    data = file.read().strip().split("\n")

    ranges = []
    line = data.pop(0)
    while line != "":
        line = line.split("-")
        ranges.append(FreshRange(int(line[0]), int(line[1])))
        line = data.pop(0)

    for counter in range(len(data)):
        data[counter] = int(data[counter])

    file.close()

    return ranges, data


def puzzle1(ranges, ingredients):
    count = 0
    for ingredient in ingredients:
        for range in ranges:
            if range.within(ingredient):
                count += 1
                break
    return count


def puzzle2(ranges):
    ranges.sort(key=lambda fresh_range: fresh_range.start)
    new_ranges = [ranges[0]]
    for fresh_range in ranges[1:]:
        if new_ranges[-1].within(fresh_range.start):
            new_ranges[-1].end = max(new_ranges[-1].end, fresh_range.end)
        else:
            new_ranges.append(fresh_range)

    count = 0
    for fresh_range in new_ranges:
        count += (fresh_range.end - fresh_range.start) + 1

    return count


def main():
    for type in ["test", "input"]:
        number_ranges, ingredIDs = get_data_input(type)

        p1_result = puzzle1(number_ranges, ingredIDs)
        p2_result = puzzle2(number_ranges)

        print(type, "puzzle 1:", p1_result)
        print(type, "puzzle 2:", p2_result)


if __name__ == "__main__":
    main()
