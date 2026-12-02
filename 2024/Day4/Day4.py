"""
Name: Day4.py
Author: C.Meechan
Date: 04/12/2024
Description: Day 4 of Advent of code 2024
"""
from dataclasses import dataclass
from typing import final


@dataclass
class Word:
    origin: list[int]
    direction: str
    word: str


def get_puzzle(filename):
    file = open(filename, "r")
    data = file.read().strip().split("\n")
    file.close()
    return data


def check_surrounding_for_xmas(word_search):
    final_words = []
    for row in range(len(word_search)):
        for col in range(len(word_search[0])):
            found_words = []
            if word_search[row][col] == "X":
                # Check up
                if row - 3 >= 0:
                    found_words.append(Word([row,col],"u","".join(word_search[i][col] for i in range(row, row - 4, -1))))
                # Check down
                if row + 3 < len(word_search):
                    found_words.append(Word([row,col],"d","".join(word_search[i][col] for i in range(row, row + 4))))
                # Check left
                if col - 3 >= 0:
                    found_words.append(Word([row,col],"l","".join(word_search[row][i] for i in range(col, col - 4, -1))))
                # Check right
                if col + 3 < len(word_search[0]):
                    found_words.append(Word([row,col],"r","".join(word_search[row][i] for i in range(col, col + 4))))
                # Check diagonals
                # Check up, right
                if row - 3 >= 0 and col + 3 < len(word_search[0]):
                    found_words.append(Word([row,col],"ur","".join(word_search[row-i][col+i] for i in range(0, 4))))
                # Check down, right
                if row + 3 < len(word_search) and col + 3 < len(word_search[0]):
                    found_words.append(Word([row,col],"dr","".join(word_search[row+i][col+i] for i in range(0, 4))))
                # Check down, left
                if row + 3 < len(word_search) and col - 3 >= 0:
                    found_words.append(Word([row,col],"dl","".join(word_search[row+i][col-i] for i in range(0, 4))))
                # Check up, left
                if row -3 >= 0 and col - 3 >= 0:
                    found_words.append(Word([row,col],"ul","".join(word_search[row-i][col-i] for i in range(0, 4))))
                for word in found_words:
                    if word.word == "XMAS":
                        final_words.append(word)
    return final_words

def display_result(grid_size, final_words):
    grid = [["." for _ in range(grid_size[1])] for _ in range(grid_size[0])]
    for word in final_words:
        search_word = word.word
        pointer = 0
        if word.direction == "u":
            for counter in range(len(search_word)):
                grid[word.origin[0] - counter][word.origin[1]] = search_word[pointer]
                pointer += 1
        elif word.direction == "d":
            for counter in range(len(search_word)):
                grid[word.origin[0] + counter][word.origin[1]] = search_word[pointer]
                pointer += 1
        elif word.direction == "r":
            for counter in range(len(search_word)):
                grid[word.origin[0]][word.origin[1] + counter] = search_word[pointer]
                pointer += 1
        elif word.direction == "l":
            for counter in range(len(search_word)):
                grid[word.origin[0]][word.origin[1] - counter] = search_word[pointer]
                pointer += 1
        elif word.direction == "ur":
            for counter in range(len(search_word)):
                grid[word.origin[0] - counter][word.origin[1] + counter] = search_word[pointer]
                pointer += 1
        elif word.direction == "dr":
            for counter in range(len(search_word)):
                grid[word.origin[0] + counter][word.origin[1] + counter] = search_word[pointer]
                pointer += 1
        elif word.direction == "dl":
            for counter in range(len(search_word)):
                grid[word.origin[0] + counter][word.origin[1] - counter] = search_word[pointer]
                pointer += 1
        elif word.direction == "ul":
            for counter in range(len(search_word)):
                grid[word.origin[0] - counter][word.origin[1] - counter] = search_word[pointer]
                pointer += 1

    string = ""
    for row in grid:
        for char in row:
            string += char
        string += "\n"
    print(string)


def check_surrounding_for_crossed_mas(word_search):
    final_words = []
    for row in range(len(word_search)):
        for col in range(len(word_search[0])):
            found_words = []
            if word_search[row][col] == "A":
                if row - 1 >= 0 and row + 1 < len(word_search) and col - 1 >= 0 and col + 1 < len(word_search[0]):
                    # Check up, right
                    found_words.append(Word([row+1,col-1],"ur", word_search[row+1][col-1] + word_search[row][col] + word_search[row-1][col+1]))
                    # Check down, right
                    found_words.append(Word([row-1,col-1],"dr",word_search[row-1][col-1] + word_search[row][col] + word_search[row+1][col+1]))
                    # Check down, left
                    found_words.append(Word([row-1,col+1],"dl",word_search[row-1][col+1] + word_search[row][col] + word_search[row+1][col-1]))
                    # Check up, left
                    found_words.append(Word([row+1,col+1],"ul",word_search[row+1][col+1] + word_search[row][col] + word_search[row-1][col-1]))
                temp_words = []
                for word in found_words:
                    if word.word == "MAS":
                        temp_words.append(word)
                if len(temp_words) == 2:
                    final_words.append(temp_words[0])
                    final_words.append(temp_words[1])
    return final_words


if __name__ == "__main__":
    #row then col
    for text_file in ["example.txt", "puzzle.txt"]:
        print(text_file)
        text = get_puzzle(text_file)
        xmas_words = check_surrounding_for_xmas(text)
        #display_result([len(text), len(text[0])], xmas_words)
        print("Part 1:", len(xmas_words))
        part_two_words = check_surrounding_for_crossed_mas(text)
        #display_result([len(text), len(text[0])], part_two_words)
        print("Part 2:", round(len(part_two_words)/2))
