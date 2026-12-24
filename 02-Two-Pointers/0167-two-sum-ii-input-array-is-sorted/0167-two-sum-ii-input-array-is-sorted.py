class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        # LC 167 - Two Sum II - Input Array Is Sorted
        # Pattern: Two Pointers - Opposite Direction

        # 1. BRUTE FORCE
        # - Iterate through every possible pair using nested loops.
        # - Check whether their sum equals the target.
        # - Return the corresponding 1-based indices.
        # TC: O(N^2) | SC: O(1)

        # 2. OPTIMAL APPROACH
        # - Since the array is sorted, initialize opposite pointers.
        # - Calculate the sum of both elements.
        # - If sum > target, decrease right to reduce the sum.
        # - If sum < target, increase left to increase the sum.
        # - If equal, return both indices using 1-based indexing.
        # TC: O(N) | SC: O(1)

        # 3. DRY RUN
        # Input: numbers = [1,2,4,6,8,9], target = 12
        #
        # Left | Right | Values | Sum | Action
        #   0  |   5   | 1 + 9  | 10  | left++
        #   1  |   5   | 2 + 9  | 11  | left++
        #   2  |   5   | 4 + 9  | 13  | right--
        #   2  |   4   | 4 + 8  | 12  | Found
        #
        # Output: [3, 5]

        left, right = 0, len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                # Return 1-based indices
                return [left + 1, right + 1]

            elif total > target:
                right -= 1

            else:
                left += 1

        # 4. KEY TAKEAWAYS
        # - Identification: Sorted array + pair + target sum.
        # - Smaller sum: Move left forward.
        # - Larger sum: Move right backward.
        # - Sorted order allows safe elimination of candidates.
        # - left < right prevents using the same element twice.
        # - Works with negative numbers and duplicates.
        # - HashMap alternative requires O(N) extra space.
        # - Exactly one solution is guaranteed.
        # - TC: O(N) | SC: O(1)