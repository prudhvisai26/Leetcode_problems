from collections import Counter, defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        # LC 76 - Minimum Window Substring
        # Pattern: Variable Sliding Window + Frequency Map

        # 1. BRUTE FORCE
        # - Create a frequency dictionary for t.
        # - Iterate through every possible starting index in s.
        # - Expand using another pointer while maintaining frequencies.
        # - Once all requirements are satisfied, update minimum length.
        # - Repeat for every starting index.
        # TC: O(N^2 + M) for a fixed alphabet
        # SC: O(1) auxiliary space for a fixed alphabet

        # 2. OPTIMAL APPROACH
        # - Maintain two dictionaries: required and window.
        # - Track satisfied distinct character requirements using have.
        # - Expand right and increment incoming character frequency.
        # - When have == need, shrink while the window is valid.
        # - Store the starting index and minimum length.
        # - Extract the minimum substring once at the end.
        # TC: O(N + M) | SC: O(1) for a fixed alphabet
        # N = len(s), M = len(t)

        # 3. DRY RUN
        # Input: s = "ADOBECODEBANC", t = "ABC"
        #
        # required = {'A': 1, 'B': 1, 'C': 1}
        # need = 3, have = 0
        #
        # Left | Right | Window        | Have | MinLen | Action
        #   0  |   0   | A             |  1   | inf    | Expand
        #   0  |   3   | ADOB          |  2   | inf    | Expand
        #   0  |   5   | ADOBEC        |  3   |  6     | Shrink
        #   1  |   5   | DOBEC         |  2   |  6     | Expand
        #   1  |  10   | DOBECODEBA    |  3   |  6     | Shrink
        #   5  |  10   | CODEBA        |  3   |  6     | Shrink
        #   6  |  10   | ODEBA         |  2   |  6     | Expand
        #   6  |  12   | ODEBANC       |  3   |  6     | Shrink
        #   7  |  12   | DEBANC        |  3   |  6     | Shrink
        #   8  |  12   | EBANC         |  3   |  5     | Shrink
        #   9  |  12   | BANC          |  3   |  4     | Shrink
        #  10  |  12   | ANC           |  2   |  4     | Stop
        #
        # Output: "BANC"

        if not s or not t or len(t) > len(s):
            return ""

        # Store required and current window frequencies
        required = Counter(t)
        window = defaultdict(int)

        have = 0
        need = len(required)

        left = 0
        min_length = float("inf")
        result_start = 0

        for right in range(len(s)):

            # Expand the window
            char = s[right]
            window[char] += 1

            # Increment have only when the exact requirement is met
            if char in required and window[char] == required[char]:
                have += 1

            # Shrink while all character requirements are satisfied
            while have == need:

                # Update minimum BEFORE shrinking
                if right - left + 1 < min_length:
                    min_length = right - left + 1
                    result_start = left

                # Remove outgoing character
                outgoing = s[left]
                window[outgoing] -= 1

                # Decrement have only when a requirement becomes unsatisfied
                if outgoing in required and window[outgoing] < required[outgoing]:
                    have -= 1

                left += 1

        # No valid substring found
        if min_length == float("inf"):
            return ""

        # Extract the substring only once
        return s[result_start:result_start + min_length]

        # 4. KEY TAKEAWAYS
        # - Identification: Minimum substring + required frequencies.
        # - Character order does not matter, but duplicates matter.
        # - Counter(t) automatically creates a frequency dictionary.
        # - need = Number of distinct character requirements.
        # - have = Number of satisfied distinct requirements.
        # - Increment have only when frequency == required frequency.
        # - Decrement have when frequency falls below requirement.
        # - Valid window condition: have == need.
        # - Update minimum BEFORE shrinking.
        # - Store indices instead of repeatedly slicing strings.
        # - Both pointers move forward at most N times.
        # - TC: O(N + M).
        # - SC: O(1) auxiliary space for 52 English letters.
        # - Edge cases: Empty strings, duplicates, missing characters.