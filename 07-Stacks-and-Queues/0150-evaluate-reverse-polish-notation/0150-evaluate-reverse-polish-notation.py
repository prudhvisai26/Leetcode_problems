# ============================================================
# 150. Evaluate Reverse Polish Notation
# Difficulty: Medium
# Pattern: Stack | Expression Evaluation
# ============================================================

# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Traverse the tokens until we encounter an operator.
# 2. Take the two operands immediately before the operator.
# 3. Perform the corresponding arithmetic operation.
# 4. Replace the two operands and operator with the result.
# 5. Repeat until only one element remains.
#
# Example:
# ["2", "1", "+", "3", "*"]
# ["3", "3", "*"]
# ["9"]
#
# Time Complexity: O(n²)
# Space Complexity: O(1) auxiliary if modifying the input in-place.
#
# Bottleneck:
# Repeated traversal and shifting elements after deletion
# can take O(n) time for each operation.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - STACK
# ------------------------------------------------------------
#
# Intuition:
# Every operator requires the two most recently encountered
# unconsumed operands.
#
# Since we need Last In First Out (LIFO) behavior,
# a Stack is the ideal data structure.
#
# Approach:
# 1. Initialize an empty stack.
# 2. Traverse each token in the given array.
# 3. If the token is a number, convert it to an integer
#    and push it onto the stack.
# 4. If the token is an operator, pop two operands,
#    perform the operation and push the result back.
# 5. Return the remaining element in the stack.
#
# Important:
# The first popped element is the right operand.
# The second popped element is the left operand.
#
# num2 = stack.pop()
# num1 = stack.pop()
#
# result = num1 operator num2
#
# Operand order matters for subtraction and division.
#
# Division should truncate toward zero.
#
# -7 // 3       = -3  (Incorrect)
# int(-7 / 3)   = -2  (Correct)
#
# Time Complexity: O(n)
# - Each token is processed exactly once.
# - Stack operations take O(1) amortized time.
#
# Space Complexity: O(n)
# - In the worst case, multiple operands are stored
#   before encountering an operator.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input: tokens = ["4", "13", "5", "/", "+"]
#
# ------------------------------------------------------------
# Token | Operation                  | Stack
# ------------------------------------------------------------
# "4"   | Push 4                     | [4]
# "13"  | Push 13                    | [4, 13]
# "5"   | Push 5                     | [4, 13, 5]
# "/"   | num2 = 5, num1 = 13        | [4]
#       | Push int(13 / 5) = 2       | [4, 2]
# "+"   | num2 = 2, num1 = 4         | []
#       | Push 4 + 2 = 6             | [6]
# ------------------------------------------------------------
#
# Output: 6
#
#
# Example 2:
#
# Input: tokens = ["2", "1", "+", "3", "*"]
#
# ------------------------------------------------------------
# Token | Operation                  | Stack
# ------------------------------------------------------------
# "2"   | Push 2                     | [2]
# "1"   | Push 1                     | [2, 1]
# "+"   | Push 2 + 1 = 3             | [3]
# "3"   | Push 3                     | [3, 3]
# "*"   | Push 3 * 3 = 9             | [9]
# ------------------------------------------------------------
#
# Output: 9


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single operand:
# ["5"]                    -> 5
#
# Negative operand:
# ["-3", "2", "*"]         -> -6
#
# Negative division:
# ["-7", "3", "/"]         -> -2
#
# Subtraction order:
# ["3", "5", "-"]          -> -2
#
# Zero result:
# ["5", "5", "-"]          -> 0
#
# Multiple consecutive operators:
# ["2", "3", "4", "*", "+"] -> 14


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Expression evaluation.
# - Most recently encountered operands are needed first.
# - Intermediate results are reused in future operations.
#
# Python Tricks:
# - Check whether a token belongs to the operator set.
# - int(num1 / num2) truncates toward zero.
# - stack[-1] returns the top element.
#
# Memory Trick:
#
# Number   -> Push
# Operator -> Pop twice
# Calculate -> Push result
# End      -> Return top
#
# Always remember:
# First pop  = Right operand
# Second pop = Left operand


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                stack.append(int(token))
            else:
                num2 = stack.pop()
                num1 = stack.pop()

                if token == "+":
                    stack.append(num1 + num2)
                elif token == "-":
                    stack.append(num1 - num2)
                elif token == "*":
                    stack.append(num1 * num2)
                else:
                    stack.append(int(num1 / num2))

        return stack[-1]