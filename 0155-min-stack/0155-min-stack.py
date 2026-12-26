# ============================================================
# 155. Min Stack
# Difficulty: Medium
# Pattern: Stack | Design | Single Stack with Tuples
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize an empty stack.
# 2. Push elements using append().
# 3. Remove elements using pop().
# 4. Retrieve the top element using stack[-1].
# 5. Find the minimum element using min(stack).
#
# Time Complexity:
# push()   -> O(1) amortized
# pop()    -> O(1)
# top()    -> O(1)
# getMin() -> O(n)
#
# Space Complexity: O(n)
#
# Bottleneck:
# Every getMin() operation requires traversing the entire stack.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - SINGLE STACK WITH TUPLES
# ------------------------------------------------------------
#
# Intuition:
# Store each element along with the minimum value encountered
# up to that particular position.
#
# Each stack entry contains:
#
# (actualValue, currentMinimum)
#
# Whenever an element is removed, the previous minimum
# automatically becomes available.
#
# Approach:
# 1. Initialize an empty stack.
# 2. If the stack is empty, push (value, value).
# 3. Otherwise, calculate the minimum between the current
#    value and the previous minimum.
# 4. Push (value, currentMinimum) into the stack.
# 5. Use tuple indexing to retrieve the top and minimum.
#
# Important Formulas:
#
# previousMin = stack[-1][1]
# currentMin  = min(value, previousMin)
#
# Push   -> stack.append((value, currentMin))
# Pop    -> stack.pop()
# Top    -> stack[-1][0]
# GetMin -> stack[-1][1]
#
# Time Complexity:
# push()   -> O(1) amortized
# pop()    -> O(1)
# top()    -> O(1)
# getMin() -> O(1)
#
# Space Complexity: O(n)
# Auxiliary Space: O(n)
#
# Although we use only one stack, every element stores
# an additional minimum value.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Operations:
# push(5), push(3), push(7), push(2),
# getMin(), pop(), top(), getMin()
#
# ------------------------------------------------------------
# Operation | Stack                       | Return
# ------------------------------------------------------------
# push(5)   | [(5,5)]                     | None
# push(3)   | [(5,5),(3,3)]               | None
# push(7)   | [(5,5),(3,3),(7,3)]         | None
# push(2)   | [(5,5),(3,3),(7,3),(2,2)]   | None
# getMin()  | [(5,5),(3,3),(7,3),(2,2)]   | 2
# pop()     | [(5,5),(3,3),(7,3)]         | None
# top()     | [(5,5),(3,3),(7,3)]         | 7
# getMin()  | [(5,5),(3,3),(7,3)]         | 3
# ------------------------------------------------------------
#
# Detailed Explanation:
#
# push(5):
# Stack is empty.
# Push (5, 5).
#
# push(3):
# previousMin = 5
# currentMin = min(3, 5) = 3
# Push (3, 3).
#
# push(7):
# previousMin = 3
# currentMin = min(7, 3) = 3
# Push (7, 3).
#
# push(2):
# previousMin = 3
# currentMin = min(2, 3) = 2
# Push (2, 2).
#
# pop():
# Remove (2, 2).
# Previous tuple (7, 3) becomes the top.
#
# top()    = 7
# getMin() = 3


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element:
# push(5)
# Stack = [(5,5)]
# top()    -> 5
# getMin() -> 5
#
# Duplicate minimum elements:
# push(5), push(2), push(2)
# Stack = [(5,5),(2,2),(2,2)]
# pop()
# getMin() -> 2
#
# Negative numbers:
# push(-2), push(-5), push(-1)
# Stack = [(-2,-2),(-5,-5),(-1,-5)]
# getMin() -> -5
#
# Increasing order:
# Stack = [(1,1),(2,1),(3,1),(4,1)]
#
# Decreasing order:
# Stack = [(4,4),(3,3),(2,2),(1,1)]


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Maintaining historical information.
# - Constant-time minimum or maximum retrieval.
# - Restoring previous state after removing elements.
# - Storing multiple related values together.
#
# Python Tricks:
#
# stack[-1]    -> Last tuple
# stack[-1][0] -> Actual value
# stack[-1][1] -> Current minimum
#
# Important Formulas:
#
# Minimum Stack:
# (value, min(value, previousMin))
#
# Maximum Stack:
# (value, max(value, previousMax))
#
# Common Mistakes:
# - Confusing tuple indices.
# - Accessing an empty stack.
# - Assuming a single stack means O(1) auxiliary space.
# - Comparing value with the previous actual value
#   instead of the previous minimum.
#
# Memory Trick:
#
# Every element carries its own minimum history.
#
# Index 0 -> Actual Value
# Index 1 -> Minimum So Far


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION - SINGLE STACK WITH TUPLES
# ------------------------------------------------------------

class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, val))
        else:
            prevMin = self.stack[-1][1]
            self.stack.append((val, min(val, prevMin)))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]