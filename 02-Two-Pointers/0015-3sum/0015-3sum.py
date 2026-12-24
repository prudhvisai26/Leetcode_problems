class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        # LC 15 - 3Sum
        # Pattern: Sorting + Two Pointers

        # 1. BRUTE FORCE
        # - Use three nested loops to generate every triplet.
        # - Check whether the triplet sum equals zero.
        # - Store sorted triplets in a set to eliminate duplicates.
        # TC: O(N^3) average | SC: O(N^2) worst case for the set

        # 2. OPTIMAL APPROACH
        # - Sort the array to enable two-pointer traversal.
        # - Fix one element using the outer loop.
        # - Reduce the problem to Two Sum II with target -nums[i].
        # - Move pointers based on whether the total is positive or negative.
        # - Store valid triplets and skip duplicates at all three pointers.
        # TC: O(N^2) | SC: O(N) for Python sorting, excluding output

        # 3. DRY RUN
        # Input: [-1,0,1,2,-1,-4]
        # Sorted: [-4,-1,-1,0,1,2]
        #
        # i | Left | Right | Values       | Sum | Action
        # 0 |  1   |   5   | [-4,-1,2]    | -3  | left++
        # 0 |  2   |   5   | [-4,-1,2]    | -3  | left++
        # 0 |  3   |   5   | [-4,0,2]     | -2  | left++
        # 0 |  4   |   5   | [-4,1,2]     | -1  | left++
        # 1 |  2   |   5   | [-1,-1,2]    |  0  | Append
        # 1 |  3   |   4   | [-1,0,1]     |  0  | Append
        # 2 |  -   |   -   | Duplicate -1 |  -  | Continue
        # 3 |  4   |   5   | [0,1,2]      |  3  | right--
        #
        # Output: [[-1,-1,2],[-1,0,1]]

        result = []
        nums.sort()

        for i in range(len(nums) - 2):

            # Remaining elements are positive
            if nums[i] > 0:
                break

            # Skip duplicate fixed elements
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1

            while left < right:
                total = nums[left] + nums[i] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    # Skip duplicate left elements
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Skip duplicate right elements
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total > 0:
                    right -= 1
                else:
                    left += 1

        return result

        # 4. KEY TAKEAWAYS
        # - Identification: Triplet sum + unique combinations.
        # - Sort first to enable pointer movement and duplicate skipping.
        # - Fix one element and solve Two Sum II.
        # - Outer loop runs until n-2 (exclusive).
        # - total < 0: Move left forward.
        # - total > 0: Move right backward.
        # - total == 0: Append and move both pointers.
        # - Use continue for duplicate fixed elements.
        # - Use while to skip consecutive pointer duplicates.
        # - Break when nums[i] > 0, not >= 0.
        # - Edge cases: [0,0,0], all positive, all negative, duplicates.
        # - Sorting modifies the original array.
        # - TC: O(N log N + N^2) = O(N^2).
        # - SC: O(N) for Python sorting, excluding output.