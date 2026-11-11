"""
Block 01: Core Python — Types & Data Structures
Task: Find the start and end coordinates of a word in a character matrix.

This script implements an algorithm to locate a given word in a 2D matrix
moving in one of four straight directions (left-to-right, right-to-left,
top-to-bottom, bottom-to-top), returning the starting and ending indices.
"""

def find_word(matrix, word):
    firstLetter = word[0]
    startCoords, endCoords = None, None
    directions = [
        (0,1),  # right
        (0,-1), # left
        (1,0),  # top
        (-1,0)  # bottom
    ]
    for i, row in enumerate(matrix):
        for j, item in enumerate(row):
            if item == firstLetter:
                # direction logic here
                for dr, dc in directions:
                    found = True
                    for k in range(len(word)):
                        r = i + dr * k
                        c = j + dc * k
                        if (
                            r < 0 or r >= len(matrix) or
                            c < 0 or c >= len(row)
                        ):
                            found = False
                            break
                    if found:
                        startCoords = [i, j]
                        endRow = i + dr * (len(word) - 1)
                        endCol = j + dc * (len(word) - 1)
                        endCoords = [endRow, endCol]
                        break
            if startCoords is not None:
                break
        if startCoords is not None:
            break

    return [startCoords, endCoords]

matrix = [
  ["a", "c", "t"],
  ["t", "a", "t"],
  ["c", "t", "c"]
]
print(find_word(matrix, "cat"))