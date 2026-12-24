class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # LC 3 - Longest Substring Without Repeating Characters
        # Pattern: Variable Sliding Window + HashMap

        # 1. BRUTE FORCE APPROACH
        # - Iterate through every possible starting index.
        # - Create an empty set for each starting index.
        # - Expand the substring until a duplicate is encountered.
        # - Update the maximum length for every valid substring.
        # - Repeat the process for the next starting index.
        # TC: O(N^2) | SC: O(N)

        # 2. OPTIMAL APPROACH
        # - Maintain a sliding window with left and right pointers.
        # - Use a dictionary to store each character's last seen index.
        # - When a duplicate occurs inside the current window,
        #   move left past its previous occurrence.
        # - Update the character's latest index and maximum length.
        # - Continue until the end of the string.
        # TC: O(N) average | SC: O(N)

        # 3. DRY RUN
        # Input: s = "abba"
        #
        # right | char | left | dictionary     | window | maxLength
        #   0   |  a   |  0   | {a:0}          | "a"    | 1
        #   1   |  b   |  0   | {a:0,b:1}      | "ab"   | 2
        #   2   |  b   |  2   | {a:0,b:2}      | "b"    | 2
        #   3   |  a   |  2   | {a:3,b:2}      | "ba"   | 2
        #
        # At right = 2: left = max(0, 1+1) = 2
        # At right = 3: left = max(2, 0+1) = 2
        # Output: 2

        d = {}
        maxLength = 0
        left = 0
        for right in range(len(s)):
            if s[right] in d:
                # Check whether the character has appeared before.
                left = max(left, d[s[right]] + 1)
                # Move past the previous duplicate.
                # max() prevents left from moving backward.
            d[s[right]] = right
            # Update the latest index of the current character.
            maxLength = max(maxLength, right - left + 1)
            # Calculate the current valid window length
            # and update the maximum length.
        return maxLength


        # 4. KEY TAKEAWAYS
        # - Identification: Longest contiguous substring + uniqueness.
        # - Variable window: Size changes based on duplicates.
        # - Window length: right - left + 1.
        # - Dictionary stores character indices, not frequencies.
        # - Never move the left pointer backward.
        # - Update left BEFORE overwriting the previous index.
        # - Never clear the entire window upon finding a duplicate.
        # - HashMap allows jumping directly past duplicates.
        # - Edge cases: "", "abba", "bbbbb", "dvdf", " ".
        # - TC: O(N) average because we traverse the string once.
        # - SC: O(min(N, alphabet size)) for the dictionary.