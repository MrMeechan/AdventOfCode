"""
Name: Day2.py
Author: C.Meechan
Date: 02/12/2024
Description: Day 2 of Advent of code 2024
"""

def get_puzzle(filename):
    file = open(filename, "r")
    data = file.read().strip().split("\n")
    file.close()
    reports = []
    for counter in range(len(data)):
        report = data[counter].split()
        report = [int(number) for number in report]
        reports.append(report)
    return reports

def check_number_safe_reports(reports):
    safe_1 = 0
    for report in reports:
        if check_safe_1(report):
            safe_1 += 1
    safe_2 = 0
    for report in reports:
        if check_safe_2(report):
            safe_2 += 1
    return safe_1, safe_2

def check_safe_1(report):
    differences = []
    for counter in range(len(report)-1):
        difference = report[counter] - report[counter+1]
        differences.append(difference)
    safe = True
    for difference in differences:
        if abs(difference) > 3 or abs(difference) < 1:
            safe = False
            break
    if safe:
        if differences[0] < 0:
            for counter in range(len(report)-1):
                if differences[counter] > 0:
                    safe = False
                    break
        else:
            for counter in range(len(report)-1):
                if differences[counter] < 0:
                    safe = False
                    break
    return safe

def check_safe_2(report):
    safe = check_safe_1(report)
    if safe:
        return True
    else:
        for counter in range(len(report)):
            report_temp = report.copy()
            report_temp.pop(counter)
            safe = check_safe_1(report_temp)
            if safe:
                return True
        return False

if __name__ == "__main__":
    for text_file in ["example.txt", "puzzle.txt"]:
        print(text_file)
        puzzle = get_puzzle(text_file)
        safe_reports_1, safe_reports_2 = check_number_safe_reports(puzzle)
        print("Part 1:", safe_reports_1)
        print("Part 2:", safe_reports_2)
