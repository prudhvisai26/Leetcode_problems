class Solution:
    def maxArea(self, height: list[int]) -> int:

        # LC 11 - Container With Most Water
        # Pattern: Two Pointers + Greedy Elimination

        # 1. BRUTE FORCE
        # - Generate every possible pair of vertical lines.
        # - Calculate width and minimum height for each pair.
        # - Calculate area and maintain the maximum.
        # TC: O(N^2) | SC: O(1)

        # 2. OPTIMAL APPROACH
        # - Initialize two pointers at opposite ends for maximum width.
        # - Calculate area using width and the shorter wall.
        # - Update the maximum area encountered.
        # - Move the shorter wall inward to find a potentially taller one.
        # - Continue until both pointers meet.
        # TC: O(N) | SC: O(1)

        # 3. DRY RUN
        # Input: height = [1,8,6,2,5,4,8,3,7]
        #
        # Left | Right | MinHeight | Width | Area | MaxArea | Action
        #   0  |   8   |     1     |   8   |   8  |    8    | left++
        #   1  |   8   |     7     |   7   |  49  |   49    | right--
        #   1  |   7   |     3     |   6   |  18  |   49    | right--
        #   1  |   6   |     8     |   5   |  40  |   49    | right--
        #   1  |   5   |     4     |   4   |  16  |   49    | right--
        #   1  |   4   |     5     |   3   |  15  |   49    | right--
        #   1  |   3   |     2     |   2   |   4  |   49    | right--
        #   1  |   2   |     6     |   1   |   6  |   49    | right--
        #
        # Output: 49

        left, right = 0, len(height) - 1
        max_area = 0

        while left < right:

            # Water capacity is limited by the shorter wall
            area = (right - left) * min(height[left], height[right])
            max_area = max(max_area, area)

            # Eliminate the shorter wall
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area

        # 4. KEY TAKEAWAYS
        # - Identification: Maximum area between two boundaries.
        # - Area = Width * Minimum height.
        # - Width = right - left, NOT right - left + 1.
        # - Start with maximum possible width.
        # - Moving the taller wall cannot improve the current area
        #   because width decreases and limiting height cannot increase.
        # - Always move the shorter wall.
        # - Equal heights: Either pointer can move.
        # - Do not sort because original positions determine width.
        # - Edge cases: Equal heights, all zeros, increasing heights.
        # - TC: O(N) | SC: O(1)