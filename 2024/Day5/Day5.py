"""
Name: Day5.py
Author: C.Meechan
Date: 11/12/2024
Description: Day 5 of Advent of code 2024
"""

def get_puzzle(filename):
    file = open(filename, "r")
    data = file.read().strip().split("\n\n")
    file.close()
    return data


def check_order(rule_input, print_input):
    for page in print_input[1:]:
        for rule in rule_input:
            if page == rule[0]:
                if rule[1] in print_input[:print_input.index(page)]:
                    return False
    return True


def count_middle_correct_orders(rule_input, print_input):
    count_middle = 0
    for print_update in print_order:
        print_update = print_update.split(",")
        correct = check_order(rules, print_update)
        if correct:
            count_middle += int(print_update[int(len(print_update)/2)])
    return count_middle


def fix(rule_input, print_input):
    final = [print_input[0]]
    for print_num in print_input[1:]:
        after = []
        before = []
        for rule in rule_input:
            if rule[0] == print_num:
                after.append(rule[1])
            elif rule[1] == print_num:
                before.append(rule[0])
        for counter in range(len(final)):
            added = False
            if final[counter] in after:
                final = final[:counter] + [print_num] + final[counter:]
                added = True
                break
        if not added:
            final.append(print_num)
    return final



def count_middle_incorrect_orders(rule_input, print_input):
    count_middle = 0
    for print_update in print_order:
        print_update = print_update.split(",")
        correct = check_order(rules, print_update)
        if not correct:
            print_update = fix(rule_input, print_update)
            count_middle += int(print_update[int(len(print_update) / 2)])
    return count_middle


if __name__ == "__main__":
    for text_file in ["example.txt", "puzzle.txt"]:
        print(text_file)
        input_data = get_puzzle(text_file)
        rules = input_data[0].split("\n")
        rules = [rule.split("|") for rule in rules]
        print_order = input_data[1].split("\n")
        count = count_middle_correct_orders(rules, print_order)
        print("Part 1:", count)
        count2 = count_middle_incorrect_orders(rules, print_order)
        print("Part 2:", count2)
