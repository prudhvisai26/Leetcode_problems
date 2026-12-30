# ============================================================
# 211. Design Add and Search Words Data Structure
# Difficulty: Medium
# Pattern: Trie + Recursive DFS + Wildcard Matching
# ============================================================

# 1. BRUTE FORCE APPROACH - LIST
# ------------------------------------------------------------
# 1. Maintain a list containing all inserted words.
# 2. For every search operation, iterate through stored words.
# 3. Skip words whose lengths differ from the search pattern.
# 4. Compare characters individually, treating '.' as a match
#    for any single character.
# 5. Return True if any complete word matches, otherwise False.
#
# Time Complexity:
# AddWord -> O(1) amortized list insertion
# Search  -> O(N * L) worst case
#
# Space Complexity: O(N * M) for stored strings
#
# N = Number of stored words
# L = Length of the search pattern
# M = Maximum stored word length
#
# Bottleneck:
# Every search may require comparing all stored words.


# 2. OPTIMAL APPROACH - TRIE + RECURSIVE DFS
# ------------------------------------------------------------
# ADD WORD:
# 1. Initialize curr to the root.
# 2. Traverse every character of the word.
# 3. Create a new TrieNode if the character is missing.
# 4. Move to the corresponding child node.
# 5. Mark the final node's isEnd as True.
#
# SEARCH:
# 1. Define a recursive helper with curr and index.
# 2. If index reaches the word length, return curr.isEnd.
# 3. For a normal character, return False if it is missing,
#    otherwise recursively explore the corresponding child.
# 4. For a wildcard '.', recursively explore every child
#    and return True if any branch successfully matches.
# 5. Return False only after all wildcard branches fail.
#
# Important Conditions:
#
# index == len(word) -> Return curr.isEnd
# Normal character   -> Explore one child
# Wildcard '.'       -> Explore all possible children
# Missing character  -> Return False
#
# Every recursive call consumes exactly one character.
#
# Time Complexity:
# AddWord         -> O(L)
# Normal Search   -> O(L)
# Wildcard Search -> O(L * 26^D) upper bound
#
# D = Number of wildcard characters
# 26 = Number of lowercase English letters
#
# Space Complexity:
# AddWord       -> O(L) additional space worst case
# Search        -> O(L) recursion stack
# Total Trie    -> O(N * M) worst case


# 3. DRY RUN
# ------------------------------------------------------------
# Input:
# ["WordDictionary","addWord","addWord","addWord",
#  "search","search","search","search"]
#
# [[],["bad"],["dad"],["mad"],
#  ["pad"],["bad"],[".ad"],["b.."]]
#
# After inserting "bad", "dad" and "mad":
#
#                  Root
#                /  |  \
#               b   d   m
#               |   |   |
#               a   a   a
#               |   |   |
#               d   d   d
#               *   *   *
#
# * represents isEnd = True
#
# ------------------------------------------------------------
# Example 1: search("pad")
#
# dfs(root, 0)
#     ch = 'p'
#     'p' is missing from root.children
#     return False
#
# Output: False
#
# ------------------------------------------------------------
# Example 2: search("bad")
#
# dfs(root, 0)
#     ch = 'b'
#     dfs(b, 1)
#         ch = 'a'
#         dfs(a, 2)
#             ch = 'd'
#             dfs(d, 3)
#                 index == len(word)
#                 return curr.isEnd -> True
#
# Output: True
#
# ------------------------------------------------------------
# Example 3: search(".ad")
#
# dfs(root, 0)
#     ch = '.'
#
#     Try child 'b':
#         dfs(b, 1)
#             ch = 'a'
#             dfs(a, 2)
#                 ch = 'd'
#                 dfs(d, 3)
#                     return curr.isEnd -> True
#
#     First branch succeeds.
#     Remaining branches are skipped.
#
# Output: True
#
# ------------------------------------------------------------
# Example 4: search("b..")
#
# dfs(root, 0)
#     ch = 'b'
#     dfs(b, 1)
#         ch = '.'
#         Try child 'a':
#             dfs(a, 2)
#                 ch = '.'
#                 Try child 'd':
#                     dfs(d, 3)
#                         return curr.isEnd -> True
#
# Output: True
#
# Final Output:
# [null,null,null,null,false,true,true,true]
#
# ------------------------------------------------------------
# Example 5: First wildcard branch fails
#
# Stored Words = ["bad", "bat", "car"]
# Search = ".ar"
#
#                  Root
#                 /    \
#                b      c
#                |      |
#                a      a
#               / \     |
#              d   t    r
#              *   *    *
#
# dfs(root, 0)
#     ch = '.'
#
#     Try child 'b':
#         dfs(b, 1)
#             ch = 'a'
#             dfs(a, 2)
#                 ch = 'r'
#                 'r' missing -> False
#
#     Try child 'c':
#         dfs(c, 1)
#             ch = 'a'
#             dfs(a, 2)
#                 ch = 'r'
#                 dfs(r, 3)
#                     return curr.isEnd -> True
#
# Current Node | Index | Character | Action
# -------------|-------|-----------|-----------------
# Root         |   0   |     .     | Explore children
# b            |   1   |     a     | Move to a
# a (from b)   |   2   |     r     | Missing -> False
# c            |   1   |     a     | Move to a
# a (from c)   |   2   |     r     | Move to r
# r            |   3   |    End    | Return True
#
# Output: True


