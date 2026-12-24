from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        # Pattern: Variable Sliding Window + Frequency Map

        # 1. BRUTE FORCE
        # - Iterate through every possible starting index.
        # - Expand the substring while maintaining frequencies.
        # - Calculate replacements = length - maximum frequency.
        # - Update maximum length whenever replacements <= k.
        # TC: O(N^2) | SC: O(1) for 26 uppercase letters

        # 2. OPTIMAL APPROACH
        # - Expand the window and maintain character frequencies.
        # - Keep the most frequent character and replace the others.
        # - Shrink while required replacements exceed k.
        # - Update maximum length after obtaining a valid window.
        # TC: O(26*N) = O(N) | SC: O(26) = O(1)

        # 3. DRY RUN
        # Input: s = "AABABBA", k = 1
        #
        # Right | Char | Valid Window | Left | MaxFreq | MaxLength
        #   0   |  A   | A            |  0   |    1    |    1
        #   1   |  A   | AA           |  0   |    2    |    2
        #   2   |  B   | AAB          |  0   |    2    |    3
        #   3   |  A   | AABA         |  0   |    3    |    4
        #   4   |  B   | BAB          |  2   |    2    |    4
        #   5   |  B   | BABB         |  2   |    3    |    4
        #   6   |  A   | BBA          |  4   |    2    |    4
        #
        # Output: 4

        d = defaultdict(int)
        left = 0
        maxLength = 0

        for right in range(len(s)):

            # Expand window and update frequency
            d[s[right]] += 1

            # Shrink until replacements required are within k
            while (right - left + 1) - max(d.values()) > k:
                d[s[left]] -= 1
                left += 1

            maxLength = max(maxLength, right - left + 1)

        return maxLength

        # 4. KEY TAKEAWAYS
        # - Identification: Longest substring + at most K replacements.
        # - Window length = right - left + 1.
        # - Replacements = window length - maximum frequency.
        # - Keep the most frequent character to minimize replacements.
        # - Use while to restore actual window validity.
        # - Update maximum length AFTER shrinking.
        # - max(d.values()) gives maximum frequency.
        # - max(d) gives maximum key.
        # - Maximum 26 distinct uppercase characters.
        # - Edge cases: k=0, all identical, all unique, k=len(s).