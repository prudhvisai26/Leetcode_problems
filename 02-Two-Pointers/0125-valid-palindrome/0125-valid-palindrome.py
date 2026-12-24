class Solution:
    def isPalindrome(self, s: str) -> bool:

        # LC 125 - Valid Palindrome
        # Pattern: Two Pointers - Opposite Direction

        # 1. BRUTE FORCE
        # - Filter out all non-alphanumeric characters.
        # - Convert remaining characters to lowercase.
        # - Compare the cleaned string with its reverse.
        # TC: O(N) | SC: O(N)

        # 2. OPTIMAL APPROACH
        # - Initialize pointers at opposite ends.
        # - Skip non-alphanumeric characters on either side.
        # - Compare valid characters after converting to lowercase.
        # - Return False immediately if a mismatch occurs.
        # - Move both pointers inward until they meet.
        # TC: O(N) | SC: O(1)

        # 3. DRY RUN
        # Input: s = "A,b:a!"
        #
        # Left | Right | Characters | Action
        #   0  |   5   | A, !       | Skip right
        #   0  |   4   | A, a       | Match, move both
        #   1  |   3   | comma, :   | Skip left
        #   2  |   3   | b, :       | Skip right
        #   2  |   2   | b, b       | Stop
        #
        # Output: True

        left, right = 0, len(s) - 1

        while left < right:

            # Skip non-alphanumeric characters
            if not s[left].isalnum():
                left += 1

            elif not s[right].isalnum():
                right -= 1

            else:
                # Compare valid characters ignoring case
                if s[left].lower() != s[right].lower():
                    return False

                left += 1
                right -= 1

        return True

        # 4. KEY TAKEAWAYS
        # - Identification: Symmetry + comparison from both ends.
        # - isalnum() checks letters and digits.
        # - lower() handles case-insensitive comparison.
        # - Skip invalid characters independently.
        # - Move both pointers only after a successful match.
        # - left < right avoids unnecessary middle comparison.
        # - Avoid creating a cleaned string to achieve O(1) space.
        # - Edge cases: " ", "0P", ".,!", "a.", "AbBa".
        # - TC: O(N) | SC: O(1)