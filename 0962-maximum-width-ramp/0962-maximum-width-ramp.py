# ============================================================
# 962. Maximum Width Ramp
# Difficulty: Medium
# Pattern: Monotonic Decreasing Stack | Reverse Traversal
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize maxWidth = 0.
# 2. Traverse each element using an outer loop.
# 3. Use an inner loop to check every element to its right.
# 4. If nums[i] <= nums[j], calculate the width j - i
#    and update the maximum width.
# 5. Return the maximum width.
#
# Important Formulas:
#
# Valid Ramp = i < j and nums[i] <= nums[j]
# Width      = j - i
# maxWidth   = max(maxWidth, j - i)
#
# Time Complexity: O(n²)
# Auxiliary Space: O(1)
#
# Bottleneck:
# We check every possible pair of indices even when
# certain starting indices cannot produce a better width.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - MONOTONIC DECREASING STACK
# ------------------------------------------------------------
#
# Intuition:
# To maximize the width, we need the earliest possible
# starting index and the farthest valid ending index.
#
# If an earlier element is smaller than or equal to the
# current element, the current element cannot provide a
# better starting position.
#
# Therefore, we only store indices of elements that form
# new strictly decreasing minimums.
#
# The solution is divided into two phases.
#
# PHASE 1 - BUILD POTENTIAL LEFT BOUNDARIES
#
# 1. Initialize an empty stack.
# 2. Traverse the array from left to right.
# 3. Push the current index if the stack is empty or
#    the current value is smaller than the stack's top value.
#
# PHASE 2 - FIND FARTHEST RIGHT BOUNDARIES
#
# 4. Traverse the array from right to left.
# 5. While the stack's top value is less than or equal
#    to the current value, pop the starting index,
#    calculate the width and update maxWidth.
#
# Important Formulas:
#
# Push Condition:
# nums[i] < nums[stack[-1]]
#
# Pop Condition:
# nums[stack[-1]] <= nums[j]
#
# Width:
# j - poppedIndex
#
# Maximum Width:
# maxWidth = max(maxWidth, j - poppedIndex)
#
# Why maintain a strictly decreasing stack?
# - Only smaller elements can introduce useful new
#   starting positions.
# - Larger or equal elements already have an earlier
#   candidate that can produce a greater width.
#
# Why traverse from right to left?
# - We need the farthest valid ending index.
# - The first matching index encountered from the right
#   provides the maximum possible width for that candidate.
#
# Why can we permanently pop a starting index?
# - We have already found its farthest valid ending index.
# - Every subsequent ending index will be smaller.
# - Therefore, it cannot produce a greater width.
#
# Why use < while pushing?
# - Equal elements at later indices cannot improve width.
# - We always prefer the earliest occurrence.
#
# Why use <= while popping?
# - The problem allows equal endpoint values.
#
# Why use while instead of if?
# - One ending index can resolve multiple starting indices.
#
# Time Complexity: O(n)
# - Building the stack takes O(n).
# - Reverse traversal takes O(n).
# - Each index is pushed and popped at most once.
# - Total complexity remains O(n).
#
# Auxiliary Space: O(n)
# - In a strictly decreasing array, every index is stored.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
# nums = [6, 0, 8, 2, 1, 5]
#
# Index = [0, 1, 2, 3, 4, 5]
# Value = [6, 0, 8, 2, 1, 5]
#
# Initial:
# stack = []
# maxWidth = 0
#
# PHASE 1 - BUILD DECREASING STACK
#
# ------------------------------------------------------------
# i | nums[i] | Condition        | Action | Stack
# ------------------------------------------------------------
# 0 |    6    | Stack empty      | Push 0 | [0]
# 1 |    0    | 0 < 6            | Push 1 | [0,1]
# 2 |    8    | 8 < 0 is False   | Skip   | [0,1]
# 3 |    2    | 2 < 0 is False   | Skip   | [0,1]
# 4 |    1    | 1 < 0 is False   | Skip   | [0,1]
# 5 |    5    | 5 < 0 is False   | Skip   | [0,1]
# ------------------------------------------------------------
#
# Stack Indices = [0, 1]
# Stack Values  = [6, 0]
#
# PHASE 2 - REVERSE TRAVERSAL
#
# ------------------------------------------------------------
# j | Value | Comparison | Action | Width | MaxWidth | Stack
# ------------------------------------------------------------
# 5 |   5   | 0 <= 5     | Pop 1  | 5-1=4 |    4     | [0]
# 5 |   5   | 6 <= 5     | Stop   |   -   |    4     | [0]
# 4 |   1   | 6 <= 1     | Skip   |   -   |    4     | [0]
# 3 |   2   | 6 <= 2     | Skip   |   -   |    4     | [0]
# 2 |   8   | 6 <= 8     | Pop 0  | 2-0=2 |    4     | []
# ------------------------------------------------------------
#
# Stack becomes empty.
# No remaining candidate starting indices.
#
# Final Output: 4
#
# Maximum Width Ramp:
#
# i = 1, j = 5
# nums[1] = 0
# nums[5] = 5
#
# 0 <= 5
# Width = 5 - 1 = 4


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Strictly increasing array:
# [1, 2, 3, 4, 5] -> 4
#
# Strictly decreasing array:
# [5, 4, 3, 2, 1] -> 0
#
# All equal elements:
# [5, 5, 5, 5] -> 3
#
# Two elements forming a valid ramp:
# [1, 2] -> 1
#
# Two elements without a valid ramp:
# [2, 1] -> 0
#
# Equal endpoints:
# [9, 8, 1, 0, 1, 9, 4, 0, 4, 1] -> 7
#
# Maximum width using first and last elements:
# [6, 0, 8, 2, 1, 7] -> 5
#
# Multiple candidates resolved by one ending index:
# [5, 4, 3, 2, 1, 6] -> 5


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Maximum distance between two indices.
# - Farthest greater or equal element.
# - Earliest possible starting position.
# - Maximizing j - i with a comparison condition.
#
# Important Formulas:
#
# Valid Ramp = nums[i] <= nums[j] and i < j
# Width      = j - i
# maxWidth   = max(maxWidth, width)
#
# Stack Construction:
# Push only new strictly smaller elements.
#
# Reverse Traversal:
# Pop while the starting value <= ending value.
#
# Difference Between Monotonic Stack Problems:
#
# LC 739 - Daily Temperatures:
# Nearest Greater Element
# Answer = Current Index - Popped Index
#
# LC 503 - Next Greater Element II:
# Circular Next Greater Element
# Answer = Current Value
#
# LC 901 - Online Stock Span:
# Previous Greater Element
# Answer = 1 + Sum of Popped Spans
#
# LC 962 - Maximum Width Ramp:
# Farthest Greater or Equal Element
# Answer = Maximum Ending Index - Starting Index
#          for a valid pair.
#
# Common Mistakes:
# - Pushing every element onto the stack.
# - Removing earlier candidates while building the stack.
# - Traversing from left to right during the second phase.
# - Using < instead of <= while popping.
# - Using if instead of while.
# - Storing values instead of indices.
# - Assuming all intermediate elements must satisfy
#   the ramp condition.
#
# Memory Trick:
#
# Maximum Width    -> Earliest Left + Farthest Right
# Left to Right    -> Build Candidate Stack
# Right to Left    -> Resolve Candidates
# Push Smaller     -> Preserve Useful Starting Positions
# Pop Greater/Equal-> Calculate Maximum Width
#
# Nearest Greater  -> Resolve while traversing forward
# Farthest Greater -> Build candidates and traverse backwards


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        n = len(nums)
        stack = []
        maxWidth = 0

        for i in range(n):
            if not stack or nums[i] < nums[stack[-1]]:
                stack.append(i)

        for j in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[j]:
                i = stack.pop()
                maxWidth = max(maxWidth, j - i)

            if not stack:
                break

        return maxWidth