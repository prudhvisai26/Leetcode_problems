# ============================================================
# 739. Daily Temperatures
# Difficulty: Medium
# Pattern: Monotonic Decreasing Stack | Next Greater Element
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize an answer array of size n with zeros.
# 2. Traverse each temperature using an outer loop.
# 3. Use an inner loop to search for the first warmer day.
# 4. If a warmer day is found, store the difference between
#    the indices and break the inner loop.
# 5. Return the answer array.
#
# Formula:
# ans[i] = j - i
#
# Time Complexity: O(n²)
# Auxiliary Space: O(1), excluding the output array.
#
# Bottleneck:
# We repeatedly traverse future temperatures for every day.
# A decreasing temperature array results in worst-case time.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - MONOTONIC DECREASING STACK
# ------------------------------------------------------------
#
# Intuition:
# Whenever we encounter a warmer temperature, we can resolve
# multiple previous days that were waiting for a warmer day.
#
# Maintain a stack containing indices of unresolved days
# whose temperatures are in non-increasing order.
#
# Approach:
# 1. Initialize an empty stack and an answer array with zeros.
# 2. Traverse temperatures from left to right.
# 3. While the current temperature is greater than the
#    temperature at the stack's top index, pop that index.
# 4. Calculate the difference between the current index and
#    the popped index and update the answer array.
# 5. Push the current index and continue traversing.
#
# Important Formula:
#
# ans[prevIndex] = currentIndex - prevIndex
#
# Pop Condition:
#
# temperatures[i] > temperatures[stack[-1]]
#
# Why store indices?
# - We need the distance between days.
# - We can retrieve temperatures using indices.
# - We need to update the corresponding answer position.
#
# Why use while instead of if?
# - A single warmer day can resolve multiple previous days.
#
# Why use > instead of >=?
# - Equal temperatures are not considered warmer.
#
# Why initialize the answer array with zeros?
# - Days without a future warmer temperature remain zero.
#
# Time Complexity: O(n)
# - Every index is pushed exactly once.
# - Every index is popped at most once.
# - Total stack operations are at most 2n.
#
# Auxiliary Space: O(n)
# - In the worst case, all indices remain in the stack.
#
# Output Space: O(n)


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
# temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
#
# Initial:
# stack = []
# ans   = [0, 0, 0, 0, 0, 0, 0, 0]
#
# -------------------------------------------------------------
# i | Temp | Popped    | Stack      | Answer
# -------------------------------------------------------------
# 0 |  73  | None      | [0]        | [0,0,0,0,0,0,0,0]
# 1 |  74  | 0         | [1]        | [1,0,0,0,0,0,0,0]
# 2 |  75  | 1         | [2]        | [1,1,0,0,0,0,0,0]
# 3 |  71  | None      | [2,3]      | [1,1,0,0,0,0,0,0]
# 4 |  69  | None      | [2,3,4]    | [1,1,0,0,0,0,0,0]
# 5 |  72  | 4,3       | [2,5]      | [1,1,0,2,1,0,0,0]
# 6 |  76  | 5,2       | [6]        | [1,1,4,2,1,1,0,0]
# 7 |  73  | None      | [6,7]      | [1,1,4,2,1,1,0,0]
# -------------------------------------------------------------
#
# Detailed explanation at index 5:
#
# Current temperature = 72
# Stack indices       = [2, 3, 4]
# Stack temperatures  = [75, 71, 69]
#
# 72 > 69:
# Pop index 4
# ans[4] = 5 - 4 = 1
#
# 72 > 71:
# Pop index 3
# ans[3] = 5 - 3 = 2
#
# 72 < 75:
# Stop popping.
# Push index 5.
#
# Stack = [2, 5]
#
# Detailed explanation at index 6:
#
# Current temperature = 76
#
# 76 > 72:
# Pop index 5
# ans[5] = 6 - 5 = 1
#
# 76 > 75:
# Pop index 2
# ans[2] = 6 - 2 = 4
#
# Push index 6.
#
# Remaining indices 6 and 7 have no future warmer day.
#
# Final Output:
# [1, 1, 4, 2, 1, 1, 0, 0]


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element:
# [73] -> [0]
#
# Strictly increasing temperatures:
# [30, 40, 50, 60] -> [1, 1, 1, 0]
#
# Strictly decreasing temperatures:
# [60, 50, 40, 30] -> [0, 0, 0, 0]
#
# All equal temperatures:
# [70, 70, 70] -> [0, 0, 0]
#
# Duplicate temperatures followed by a warmer day:
# [70, 70, 75] -> [2, 1, 0]
#
# Multiple pops in a single iteration:
# [75, 70, 65, 80] -> [3, 2, 1, 0]


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Next greater element.
# - First greater element towards the right.
# - Number of days until a warmer temperature.
# - Distance to the nearest greater element.
#
# Monotonic Stack Rules (Left to Right):
#
# Next Greater Element:
# Decreasing Stack -> Pop while top < current.
#
# Next Smaller Element:
# Increasing Stack -> Pop while top > current.
#
# Previous Greater Element:
# Decreasing Stack -> Pop while top <= current.
#
# Previous Smaller Element:
# Increasing Stack -> Pop while top >= current.
#
# Important Formulas:
#
# Next Distance     = currentIndex - poppedIndex
# Previous Distance = currentIndex - stack[-1]
#
# Common Mistakes:
# - Storing temperatures instead of indices.
# - Using if instead of while.
# - Using >= instead of >.
# - Forgetting to push the current index.
# - Updating ans[i] instead of ans[poppedIndex].
# - Assuming nested loops always result in O(n²).
#
# Memory Trick:
#
# Next Greater    -> Decreasing Stack
# Next Smaller    -> Increasing Stack
# Distance        -> Store Indices
# Next Element    -> Answer while popping
# Previous Element-> Answer after popping
#
# Each index enters once and leaves at most once.


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        stack = []
        ans = [0] * n

        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prevIndex = stack.pop()
                ans[prevIndex] = i - prevIndex

            stack.append(i)

        return ans