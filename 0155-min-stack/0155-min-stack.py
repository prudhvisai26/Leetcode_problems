# ============================================================
# 155. Min Stack
# Difficulty: Medium
# Pattern: Stack | Design | Auxiliary Stack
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
# Every getMin() operation requires traversing the entire
# stack to find the minimum element.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - TWO STACKS
# ------------------------------------------------------------
#
# Intuition:
# Maintain the minimum element at every level of the stack.
#
# Whenever an element is removed, the previous minimum
# automatically becomes available.
#
# Approach:
# 1. Initialize two empty stacks, stack and minStack.
# 2. Push the actual element into stack.
# 3. Push the minimum of the current value and previous
#    minimum into minStack.
# 4. Whenever pop() is called, remove elements from both stacks.
# 5. Return the top of stack for top() and the top of
#    minStack for getMin().
#
# Important Formula:
#
# currentMin = min(value, minStack[-1])
#
# If minStack is empty:
# currentMin = value
#
# Invariant:
# minStack[i] stores the minimum of stack[0:i+1].
#
# Both stacks always maintain the same length.
#
# Time Complexity:
# push()   -> O(1) amortized
# pop()    -> O(1)
# top()    -> O(1)
# getMin() -> O(1)
#
# Space Complexity: O(n)
# - Main stack takes O(n).
# - Minimum stack takes O(n).
# - Total = O(2n) = O(n).
#
# Auxiliary Space: O(n)


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Operations:
# push(5), push(3), push(7), push(2), getMin(),
# pop(), getMin(), top(), pop(), getMin()
#
# ----------------------------------------------------------
# Operation | Stack        | MinStack     | Return
# ----------------------------------------------------------
# push(5)   | [5]          | [5]          | None
# push(3)   | [5,3]        | [5,3]        | None
# push(7)   | [5,3,7]      | [5,3,3]      | None
# push(2)   | [5,3,7,2]    | [5,3,3,2]    | None
# getMin()  | [5,3,7,2]    | [5,3,3,2]    | 2
# pop()     | [5,3,7]      | [5,3,3]      | None
# getMin()  | [5,3,7]      | [5,3,3]      | 3
# top()     | [5,3,7]      | [5,3,3]      | 7
# pop()     | [5,3]        | [5,3]        | None
# getMin()  | [5,3]        | [5,3]        | 3
# ----------------------------------------------------------
#
# Why do we store 3 again when pushing 7?
#
# Previous minimum = 3
# Current value    = 7
# Current minimum  = min(7, 3) = 3
#
# This preserves the minimum at every level.


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element:
# push(5)
# getMin() -> 5
# top()    -> 5
#
# Duplicate minimum elements:
# push(5), push(2), push(2)
# pop()
# getMin() -> 2
#
# Negative elements:
# push(-2), push(-5), push(-1)
# getMin() -> -5
#
# Increasing order:
# stack    = [1, 2, 3, 4]
# minStack = [1, 1, 1, 1]
#
# Decreasing order:
# stack    = [4, 3, 2, 1]
# minStack = [4, 3, 2, 1]
#
# Remove current minimum:
# push(5), push(3), push(1)
# pop()
# getMin() -> 3


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Constant-time minimum or maximum retrieval.
# - Maintaining historical information.
# - Restoring previous state after removing elements.
# - Designing data structures with O(1) queries.
#
# Important Formulas:
#
# Minimum Stack:
# currentMin = min(value, previousMin)
#
# Maximum Stack:
# currentMax = max(value, previousMax)
#
# Common Mistakes:
# - Using min(stack), which takes O(n).
# - Maintaining only a single minimum variable without
#   preserving the previous minimum.
# - Forgetting to pop from both stacks.
# - Accessing minStack[-1] when minStack is empty.
# - Incorrectly handling duplicate minimum elements.
#
# Memory Trick:
#
# Push   -> Store value and current minimum.
# Pop    -> Remove from both stacks.
# Top    -> Return actual stack's top.
# GetMin -> Return minimum stack's top.


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION - TWO STACKS
# ------------------------------------------------------------

class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        if not self.minStack:
            self.minStack.append(val)
        else:
            self.minStack.append(min(val, self.minStack[-1]))

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]