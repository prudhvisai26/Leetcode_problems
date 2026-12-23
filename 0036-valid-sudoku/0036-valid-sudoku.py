"""
LC 36 - Valid Sudoku
Pattern: Arrays and Hashing - Constraint Tracking
Difficulty: Medium

BRUTE FORCE:
- For every occupied cell, scan its entire row,
  column and sub-box for duplicate values.
- Ignore empty cells.
- Return False if any duplicate exists.

TC: O(N³) for a generalized N × N board
SC: O(1)

OPTIMAL APPROACH:
- Maintain a single HashSet to track all three constraints.
- Traverse every cell in the board.
- Skip empty cells represented by ".".
- Create three tuple representations for each digit:
    (i, num)             → Row constraint
    (num, j)             → Column constraint
    (i//3, j//3, num)    → Sub-box constraint
- If any tuple already exists, return False.
- Otherwise, add all three tuples to the set.
- Return True after processing the entire board.

DRY RUN:
Consider the following top-left sub-box:

8  3  .
6  .  .
.  9  8

Cell (0,0) = "8"
Add:
(0, "8")
("8", 0)
(0, 0, "8")

Cell (0,1) = "3"
Add:
(0, "3")
("3", 1)
(0, 0, "3")

Cell (1,0) = "6"
Add:
(1, "6")
("6", 0)
(0, 0, "6")

Cell (2,1) = "9"
Add:
(2, "9")
("9", 1)
(0, 0, "9")

Cell (2,2) = "8"
Check:
(2, "8")    → Not present
("8", 2)    → Not present
(0, 0, "8") → Already present

Duplicate detected in the same sub-box.
Return False.

KEY TAKEAWAYS:
- Use HashSet for duplicate detection.
- Tuples allow multiple constraints to be stored as keys.
- Integer division groups cells into sub-boxes.
- Sub-box coordinates = (i//3, j//3).
- Row and column tuples remain distinct because
  indices are integers and digits are strings.
- Skip empty cells using ".".
- Check for duplicates before inserting.
- A single traversal validates all three constraints.
- We only validate the board, not solve it.

GENERALIZED COMPLEXITY:
TC: O(N²) average
SC: O(N²)

FIXED 9 × 9 SUDOKU:
TC: O(1) - At most 81 cells.
SC: O(1) - At most 243 tuples.
"""

from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()

        for i in range(9):
            for j in range(9):

                # Ignore empty cells
                if board[i][j] != '.':
                    num = board[i][j]

                    # Check row, column and sub-box constraints
                    if ((i, num) in seen or
                        (num, j) in seen or
                        (i//3, j//3, num) in seen):
                        return False

                    # Record all three constraints
                    seen.add((i, num))
                    seen.add((num, j))
                    seen.add((i//3, j//3, num))

        return True