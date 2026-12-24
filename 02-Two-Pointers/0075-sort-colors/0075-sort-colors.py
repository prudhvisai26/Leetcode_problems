class Solution:
    def sortColors(self, nums: list[int]) -> None:

        # LC 75 - Sort Colors
        # Pattern: Three Pointers / Dutch National Flag Algorithm

        # 1. BRUTE FORCE / TWO-PASS APPROACH
        # - Count the occurrences of 0, 1 and 2.
        # - Traverse the array again.
        # - Overwrite elements according to their frequencies.
        # TC: O(N) | SC: O(1) | Two passes

        # 2. OPTIMAL APPROACH
        # - Maintain three pointers: low, mid and high.
        # - low represents the next position for 0.
        # - mid examines the current unexplored element.
        # - high represents the next position for 2.
        # - Rearrange elements through in-place swapping.
        # TC: O(N) | SC: O(1) | One pass

        # 3. DRY RUN
        # Input: nums = [2,0,2,1,1,0]
        #
        # Pointers shown BEFORE each operation.
        #
        # Low | Mid | High | Value | Action      | Result
        #  0  |  0  |  5   |   2   | Swap high   | [0,0,2,1,1,2]
        #  0  |  0  |  4   |   0   | Swap low    | [0,0,2,1,1,2]
        #  1  |  1  |  4   |   0   | Swap low    | [0,0,2,1,1,2]
        #  2  |  2  |  4   |   2   | Swap high   | [0,0,1,1,2,2]
        #  2  |  2  |  3   |   1   | mid++       | [0,0,1,1,2,2]
        #  2  |  3  |  3   |   1   | mid++       | [0,0,1,1,2,2]
        #
        # Stop: mid = 4, high = 3
        # Final array: [0,0,1,1,2,2]

        low, mid, high = 0, 0, len(nums) - 1

        while mid <= high:

            if nums[mid] == 0:
                # Move 0 to the beginning
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1

            elif nums[mid] == 1:
                # Already belongs in the middle region
                mid += 1

            else:
                # Move 2 to the end
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1

                # Do not increment mid because the incoming
                # element has not been examined yet.

        # 4. KEY TAKEAWAYS
        # - Identification: Three distinct values + in-place sorting.
        # - Before low: All 0s.
        # - From low to mid-1: All 1s.
        # - From mid to high: Unexplored elements.
        # - After high: All 2s.
        # - Use mid <= high to process the last unexplored element.
        # - Encounter 0: Swap with low, increment low and mid.
        # - Encounter 1: Increment mid.
        # - Encounter 2: Swap with high, decrement high only.
        # - Every iteration reduces the unexplored region by one.
        # - No explicit return required for in-place modification.
        # - TC: O(N) | SC: O(1)