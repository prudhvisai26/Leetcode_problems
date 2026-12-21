class Solution:
    def trap(self, height: list[int]) -> int:

        # LC 42 - Trapping Rain Water
        # Pattern: Two Pointers + Running Maximum

        # 1. BRUTE FORCE
        # - Iterate through every index.
        # - Find the maximum height on its left and right.
        # - Calculate min(left_max, right_max) - height[i].
        # - Accumulate the trapped water for every index.
        # TC: O(N^2) | SC: O(1)

        # 2. BETTER APPROACH - PREFIX AND SUFFIX ARRAYS
        # - Precompute maximum heights from left to right.
        # - Precompute maximum heights from right to left.
        # - Calculate trapped water using both arrays.
        # TC: O(N) | SC: O(N)

        # 3. OPTIMAL APPROACH
        # - Initialize two pointers at opposite ends.
        # - Maintain maximum heights encountered from both sides.
        # - Process the side with the smaller current height.
        # - Update its maximum and calculate trapped water.
        # - Move that pointer inward until both pointers meet.
        # TC: O(N) | SC: O(1)

        # 4. DRY RUN
        # Input: height = [4,2,0,3,2,5]
        #
        # Left | Right | LMax | RMax | Water Added | Total
        #   0  |   5   |  4   |  0   |   4-4 = 0   |  0
        #   1  |   5   |  4   |  0   |   4-2 = 2   |  2
        #   2  |   5   |  4   |  0   |   4-0 = 4   |  6
        #   3  |   5   |  4   |  0   |   4-3 = 1   |  7
        #   4  |   5   |  4   |  0   |   4-2 = 2   |  9
        #
        # Stop: left == right
        # Output: 9

        left, right = 0, len(height) - 1
        left_max, right_max = 0, 0
        water = 0

        while left < right:

            if height[left] < height[right]:

                # Process the left boundary
                left_max = max(left_max, height[left])
                water += left_max - height[left]
                left += 1

            else:

                # Process the right boundary
                right_max = max(right_max, height[right])
                water += right_max - height[right]
                right -= 1

        return water

        # 5. KEY TAKEAWAYS
        # - Identification: Water trapped between elevations.
        # - Water level depends on the shorter maximum boundary.
        # - Formula: min(left_max, right_max) - height[i].
        # - Maintain running maximums to avoid extra arrays.
        # - Process the shorter current boundary first.
        # - Update maximum BEFORE calculating trapped water.
        # - Accumulate water instead of maintaining maximum area.
        # - Never sort because original positions matter.
        # - Increasing or decreasing arrays trap zero water.
        # - TC: O(N) | SC: O(1)