"""
LC 128 - Longest Consecutive Sequence
Pattern: Arrays and Hashing (HashSet)
Difficulty: Medium

BRUTE FORCE:
- Sort the array.
- Traverse the sorted array and count consecutive elements.
- Skip duplicates.
- Reset the counter whenever the sequence breaks.
- Maintain the maximum sequence length.

TC: O(N log N)
SC: O(N) worst case due to Python sorting.

OPTIMAL APPROACH:
- Convert the array into a set to remove duplicates
  and enable average O(1) lookups.
- Iterate over the set.
- A number is the starting point of a sequence only
  if its immediate predecessor (num - 1) is absent.
- Keep checking whether num + 1 exists.
- Increment the current number and sequence length.
- Update the maximum length after each sequence.

DRY RUN:
Input = [8, 2, 5, 7, 4, 6, 1]

seen = {1, 2, 4, 5, 6, 7, 8}

Illustrative traversal order:

s = 1
0 not in seen → Starting point
Sequence = [1,2]
curr_len = 2
maxLength = 2

s = 2
1 in seen → Skip

s = 4
3 not in seen → Starting point
Sequence = [4,5,6,7,8]
curr_len = 5
maxLength = 5

s = 5,6,7,8
Previous elements exist → Skip

Output = 5

WHY O(N) DESPITE NESTED LOOPS?
- The inner loop runs only from sequence starting points.
- Each unique number belongs to exactly one sequence.
- No sequence is traversed more than once.
- Total work across all inner loops is O(N).

KEY TAKEAWAYS:
- Use a HashSet for average O(1) existence checks.
- Starting point condition: num - 1 not in seen.
- Continue sequence while num + 1 in seen.
- Iterate over seen instead of nums to avoid repeated
  traversal caused by duplicate starting elements.
- Initialize curr_len = 1 because the starting number exists.
- Initialize maxLength = 0 to handle empty input.
- Set traversal order does not affect correctness.
- Nested loops do not automatically imply O(N²).

TC: O(N) average
SC: O(N)
"""

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # Remove duplicates and enable fast lookups
        seen = set(nums)
        maxLength = 0

        for s in seen:

            # Start counting only from the beginning of a sequence
            if s - 1 not in seen:
                curr_num = s
                curr_len = 1

                # Expand the consecutive sequence
                while curr_num + 1 in seen:
                    curr_num += 1
                    curr_len += 1

                maxLength = max(maxLength, curr_len)

        return maxLength