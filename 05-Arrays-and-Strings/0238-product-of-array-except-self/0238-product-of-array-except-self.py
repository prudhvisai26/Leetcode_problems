"""
LC 238 - Product of Array Except Self
Pattern: Arrays and Hashing - Prefix and Suffix Products
Difficulty: Medium

BRUTE FORCE:
- For every index i, traverse the entire array.
- Multiply all elements except the element at index i.
- Store the product in the result array.

TC: O(N²)
SC: O(1) excluding output.

BETTER APPROACH:
- Create separate prefix and suffix product arrays.
- Prefix stores the product of elements before index i.
- Suffix stores the product of elements after index i.
- Multiply both arrays at every index.

Example:
nums   = [1, 2, 3, 4]
prefix = [1, 1, 2, 6]
suffix = [24, 12, 4, 1]
result = [24, 12, 8, 6]

TC: O(N)
SC: O(N)

OPTIMAL APPROACH:
- Initialize the result array with ones.
- Traverse from left to right and store exclusive
  prefix products directly in the result array.
- Maintain a single variable rightProduct for suffix products.
- Traverse from right to left and multiply each prefix
  product by its corresponding suffix product.
- Return the result array.

DRY RUN:
Input = [1, 2, 3, 4]

Initially:
result = [1, 1, 1, 1]
rightProduct = 1

First Pass - Prefix Products:
i = 1 → [1, 1, 1, 1]
i = 2 → [1, 1, 2, 1]
i = 3 → [1, 1, 2, 6]

Second Pass - Suffix Products:
i = 2 → rightProduct = 4  → [1, 1, 8, 6]
i = 1 → rightProduct = 12 → [1, 12, 8, 6]
i = 0 → rightProduct = 24 → [24, 12, 8, 6]

Output = [24, 12, 8, 6]

KEY TAKEAWAYS:
- Product except self = Left product × Right product.
- Use exclusive prefix and suffix products.
- Initialize products with 1, the multiplicative identity.
- Start prefix traversal from index 1.
- Start suffix traversal from index n-2.
- Use nums[i-1] for exclusive prefix products.
- Use nums[i+1] for exclusive suffix products.
- Reuse the output array to eliminate extra storage.
- No division is required.
- Zeroes and negative numbers are handled naturally.
- Two sequential loops still give O(N) time complexity.

TC: O(N)
SC: O(1) excluding output, O(N) including output.
"""

from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        rightProduct = 1
        result = [1] * len(nums)

        # Store the product of all elements before index i
        for i in range(1, len(nums)):
            result[i] = result[i-1] * nums[i-1]

        # Multiply by the product of all elements after index i
        for i in range(len(nums)-2, -1, -1):
            rightProduct *= nums[i+1]
            result[i] *= rightProduct

        return result