# 4. EDGE CASES
# ------------------------------------------------------------
# Assume stored words = ["bad", "dad", "mad"]
#
# Exact Match:
# search("bad") -> True
#
# Missing Character:
# search("pad") -> False
#
# Wildcard at Beginning:
# search(".ad") -> True
#
# Wildcard in Middle:
# search("b.d") -> True
#
# Wildcard at End:
# search("ba.") -> True
#
# Multiple Wildcards:
# search("b..") -> True
#
# Prefix Exists but Complete Word Does Not:
# search("ba") -> False
#
# Incorrect Word Length:
# search("..") -> False
# search("bad.") -> False
#
# No Matching Wildcard Branch:
# search(".az") -> False
#
# Empty Dictionary:
# search("a") -> False


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Dictionary word storage -> Trie.
# - Multiple possible matching paths -> DFS.
# - Normal character -> Explore exactly one child.
# - Wildcard character -> Explore all possible children.
# - A dot represents exactly one character.
# - Increment index for both normal and wildcard characters.
# - Return True immediately when any branch succeeds.
# - Return False only after every wildcard branch fails.
# - Check isEnd only after consuming the entire search word.
# - Missing normal characters always return False.
#
# Important Python Concepts:
#
# curr.children.keys()   -> Characters
# curr.children.values() -> TrieNode objects
# curr.children.items()  -> Character and TrieNode pairs
#
# dfs(curr, index):
# curr  -> Current position in the Trie.
# index -> Current position in the search word.
#
# No nonlocal required because word is only being read.
#
# Pattern Connection:
# LC 208 -> Trie insertion and exact searching.
# LC 211 -> Trie insertion and wildcard searching.
# LC 98  -> All branches must succeed (AND logic).
# LC 211 -> Any branch can succeed (OR logic).
#
# Memory Trick:
# Normal Character -> ONE path.
# Wildcard         -> MULTIPLE paths.
# End of Word      -> Check isEnd.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()

            curr = curr.children[ch]

        curr.isEnd = True

    def search(self, word: str) -> bool:

        def dfs(curr, index):
            if index == len(word):
                return curr.isEnd

            ch = word[index]

            # Explore every possible child for a wildcard
            if ch == ".":
                for child in curr.children.values():
                    if dfs(child, index + 1):
                        return True

                return False

            if ch not in curr.children:
                return False

            return dfs(curr.children[ch], index + 1)

        return dfs(self.root, 0)