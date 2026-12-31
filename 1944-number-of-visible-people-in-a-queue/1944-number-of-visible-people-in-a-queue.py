# LeetCode 1944 - Number of Visible People in a Queue
# Difficulty: Hard
# Pattern: Monotonic Decreasing Stack

# ============================================================
# 1. BRUTE FORCE APPROACH
# ============================================================
# 1. Traverse every person using an outer loop.
# 2. Traverse all people to their right using an inner loop.
# 3. Maintain the maximum height between both people.
# 4. If maxBetween < min(heights[i], heights[j]),
#    increment the visibility count.
# 5. Stop when we encounter a person taller than the observer.
#
# Time Complexity: O(n²)
# Space Complexity: O(1), excluding output
#
# Drawback:
# Repeatedly traversing the same people for different observers.

# ============================================================
# 2. OPTIMAL APPROACH - MONOTONIC DECREASING STACK
# ============================================================
# 1. Traverse the array from right to left.
# 2. Maintain a decreasing stack of indices by height.
# 3. Pop all people shorter than the current person.
# 4. Every popped person is visible, so increment the count.
# 5. If the stack is still non-empty, increment the count
#    once more because the first taller person is visible.
# 6. Push the current index onto the stack.
#
# Important Observation:
# A shorter person removed from the stack cannot be visible
# to any future observer on the left because the current
# taller person will block them.
#
# Visibility Condition:
# maxBetween < min(heights[i], heights[j])
#
# Count = Number of popped elements
#         + 1 if stack is still non-empty after popping
#
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Every element is pushed once and popped at most once.

# ============================================================
# 3. DRY RUN
# ============================================================
# Input: heights = [10, 6, 8, 5, 11, 9]
#
# Stack represented using heights for better understanding.
# Stack order: Bottom -> Top
#
# i | Height | Popped | Taller Visible | Count | Stack
# --|--------|--------|----------------|-------|-------------
# 5 |   9    |   -    |       No       |   0   | [9]
# 4 |   11   |   9    |       No       |   1   | [11]
# 3 |   5    |   -    |       11       |   1   | [11,5]
# 2 |   8    |   5    |       11       |   2   | [11,8]
# 1 |   6    |   -    |       8        |   1   | [11,8,6]
# 0 |   10   |  6,8   |       11       |   3   | [11,10]
#
# Output: [3, 1, 2, 1, 1, 0]

# ============================================================
# 4. EDGE CASES
# ============================================================
# Single person:
# [5] -> [0]
#
# Strictly increasing heights:
# [1,2,3,4] -> [1,1,1,0]
#
# Strictly decreasing heights:
# [4,3,2,1] -> [1,1,1,0]
#
# Tallest person at the beginning:
# [10,1,2,3,4] -> [4,1,1,1,0]
#
# Two people:
# [5,10] -> [1,0]

# ============================================================
# 5. KEY TAKEAWAYS
# ============================================================
# - Visibility and blocking problems suggest Monotonic Stack.
# - Looking towards the right -> Traverse right to left.
# - Pop shorter people and count each pop.
# - The first taller person is also visible.
# - Everyone beyond that taller person is blocked.
# - Store indices when positions are required.
# - Heights alone are also sufficient for this problem.
# - All heights are distinct according to the constraints.

# ============================================================
# 6. IMPLEMENTATION
# ============================================================

class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:
        n = len(heights)
        st = []
        ans = [0] * n

        for i in range(n - 1, -1, -1):

            # Count visible shorter people
            while st and heights[st[-1]] < heights[i]:
                st.pop()
                ans[i] += 1

            # The first taller person is also visible
            if st:
                ans[i] += 1

            st.append(i)

        return ans