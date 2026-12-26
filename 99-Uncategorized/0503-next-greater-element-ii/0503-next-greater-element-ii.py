# ============================================================
# 503. Next Greater Element II
# Difficulty: Medium
# Pattern: Monotonic Decreasing Stack | Circular Array
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize an answer array of size n with -1.
# 2. Traverse each element using an outer loop.
# 3. Use an inner loop to check the next n-1 elements.
# 4. Use modulo to handle circular traversal.
# 5. When a greater element is found, store its value
#    and break the inner loop.
#
# Important Formula:
#
# circularIndex = (i + j) % n
#
# Time Complexity: O(n²)
# Auxiliary Space: O(1), excluding the output array.
#
# Bottleneck:
# We repeatedly traverse the array to find the next
# greater element for every index.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - CIRCULAR MONOTONIC DECREASING STACK
# ------------------------------------------------------------
#
# Intuition:
# Whenever we encounter a greater element, we can resolve
# multiple previously encountered smaller elements.
#
# Since the array is circular, traverse it twice using
# modulo without physically duplicating the array.
#
# Maintain a stack containing unresolved indices whose
# values are in non-increasing order.
#
# Approach:
# 1. Initialize an empty stack and an answer array with -1.
# 2. Traverse the array from 0 to 2*n - 1.
# 3. Calculate the circular index using idx = i % n.
# 4. While the current element is greater than the element
#    at the stack's top index, pop and update its answer.
# 5. Push indices only during the first traversal.
#
# Important Formulas:
#
# Circular Index = i % n
# Traversal      = 2 * n
# ans[prevIndex] = nums[idx]
#
# Pop Condition:
#
# nums[idx] > nums[stack[-1]]
#
# Push Condition:
#
# i < n
#
# Why traverse twice?
# - The next greater element may exist before the current
#   index due to the circular nature of the array.
#
# Why use modulo?
# - Modulo converts indices beyond n-1 into valid indices.
# - Avoids creating a duplicate array.
#
# Why push indices only during the first traversal?
# - Every original index needs to be processed only once.
# - The second traversal resolves remaining indices.
# - Avoids unnecessary stack operations.
#
# Why use a separate variable idx?
# - i tracks the actual traversal position.
# - idx tracks the circular array position.
# - We need i to determine whether we are in the
#   first or second traversal.
#
# Why use > instead of >=?
# - We need a strictly greater element.
#
# Why initialize the answer array with -1?
# - Elements without a greater element remain -1.
#
# Time Complexity: O(n)
# - The outer loop runs 2n times.
# - Every index is pushed exactly once.
# - Every index is popped at most once.
# - O(2n + n + n) = O(n).
#
# Auxiliary Space: O(n)
# - The stack stores at most n indices.
#
# Output Space: O(n)


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
# nums = [1, 2, 1]
# n = 3
#
# Initial:
# stack = []
# ans   = [-1, -1, -1]
#
# ------------------------------------------------------------
# i | idx | Value | Action        | Stack | Answer
# ------------------------------------------------------------
# 0 |  0  |   1   | Push 0        | [0]   | [-1,-1,-1]
# 1 |  1  |   2   | Pop 0, Push 1 | [1]   | [2,-1,-1]
# 2 |  2  |   1   | Push 2        | [1,2] | [2,-1,-1]
# ------------------------------------------------------------
#             SECOND TRAVERSAL
# ------------------------------------------------------------
# 3 |  0  |   1   | No change     | [1,2] | [2,-1,-1]
# 4 |  1  |   2   | Pop 2         | [1]   | [2,-1,2]
# 5 |  2  |   1   | No change     | [1]   | [2,-1,2]
# ------------------------------------------------------------
#
# Detailed Explanation:
#
# i = 0, idx = 0:
# Current value = 1
# Stack is empty.
# Push index 0.
#
# i = 1, idx = 1:
# Current value = 2
# 2 > 1, so pop index 0.
# ans[0] = 2
# Push index 1.
#
# i = 2, idx = 2:
# Current value = 1
# 1 < 2, so no popping.
# Push index 2.
#
# i = 3, idx = 0:
# Current value = 1
# 1 == 1, so no popping.
# Second traversal, so no pushing.
#
# i = 4, idx = 1:
# Current value = 2
# 2 > 1, so pop index 2.
# ans[2] = 2
# 2 == 2, so stop popping.
#
# i = 5, idx = 2:
# Current value = 1
# 1 < 2, so no popping.
#
# Index 1 remains unresolved because 2 is the maximum.
#
# Final Output:
# [2, -1, 2]


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element:
# [5] -> [-1]
#
# Strictly increasing array:
# [1, 2, 3, 4] -> [2, 3, 4, -1]
#
# Strictly decreasing array:
# [4, 3, 2, 1] -> [-1, 4, 4, 4]
#
# All equal elements:
# [3, 3, 3] -> [-1, -1, -1]
#
# Duplicate elements:
# [1, 2, 1, 2] -> [2, -1, 2, -1]
#
# Negative elements:
# [-3, -2, -1] -> [-2, -1, -1]
#
# Greater element available after wrapping around:
# [5, 1, 2, 3, 4] -> [-1, 2, 3, 4, 5]


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Next greater element.
# - Circular array traversal.
# - First strictly greater element towards the right.
# - Searching from the beginning after reaching the end.
#
# Important Formulas:
#
# Circular Index = i % n
# Traversal      = 2 * n
# Push Condition = i < n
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
# Difference Between LC 739 and LC 503:
#
# LC 739 - Daily Temperatures:
# Traversal     = n
# Default Value = 0
# Answer        = i - prevIndex
#
# LC 503 - Next Greater Element II:
# Traversal     = 2 * n
# Default Value = -1
# Answer        = nums[idx]
#
# Common Mistakes:
# - Traversing only once.
# - Forgetting modulo for circular indexing.
# - Overwriting the original loop variable.
# - Pushing indices unnecessarily during both traversals.
# - Using >= instead of >.
# - Storing distance instead of the actual greater value.
# - Physically duplicating the input array unnecessarily.
#
# Memory Trick:
#
# Circular Array -> Traverse Twice
# Valid Index    -> i % n
# Next Greater   -> Decreasing Stack
# First Pass     -> Push and Resolve
# Second Pass    -> Only Resolve
# No Greater     -> -1


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [-1] * n
        stack = []

        for i in range(2 * n):
            idx = i % n

            while stack and nums[idx] > nums[stack[-1]]:
                prevIndex = stack.pop()
                ans[prevIndex] = nums[idx]

            if i < n:
                stack.append(idx)

        return ans