class Solution:
    def resultingString(self, s: str) -> str:

        # Step 1: Initialize an empty stack
        stack = []

        # Step 2: Traverse each character
        for ch in s:

            # Step 3: Check if stack is not empty
            if stack:
                prev = stack[-1]

                # Find alphabetic difference
                diff = abs(ord(ch) - ord(prev))

                # Step 4: Check consecutive characters
                # diff == 1  -> Normal consecutive (a,b)
                # diff == 25 -> Circular consecutive (a,z)
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue

            # Step 5: Add current character
            # if no consecutive pair exists
            stack.append(ch)

        # Return remaining characters
        return "".join(stack)


# ==================================================
# DRY RUN
# ==================================================
# Input:
# s = "abczy"
#
# Initial:
# stack = []
#
# Step 1: ch = 'a'
# Stack is empty, so push 'a'
# stack = ['a']
#
# Step 2: ch = 'b'
# prev = 'a'
# abs(ord('b') - ord('a')) = 1
# Consecutive characters -> Remove 'a'
# stack = []
#
# Step 3: ch = 'c'
# Stack is empty, so push 'c'
# stack = ['c']
#
# Step 4: ch = 'z'
# prev = 'c'
# abs(ord('z') - ord('c')) = 23
# Not consecutive -> Push 'z'
# stack = ['c', 'z']
#
# Step 5: ch = 'y'
# prev = 'z'
# abs(ord('y') - ord('z')) = 1
# Consecutive characters -> Remove 'z'
# stack = ['c']
#
# Final:
# "".join(stack) = "c"
#
# Output: "c"
#
# ==================================================
# ADDITIONAL EXAMPLES
# ==================================================
# Input:  "abc"
# Output: "c"
# Explanation: Remove "ab", leaving "c"
#
# Input:  "az"
# Output: ""
# Explanation: 'a' and 'z' are circular consecutive
#
# Input:  "abcd"
# Output: ""
# Explanation: Remove "ab", then remove "cd"
#
# Input:  "acbd"
# Output: "ad"
# Explanation: Remove "cb", leaving "ad"
#
# ==================================================
# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY: O(n)
# n = length of input string
# ==================================================
