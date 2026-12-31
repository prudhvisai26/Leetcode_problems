from collections import defaultdict

# LeetCode 438 - Find All Anagrams in a String
# Difficulty: Medium
# Pattern: Fixed-Size Sliding Window + Frequency Map

# ============================================================
# 1. BRUTE FORCE APPROACH
# ============================================================
# 1. Sort the string p.
# 2. Iterate through every possible starting index in s.
# 3. Extract a substring of length m.
# 4. Sort the substring and compare it with sorted p.
# 5. If both are equal, append the starting index.
#
# Time Complexity: O((n - m + 1) * m log m) for n >= m
# Space Complexity: O(m), excluding output
#
# Drawback:
# Repeatedly extracting and sorting overlapping substrings.

# ============================================================
# 2. OPTIMAL APPROACH - FIXED-SIZE SLIDING WINDOW
# ============================================================
# 1. Maintain two frequency dictionaries.
#    - target stores character frequencies of p.
#    - window stores character frequencies of the current window.
#
# 2. Increment the frequency of each incoming character.
# 3. If the window exceeds size m, remove the outgoing character.
# 4. Delete characters whose frequency becomes zero.
# 5. Once the window reaches size m, compare both dictionaries.
# 6. If equal, append the starting index.
#
# Important Formulas:
# Window Size         = m
# Incoming Character  = s[right]
# Outgoing Character  = s[right - m]
# Shrink Condition    = right >= m
# Compare Condition   = right >= m - 1
# Starting Index      = right - m + 1
#
# Time Complexity: O(n + m)
# Space Complexity: O(1), excluding output
#
# Dictionary comparison takes O(26) = O(1) because
# both strings contain only lowercase English letters.

# ============================================================
# 3. DRY RUN
# ============================================================
# Input: s = "cbaebabacd", p = "abc"
# target = {a:1, b:1, c:1}
# m = 3
#
# right | Add | Remove | Window | Match | Answer
# ------|-----|--------|--------|-------|---------
#   0   |  c  |   -    | c      |   -   | []
#   1   |  b  |   -    | cb     |   -   | []
#   2   |  a  |   -    | cba    |  Yes  | [0]
#   3   |  e  |   c    | bae    |  No   | [0]
#   4   |  b  |   b    | aeb    |  No   | [0]
#   5   |  a  |   a    | eba    |  No   | [0]
#   6   |  b  |   e    | bab    |  No   | [0]
#   7   |  a  |   b    | aba    |  No   | [0]
#   8   |  c  |   a    | bac    |  Yes  | [0, 6]
#   9   |  d  |   b    | acd    |  No   | [0, 6]
#
# Output: [0, 6]

# ============================================================
# 4. EDGE CASES
# ============================================================
# s = "ab",   p = "abc"  -> []
# s = "abc",  p = "abc"  -> [0]
# s = "aaaa", p = "aa"   -> [0, 1, 2]
# s = "abab", p = "ab"   -> [0, 1, 2]
# s = "xyz",  p = "abc"  -> []
# s = "a",    p = "a"    -> [0]

# ============================================================
# 5. KEY TAKEAWAYS
# ============================================================
# - Contiguous substring + fixed length -> Fixed Sliding Window.
# - Anagrams / permutations -> Frequency Map.
# - Target frequency remains constant.
# - Increment incoming and decrement outgoing characters.
# - Remove zero-frequency keys before dictionary comparison.
# - Dictionary length represents distinct characters.
# - Window size represents total characters including duplicates.
# - Use two independent if conditions for shrinking and comparing.

# ============================================================
# 6. IMPLEMENTATION
# ============================================================

class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        n, m = len(s), len(p)

        if m > n:
            return []

        target = defaultdict(int)
        window = defaultdict(int)
        ans = []

        for ch in p:
            target[ch] += 1

        for right in range(n):
            window[s[right]] += 1

            # Maintain a fixed window of size m
            if right >= m:
                outgoing = s[right - m]
                window[outgoing] -= 1

                if window[outgoing] == 0:
                    del window[outgoing]

            # Compare frequencies only for complete windows
            if right >= m - 1 and window == target:
                ans.append(right - m + 1)

        return ans