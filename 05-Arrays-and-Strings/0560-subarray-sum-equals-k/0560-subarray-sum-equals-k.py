"""
LC 560 - Subarray Sum Equals K
Pattern: Prefix Sum + HashMap
Difficulty: Medium

BRUTE FORCE:
- Generate all possible contiguous subarrays using
  two nested loops.
- Maintain a running sum for each starting index.
- Whenever the running sum equals k, increment count.

TC: O(N²)
SC: O(1)

OPTIMAL APPROACH:
- Maintain a running prefix sum.
- Use a dictionary to store prefix sum frequencies.
- Initialize d = {0: 1} to handle subarrays starting
  at index 0.
- Calculate the required previous prefix sum.
- If it exists, increment count by its frequency.
- Update the current prefix sum frequency.
- Return the total count.

MATHEMATICAL INTUITION:

Current Prefix - Previous Prefix = K

Previous Prefix = Current Prefix - K

required = curr_sum - k

Every occurrence of the required previous prefix
represents one valid subarray ending at the current index.

DRY RUN:
Input = [1, -1, 0]
k = 0

Initially:
curr_sum = 0
count = 0
d = {0: 1}

Iteration 1:
num = 1
curr_sum = 1
required = 1 - 0 = 1

1 not in d
count = 0
d = {0: 1, 1: 1}

Iteration 2:
num = -1
curr_sum = 0
required = 0 - 0 = 0

0 exists in d with frequency 1
count = 0 + 1 = 1
d = {0: 2, 1: 1}

Iteration 3:
num = 0
curr_sum = 0
required = 0 - 0 = 0

0 exists in d with frequency 2
count = 1 + 2 = 3
d = {0: 3, 1: 1}

Valid subarrays:
[1, -1]
[1, -1, 0]
[0]

Output = 3

KEY TAKEAWAYS:
- Required prefix = curr_sum - k.
- Initialize d = {0: 1} for the empty prefix.
- Store prefix sum frequencies instead of indices.
- Always check before updating the dictionary.
- Updating first can count empty subarrays when k = 0.
- Increment count by frequency, not simply by 1.
- Store prefix sums, not individual array elements.
- Works with positive numbers, negative numbers and zeroes.
- Standard sliding window shrinking fails with negative numbers.
- Remember: Calculate → Check → Update.

TC: O(N) average
SC: O(N)
"""

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curr_sum = 0
        count = 0

        # Empty prefix handles subarrays starting at index 0
        d = {0: 1}

        for num in nums:
            curr_sum += num
            required = curr_sum - k

            # Count all matching previous prefix sums
            if required in d:
                count += d[required]

            # Update frequency after checking
            if curr_sum in d:
                d[curr_sum] += 1
            else:
                d[curr_sum] = 1

        return count