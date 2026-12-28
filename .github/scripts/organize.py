"""
.github/scripts/organize.py

Automatically organize LeetCode solutions into 22 DSA patterns.

CLASSIFICATION PRIORITY
-----------------------
1. Preferred study-plan mappings.
2. Explicit problem slug overrides.
3. LeetCode topic tags from the problem README.
4. LeetCode topic tags from the repository README.
5. Previously cached LeetCode topic tags.
6. Automatic LeetCode GraphQL topic lookup.
7. Problem title and solution-code heuristics.
8. Existing category when no better classification is available.
9. 99-Uncategorized as the final fallback.

AUTOMATIC CLASSIFICATION
------------------------
New LeetCode problems do not normally require manual ID mappings.

This script attempts to retrieve official problem topic tags from
LeetCode and maps those tags to the corresponding DSA pattern.

Static mappings are retained for the study roadmap because LeetCode
problems frequently belong to multiple topics.

For example:
- Min Stack belongs to both Stack and Design.
- Daily Temperatures belongs to Array and Monotonic Stack.
- Koko Eating Bananas belongs to Array and Binary Search.

The preferred mappings ensure that these problems are placed in
the pattern under which they were studied.

IMPORTANT
---------
- LeetCode GraphQL access is best-effort and may be rate-limited.
- Automatic classification cannot guarantee the intended study
  pattern for every multi-topic problem.
- Existing solutions and revision notes are preserved.
- Existing uncategorized problems are automatically reconsidered.
- Existing legacy categories are migrated to the new structure.
- Conflicting files are preserved instead of silently overwritten.
- Root README links are updated when folders move.
- Topic metadata is cached to reduce repeated network requests.
- Compatible with the existing GitHub Actions staging workflow.
- No external Python packages are required.
- This replacement has not been executed against the live repository.

OPTIONAL ENVIRONMENT VARIABLES
------------------------------
LEETCODE_FETCH_TAGS=true
LEETCODE_MAX_REQUESTS=30
LEETCODE_REQUEST_DELAY=0.5
LEETCODE_TIMEOUT=8
LEETCODE_REFRESH_TAGS=false

Set LEETCODE_MAX_REQUESTS=0 to allow unlimited lookups per run.
"""

import html
import json
import os
import posixpath
import re
import subprocess
import sys
import time

from collections import Counter, defaultdict
from pathlib import PurePosixPath
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen


# ============================================================
# 1. CONFIGURATION
# ============================================================

REPOSITORY = os.environ.get(
    "GITHUB_REPOSITORY",
    "prudhvisai26/Leetcode_problems",
)

UNKNOWN = "99-Uncategorized"

CACHE_PATH = ".github/leetcode-topic-cache.json"

FETCH_TAGS = os.environ.get(
    "LEETCODE_FETCH_TAGS", "true"
).lower() in {"1", "true", "yes"}

REFRESH_TAGS = os.environ.get(
    "LEETCODE_REFRESH_TAGS", "false"
).lower() in {"1", "true", "yes"}

MAX_REQUESTS = int(
    os.environ.get("LEETCODE_MAX_REQUESTS", "30")
)

REQUEST_DELAY = float(
    os.environ.get("LEETCODE_REQUEST_DELAY", "0.5")
)

REQUEST_TIMEOUT = float(
    os.environ.get("LEETCODE_TIMEOUT", "8")
)

LEETCODE_GRAPHQL = "https://leetcode.com/graphql"

SOLUTION_EXTENSIONS = {
    ".py", ".java", ".cpp", ".cc", ".c", ".cs",
    ".js", ".ts", ".go", ".rs", ".sql", ".kt",
    ".swift", ".rb", ".php", ".scala", ".dart",
    ".r", ".sh", ".m", ".ex", ".exs", ".erl",
    ".lua", ".hs", ".clj", ".pl", ".vb",
}

PROBLEM_PATTERN = re.compile(r"^\d+-[A-Za-z0-9_.-]+$")

PLACEHOLDER_TEXT = "Revision notes coming soon."


# ============================================================
# 2. ALL 22 DSA PATTERNS
# ============================================================

PATTERNS = {
    1: "01-Sliding-Window",
    2: "02-Two-Pointers",
    3: "03-Fast-and-Slow-Pointers",
    4: "04-Merge-Intervals",
    5: "05-Arrays-and-Strings",
    6: "06-Linked-Lists",
    7: "07-Stack",
    8: "08-Binary-Search",
    9: "09-Queue-and-Deque",
    10: "10-Binary-Trees",
    11: "11-Binary-Search-Trees",
    12: "12-Tries",
    13: "13-Graphs-BFS-and-DFS",
    14: "14-Topological-Sort",
    15: "15-Union-Find",
    16: "16-Shortest-Path-and-MST",
    17: "17-Heap-and-Priority-Queue",
    18: "18-Backtracking",
    19: "19-Dynamic-Programming",
    20: "20-Greedy",
    21: "21-Intervals",
    22: "22-Design",
}

PATTERN_TITLES = {
    1: "Sliding Window",
    2: "Two Pointers",
    3: "Fast and Slow Pointers",
    4: "Merge Intervals",
    5: "Arrays and Strings",
    6: "Linked Lists",
    7: "Stack and Monotonic Stack",
    8: "Binary Search",
    9: "Queue and Monotonic Deque",
    10: "Binary Trees",
    11: "Binary Search Trees",
    12: "Tries",
    13: "Graphs, BFS and DFS",
    14: "Topological Sort",
    15: "Union Find",
    16: "Shortest Path and Minimum Spanning Tree",
    17: "Heap and Priority Queue",
    18: "Backtracking",
    19: "Dynamic Programming",
    20: "Greedy",
    21: "Intervals",
    22: "Design",
}


# ============================================================
# 3. PREFERRED STUDY-PLAN MAPPINGS
# ============================================================
#
# These mappings cover the existing organizer's problems,
# completed patterns, planned roadmap and advanced revision.
#
# Each problem belongs to one preferred category.
#
# Pattern 04 preserves previously completed interval problems.
# Pattern 21 contains additional interval and scheduling work.
#
# LC 394 is retained under Arrays and Strings because it was
# completed under String Manipulation and Parsing.
#
# LC 380 is assigned to Design for the current roadmap.
#
# LeetHub occasionally uses internal problem IDs instead of
# the displayed LeetCode number. Slug overrides below handle
# known cases and protect the roadmap from ID mismatches.


PREFERRED_IDS = {

    # --------------------------------------------------------
    # PATTERN 01 - SLIDING WINDOW
    # --------------------------------------------------------

    1: {
        3,      # Longest Substring Without Repeating Characters
        76,     # Minimum Window Substring
        209,    # Minimum Size Subarray Sum
        424,    # Longest Repeating Character Replacement
        643,    # Maximum Average Subarray I
        1004,   # Max Consecutive Ones III
    },

    # --------------------------------------------------------
    # PATTERN 02 - TWO POINTERS
    # --------------------------------------------------------

    2: {
        11,     # Container With Most Water
        15,     # 3Sum
        42,     # Trapping Rain Water
        75,     # Sort Colors
        125,    # Valid Palindrome
        167,    # Two Sum II
    },

    # --------------------------------------------------------
    # PATTERN 03 - FAST AND SLOW POINTERS
    # --------------------------------------------------------

    3: {
        141,    # Linked List Cycle
        142,    # Linked List Cycle II
        143,    # Reorder List
        287,    # Find the Duplicate Number
        457,    # Circular Array Loop
    },

    # --------------------------------------------------------
    # PATTERN 04 - MERGE INTERVALS
    # --------------------------------------------------------

    4: {
        56,     # Merge Intervals
        57,     # Insert Interval
        252,    # Meeting Rooms
        435,    # Non-overlapping Intervals
        986,    # Interval List Intersections
    },

    # --------------------------------------------------------
    # PATTERN 05 - ARRAYS AND STRINGS
    # --------------------------------------------------------

    5: {
        36,     # Valid Sudoku
        48,     # Rotate Image
        49,     # Group Anagrams
        53,     # Maximum Subarray
        54,     # Spiral Matrix
        128,    # Longest Consecutive Sequence
        152,    # Maximum Product Subarray
        238,    # Product of Array Except Self
        394,    # Decode String
        525,    # Contiguous Array
        560,    # Subarray Sum Equals K
        974,    # Subarray Sums Divisible by K
        1094,   # Car Pooling
    },

    # --------------------------------------------------------
    # PATTERN 06 - LINKED LISTS
    # --------------------------------------------------------

    6: {
        19,     # Remove Nth Node From End of List
        92,     # Reverse Linked List II
    },

    # --------------------------------------------------------
    # PATTERN 07 - STACK AND MONOTONIC STACK
    # --------------------------------------------------------

    7: {
        150,    # Evaluate Reverse Polish Notation
        155,    # Min Stack
        739,    # Daily Temperatures
        503,    # Next Greater Element II
        901,    # Online Stock Span
        962,    # Maximum Width Ramp

        # Advanced revision
        84,     # Largest Rectangle in Histogram
        907,    # Sum of Subarray Minimums
        2104,   # Sum of Subarray Ranges
        402,    # Remove K Digits
        735,    # Asteroid Collision

        # Additional stack variations
        20,     # Valid Parentheses
        85,     # Maximal Rectangle
        496,    # Next Greater Element I
        1047,   # Remove All Adjacent Duplicates In String
        1209,   # Remove All Adjacent Duplicates in String II
        1475,   # Final Prices With a Special Discount
        1793,   # Maximum Score of a Good Subarray
        3561,   # Retained from existing organizer
    },

    # --------------------------------------------------------
    # PATTERN 08 - BINARY SEARCH
    # --------------------------------------------------------

    8: {
        34,     # First and Last Position
        33,     # Search in Rotated Sorted Array
        153,    # Find Minimum in Rotated Sorted Array
        74,     # Search a 2D Matrix
        875,    # Koko Eating Bananas
        1011,   # Capacity To Ship Packages Within D Days
        1482,   # Minimum Number of Days to Make m Bouquets

        # Advanced revision
        162,    # Find Peak Element
        1283,   # Smallest Divisor Given a Threshold
        1552,   # Magnetic Force Between Two Balls

        # Additional binary search variations
        4,      # Median of Two Sorted Arrays
        81,     # Search in Rotated Sorted Array II
        154,    # Find Minimum in Rotated Sorted Array II
        240,    # Search a 2D Matrix II
        410,    # Split Array Largest Sum
        540,    # Single Element in a Sorted Array
        1201,   # Retained from existing organizer
        2226,   # Maximum Candies Allocated to K Children
    },

    # --------------------------------------------------------
    # PATTERN 09 - QUEUE AND MONOTONIC DEQUE
    # --------------------------------------------------------

    9: {
        622,    # Design Circular Queue
        649,    # Dota2 Senate
        1438,   # Longest Continuous Subarray
        239,    # Sliding Window Maximum

        # Advanced revision
        1696,   # Jump Game VI
        641,    # Design Circular Deque
        862,    # Shortest Subarray with Sum at Least K
    },

    # --------------------------------------------------------
    # PATTERN 10 - BINARY TREES
    # --------------------------------------------------------

    10: {
        102,    # Binary Tree Level Order Traversal
        199,    # Binary Tree Right Side View
        236,    # Lowest Common Ancestor of a Binary Tree
        124,    # Binary Tree Maximum Path Sum

        # Advanced revision
        103,    # Binary Tree Zigzag Level Order Traversal
        105,    # Construct Binary Tree from Preorder/Inorder
        437,    # Path Sum III
    },

    # --------------------------------------------------------
    # PATTERN 11 - BINARY SEARCH TREES
    # --------------------------------------------------------

    11: {
        98,     # Validate Binary Search Tree
        230,    # Kth Smallest Element in a BST
        450,    # Delete Node in a BST
    },

    # --------------------------------------------------------
    # PATTERN 12 - TRIES
    # --------------------------------------------------------

    12: {
        208,    # Implement Trie
        211,    # Design Add and Search Words Data Structure
        212,    # Word Search II
    },

    # --------------------------------------------------------
    # PATTERN 13 - GRAPHS, BFS AND DFS
    # --------------------------------------------------------

    13: {
        200,    # Number of Islands
        994,    # Rotting Oranges
        133,    # Clone Graph

        # Advanced revision
        695,    # Max Area of Island
        130,    # Surrounded Regions
        417,    # Pacific Atlantic Water Flow
        1020,   # Number of Enclaves
        542,    # 01 Matrix
        1162,   # As Far from Land as Possible
        547,    # Number of Provinces
        785,    # Is Graph Bipartite?
        1091,   # Shortest Path in Binary Matrix
        733,    # Flood Fill
        2097,   # Valid Arrangement of Pairs
    },

    # --------------------------------------------------------
    # PATTERN 14 - TOPOLOGICAL SORT
    # --------------------------------------------------------

    14: {
        207,    # Course Schedule
        210,    # Course Schedule II
        802,    # Find Eventual Safe States
        310,    # Minimum Height Trees
        269,    # Alien Dictionary
        1462,   # Course Schedule IV
    },

    # --------------------------------------------------------
    # PATTERN 15 - UNION FIND
    # --------------------------------------------------------

    15: {
        684,    # Redundant Connection
        721,    # Accounts Merge
        1319,   # Number of Operations to Make Network Connected
        990,    # Satisfiability of Equality Equations
    },

    # --------------------------------------------------------
    # PATTERN 16 - SHORTEST PATH AND MST
    # --------------------------------------------------------

    16: {
        743,    # Network Delay Time
        1584,   # Min Cost to Connect All Points

        # Advanced revision
        1631,   # Path With Minimum Effort
        787,    # Cheapest Flights Within K Stops
        1514,   # Path with Maximum Probability
        778,    # Swim in Rising Water
    },

    # --------------------------------------------------------
    # PATTERN 17 - HEAP AND PRIORITY QUEUE
    # --------------------------------------------------------

    17: {
        215,    # Kth Largest Element in an Array
        347,    # Top K Frequent Elements
        295,    # Find Median from Data Stream

        # Advanced revision
        973,    # K Closest Points to Origin
        621,    # Task Scheduler
        23,     # Merge k Sorted Lists
    },

    # --------------------------------------------------------
    # PATTERN 18 - BACKTRACKING
    # --------------------------------------------------------

    18: {
        78,     # Subsets
        39,     # Combination Sum
        46,     # Permutations

        # Advanced revision
        90,     # Subsets II
        40,     # Combination Sum II
        79,     # Word Search
        51,     # N-Queens
        131,    # Palindrome Partitioning
    },

    # --------------------------------------------------------
    # PATTERN 19 - DYNAMIC PROGRAMMING
    # --------------------------------------------------------

    19: {
        198,    # House Robber
        213,    # House Robber II
        322,    # Coin Change
        416,    # Partition Equal Subset Sum
        62,     # Unique Paths
        300,    # Longest Increasing Subsequence
        1143,   # Longest Common Subsequence

        # Advanced revision
        91,     # Decode Ways
        139,    # Word Break
        518,    # Coin Change II
        64,     # Minimum Path Sum
        72,     # Edit Distance
    },

    # --------------------------------------------------------
    # PATTERN 20 - GREEDY
    # --------------------------------------------------------

    20: {
        55,     # Jump Game
        45,     # Jump Game II
        134,    # Gas Station
        763,    # Partition Labels
    },

    # --------------------------------------------------------
    # PATTERN 21 - INTERVALS AND SCHEDULING
    # --------------------------------------------------------

    21: {
        452,    # Minimum Number of Arrows to Burst Balloons
        253,    # Meeting Rooms II
        1851,   # Minimum Interval to Include Each Query
        1288,   # Remove Covered Intervals
        2406,   # Divide Intervals Into Minimum Number of Groups
    },

    # --------------------------------------------------------
    # PATTERN 22 - DESIGN
    # --------------------------------------------------------

    22: {
        146,    # LRU Cache
        380,    # Insert Delete GetRandom O(1)
        981,    # Time Based Key-Value Store
        355,    # Design Twitter
        460,    # LFU Cache
        1472,   # Design Browser History
    },
}


# ============================================================
# 4. PROBLEM SLUG OVERRIDES
# ============================================================
#
# Some LeetHub versions use internal LeetCode IDs.
# Slug matching makes classification independent of those IDs.
#
# Add an entry here only when you want a specific problem
# to override automatic topic selection.


SLUG_OVERRIDES = {

    # Sliding Window
    "longest-substring-without-repeating-characters": 1,
    "minimum-window-substring": 1,
    "minimum-size-subarray-sum": 1,
    "longest-repeating-character-replacement": 1,
    "maximum-average-subarray-i": 1,
    "max-consecutive-ones-iii": 1,

    # Two Pointers
    "container-with-most-water": 2,
    "3sum": 2,
    "trapping-rain-water": 2,
    "sort-colors": 2,
    "valid-palindrome": 2,
    "two-sum-ii-input-array-is-sorted": 2,

    # Fast and Slow Pointers
    "linked-list-cycle": 3,
    "linked-list-cycle-ii": 3,
    "reorder-list": 3,
    "find-the-duplicate-number": 3,
    "circular-array-loop": 3,

    # Merge Intervals
    "merge-intervals": 4,
    "insert-interval": 4,
    "meeting-rooms": 4,
    "non-overlapping-intervals": 4,
    "interval-list-intersections": 4,

    # Arrays and Strings
    "valid-sudoku": 5,
    "rotate-image": 5,
    "group-anagrams": 5,
    "maximum-subarray": 5,
    "spiral-matrix": 5,
    "longest-consecutive-sequence": 5,
    "maximum-product-subarray": 5,
    "product-of-array-except-self": 5,
    "decode-string": 5,
    "contiguous-array": 5,
    "subarray-sum-equals-k": 5,
    "subarray-sums-divisible-by-k": 5,
    "car-pooling": 5,

    # Linked Lists
    "remove-nth-node-from-end-of-list": 6,
    "reverse-linked-list-ii": 6,

    # Stack
    "evaluate-reverse-polish-notation": 7,
    "min-stack": 7,
    "daily-temperatures": 7,
    "next-greater-element-ii": 7,
    "online-stock-span": 7,
    "maximum-width-ramp": 7,
    "largest-rectangle-in-histogram": 7,
    "sum-of-subarray-minimums": 7,
    "sum-of-subarray-ranges": 7,
    "remove-k-digits": 7,
    "asteroid-collision": 7,
    "valid-parentheses": 7,
    "maximal-rectangle": 7,
    "next-greater-element-i": 7,
    "remove-all-adjacent-duplicates-in-string": 7,
    "remove-all-adjacent-duplicates-in-string-ii": 7,
    "final-prices-with-a-special-discount-in-a-shop": 7,
    "maximum-score-of-a-good-subarray": 7,
    "resulting-string-after-adjacent-removals": 7,

    # Binary Search
    "find-first-and-last-position-of-element-in-sorted-array": 8,
    "search-in-rotated-sorted-array": 8,
    "find-minimum-in-rotated-sorted-array": 8,
    "search-a-2d-matrix": 8,
    "koko-eating-bananas": 8,
    "capacity-to-ship-packages-within-d-days": 8,
    "minimum-number-of-days-to-make-m-bouquets": 8,
    "find-peak-element": 8,
    "find-the-smallest-divisor-given-a-threshold": 8,
    "magnetic-force-between-two-balls": 8,
    "median-of-two-sorted-arrays": 8,
    "search-in-rotated-sorted-array-ii": 8,
    "find-minimum-in-rotated-sorted-array-ii": 8,
    "search-a-2d-matrix-ii": 8,
    "split-array-largest-sum": 8,
    "single-element-in-a-sorted-array": 8,
    "maximum-candies-allocated-to-k-children": 8,
    "ugly-number-iii": 8,

    # Queue and Deque
    "design-circular-queue": 9,
    "design-circular-deque": 9,
    "dota2-senate": 9,
    "longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit": 9,
    "sliding-window-maximum": 9,
    "jump-game-vi": 9,
    "shortest-subarray-with-sum-at-least-k": 9,

    # Binary Trees
    "binary-tree-level-order-traversal": 10,
    "binary-tree-right-side-view": 10,
    "lowest-common-ancestor-of-a-binary-tree": 10,
    "binary-tree-maximum-path-sum": 10,
    "binary-tree-zigzag-level-order-traversal": 10,
    "construct-binary-tree-from-preorder-and-inorder-traversal": 10,
    "path-sum-iii": 10,

    # Binary Search Trees
    "validate-binary-search-tree": 11,
    "kth-smallest-element-in-a-bst": 11,
    "delete-node-in-a-bst": 11,

    # Tries
    "implement-trie-prefix-tree": 12,
    "design-add-and-search-words-data-structure": 12,
    "word-search-ii": 12,

    # Graphs
    "number-of-islands": 13,
    "rotting-oranges": 13,
    "clone-graph": 13,
    "max-area-of-island": 13,
    "surrounded-regions": 13,
    "pacific-atlantic-water-flow": 13,
    "number-of-enclaves": 13,
    "01-matrix": 13,
    "as-far-from-land-as-possible": 13,
    "number-of-provinces": 13,
    "is-graph-bipartite": 13,
    "shortest-path-in-binary-matrix": 13,
    "flood-fill": 13,
    "valid-arrangement-of-pairs": 13,

    # Topological Sort
    "course-schedule": 14,
    "course-schedule-ii": 14,
    "find-eventual-safe-states": 14,
    "minimum-height-trees": 14,
    "alien-dictionary": 14,
    "course-schedule-iv": 14,

    # Union Find
    "redundant-connection": 15,
    "accounts-merge": 15,
    "number-of-operations-to-make-network-connected": 15,
    "satisfiability-of-equality-equations": 15,

    # Shortest Path and MST
    "network-delay-time": 16,
    "min-cost-to-connect-all-points": 16,
    "path-with-minimum-effort": 16,
    "cheapest-flights-within-k-stops": 16,
    "path-with-maximum-probability": 16,
    "swim-in-rising-water": 16,

    # Heap
    "kth-largest-element-in-an-array": 17,
    "top-k-frequent-elements": 17,
    "find-median-from-data-stream": 17,
    "k-closest-points-to-origin": 17,
    "task-scheduler": 17,
    "merge-k-sorted-lists": 17,

    # Backtracking
    "subsets": 18,
    "subsets-ii": 18,
    "combination-sum": 18,
    "combination-sum-ii": 18,
    "permutations": 18,
    "word-search": 18,
    "n-queens": 18,
    "palindrome-partitioning": 18,

    # Dynamic Programming
    "house-robber": 19,
    "house-robber-ii": 19,
    "coin-change": 19,
    "partition-equal-subset-sum": 19,
    "unique-paths": 19,
    "longest-increasing-subsequence": 19,
    "longest-common-subsequence": 19,
    "decode-ways": 19,
    "word-break": 19,
    "coin-change-ii": 19,
    "minimum-path-sum": 19,
    "edit-distance": 19,

    # Greedy
    "jump-game": 20,
    "jump-game-ii": 20,
    "gas-station": 20,
    "partition-labels": 20,

    # Intervals
    "minimum-number-of-arrows-to-burst-balloons": 21,
    "meeting-rooms-ii": 21,
    "minimum-interval-to-include-each-query": 21,
    "remove-covered-intervals": 21,
    "divide-intervals-into-minimum-number-of-groups": 21,

    # Design
    "lru-cache": 22,
    "lfu-cache": 22,
    "insert-delete-getrandom-o1": 22,
    "time-based-key-value-store": 22,
    "design-twitter": 22,
    "design-browser-history": 22,
}


# ============================================================
# 5. LEGACY FOLDER MIGRATION
# ============================================================
#
# These are the categories from the previous organizer.
# Existing problems are rescanned and assigned to the new
# category structure.
#
# Legacy revision notes are preserved.


LEGACY_FOLDERS = {
    "01-Sliding-Window": 1,
    "02-Two-Pointers": 2,
    "03-Fast-and-Slow-Pointers": 3,
    "04-Merge-Intervals": 4,
    "05-Arrays-and-Strings": 5,
    "06-Linked-Lists": 6,
    "07-Stacks-and-Queues": 7,
    "07-Stacks": 7,
    "07-Stack-and-Monotonic-Stack": 7,
    "08-Binary-Search": 8,
    "09-Trees-and-Tries": 10,
    "09-Queue-and-Monotonic-Deque": 9,
    "09-Queues-and-Deques": 9,
    "10-Graphs": 13,
    "11-Heaps-and-Priority-Queues": 17,
    "12-Recursion-and-Backtracking": 18,
    "13-Dynamic-Programming": 19,
    "14-Greedy-and-Sweep-Line": 20,
    "15-Data-Structure-Design": 22,
}

CURRENT_FOLDERS = {
    folder: number
    for number, folder in PATTERNS.items()
}

ALL_TOPIC_FOLDERS = (
    set(CURRENT_FOLDERS)
    | set(LEGACY_FOLDERS)
    | {UNKNOWN}
)


# ============================================================
# 6. REVISION NOTES AND README MAPPINGS
# ============================================================

NOTE_NAMES = {

    1: [
        "SlidingWindow.md",
        "Sliding-Window.md",
    ],

    2: [
        "Two-Pointers.md",
        "TwoPointers.md",
    ],

    3: [
        "Fast-and-Slow-Pointers.md",
        "Fast-Slow-Pointers.md",
    ],

    4: [
        "Merge-Intervals.md",
        "MergeIntervals.md",
    ],

    5: [
        "Arrays-and-Strings.md",
        "Arrays-Strings.md",
    ],

    6: [
        "Linked-Lists.md",
        "Linked-List.md",
    ],

    7: [
        "Stack.md",
        "Stacks.md",
        "Stacks-and-Queues.md",
        "Stack-and-Monotonic-Stack.md",
        "Monotonic-Stack.md",
    ],

    8: [
        "Binary-Search.md",
        "BinarySearch.md",
    ],

    9: [
        "Queue.md",
        "Queues.md",
        "Queue-and-Deque.md",
        "Queue-and-Monotonic-Deque.md",
    ],

    10: [
        "Binary-Trees.md",
        "Binary-Tree.md",
        "Trees.md",
        "Trees-and-Tries.md",
    ],

    11: [
        "Binary-Search-Trees.md",
        "BST.md",
    ],

    12: [
        "Tries.md",
        "Trie.md",
    ],

    13: [
        "Graphs.md",
        "Graph.md",
        "Graphs-BFS-and-DFS.md",
    ],

    14: [
        "Topological-Sort.md",
        "TopologicalSort.md",
    ],

    15: [
        "Union-Find.md",
        "UnionFind.md",
        "DSU.md",
    ],

    16: [
        "Shortest-Path-and-MST.md",
        "Shortest-Path.md",
        "MST.md",
    ],

    17: [
        "Heaps.md",
        "Heap.md",
        "Heap-and-Priority-Queue.md",
        "Heaps-and-Priority-Queues.md",
    ],

    18: [
        "Backtracking.md",
        "Recursion-and-Backtracking.md",
    ],

    19: [
        "Dynamic-Programming.md",
        "DP.md",
    ],

    20: [
        "Greedy.md",
        "Greedy-and-Sweep-Line.md",
    ],

    21: [
        "Intervals.md",
        "Intervals-and-Scheduling.md",
    ],

    22: [
        "Design.md",
        "Data-Structures-and-Misc.md",
        "Data-Structure-Design.md",
    ],
}


# ============================================================
# 7. AUTOMATIC LEETCODE TOPIC CLASSIFICATION
# ============================================================
#
# Rules are evaluated in priority order.
#
# Specialized topics are checked before broad topics.
#
# For example:
#
# Array + Binary Search       -> Binary Search
# Array + Monotonic Stack     -> Stack
# Tree + Binary Search Tree   -> Binary Search Trees
# Graph + Topological Sort    -> Topological Sort
# Graph + Union Find          -> Union Find
# Graph + Shortest Path       -> Shortest Path and MST
# Array + Dynamic Programming -> Dynamic Programming
#
# A new problem does not need to be added to PREFERRED_IDS
# when its topic metadata can be recognized.


TOPIC_RULES = [

    # Specialized graph algorithms
    (14, {
        "topological sort",
    }),

    (16, {
        "shortest path",
        "minimum spanning tree",
        "dijkstra",
        "bellman ford",
        "floyd warshall",
        "prim",
        "kruskal",
    }),

    (15, {
        "union find",
        "disjoint set union",
        "disjoint set",
    }),

    # Specialized tree structures
    (11, {
        "binary search tree",
        "bst",
    }),

    (12, {
        "trie",
        "prefix tree",
    }),

    (10, {
        "binary tree",
        "tree",
        "n ary tree",
    }),

    # Specialized stack and queue topics
    (9, {
        "monotonic queue",
        "monotonic deque",
        "deque",
    }),

    (7, {
        "monotonic stack",
    }),

    # Array traversal patterns
    (1, {
        "sliding window",
    }),

    (3, {
        "fast and slow pointers",
        "floyd cycle detection",
        "cycle detection",
    }),

    (4, {
        "merge intervals",
    }),

    (21, {
        "interval",
        "intervals",
        "line sweep",
        "sweep line",
    }),

    # Data structures and algorithms
    (8, {
        "binary search",
    }),

    (6, {
        "linked list",
        "doubly linked list",
    }),

    (18, {
        "backtracking",
    }),

    (17, {
        "heap",
        "priority queue",
        "heap priority queue",
        "quickselect",
    }),

    (7, {
        "stack",
    }),

    (9, {
        "queue",
    }),

    (13, {
        "graph",
        "graph theory",
        "eulerian circuit",
        "strongly connected component",
        "biconnected component",
        "breadth first search",
        "depth first search",
        "bfs",
        "dfs",
    }),

    (22, {
        "design",
        "iterator",
        "data stream",
        "concurrency",
    }),

    (19, {
        "dynamic programming",
        "memoization",
        "knapsack",
        "dp",
    }),

    (20, {
        "greedy",
    }),

    (2, {
        "two pointers",
    }),

    (18, {
        "recursion",
    }),
]


# Generic topics are evaluated after specialized topics
# and title/code heuristics.

GENERIC_TOPICS = {
    "array",
    "string",
    "hash table",
    "hash map",
    "hash function",
    "rolling hash",
    "matrix",
    "prefix sum",
    "sorting",
    "counting",
    "counting sort",
    "bucket sort",
    "radix sort",
    "simulation",
    "enumeration",
    "bit manipulation",
    "math",
    "number theory",
    "geometry",
    "combinatorics",
    "divide and conquer",
    "merge sort",
    "string matching",
    "randomized",
    "probability and statistics",
}


# ============================================================
# 8. TITLE-BASED AUTOMATIC CLASSIFICATION
# ============================================================
#
# Used when topic metadata is missing or too generic.


TITLE_RULES = [

    (3, (
        r"linked-list-cycle",
        r"middle-of-the-linked-list",
        r"happy-number",
        r"find-the-duplicate-number",
        r"circular-array-loop",
    )),

    (4, (
        r"merge-intervals",
        r"insert-interval",
        r"interval-list-intersections",
    )),

    (21, (
        r"interval",
        r"meeting-rooms",
        r"calendar",
        r"burst-balloons",
        r"minimum-number-of-arrows",
    )),

    (14, (
        r"course-schedule",
        r"topological",
        r"alien-dictionary",
        r"prerequisite",
        r"eventual-safe-states",
    )),

    (16, (
        r"shortest-path",
        r"minimum-spanning-tree",
        r"network-delay",
        r"cheapest-flights",
        r"minimum-effort",
        r"minimum-cost-to-connect",
        r"min-cost-to-connect",
        r"maximum-probability",
        r"dijkstra",
    )),

    (15, (
        r"union-find",
        r"disjoint-set",
        r"redundant-connection",
        r"accounts-merge",
        r"connected-components",
        r"satisfiability-of-equality",
    )),

    (11, (
        r"binary-search-tree",
        r"(?:^|-)bst(?:-|$)",
    )),

    (12, (
        r"(?:^|-)trie(?:-|$)",
        r"prefix-tree",
        r"search-words-data-structure",
    )),

    (10, (
        r"binary-tree",
        r"n-ary-tree",
        r"tree-traversal",
        r"lowest-common-ancestor",
        r"root-to-leaf",
        r"tree-level-order",
    )),

    (9, (
        r"circular-queue",
        r"circular-deque",
        r"monotonic-queue",
        r"sliding-window-maximum",
        r"sliding-window-minimum",
        r"dota2-senate",
        r"queue-using-stacks",
        r"deque",
    )),

    (7, (
        r"parentheses",
        r"next-greater",
        r"next-smaller",
        r"previous-greater",
        r"previous-smaller",
        r"monotonic-stack",
        r"min-stack",
        r"max-stack",
        r"stock-span",
        r"daily-temperatures",
        r"reverse-polish",
        r"asteroid-collision",
        r"largest-rectangle",
        r"subarray-minimums",
        r"subarray-ranges",
        r"maximum-width-ramp",
        r"remove-k-digits",
        r"adjacent-duplicates",
    )),

    (8, (
        r"binary-search",
        r"rotated-sorted-array",
        r"search-insert-position",
        r"search-a-2d-matrix",
        r"find-peak-element",
        r"first-and-last-position",
        r"smallest-divisor",
        r"ship-packages",
        r"koko-eating-bananas",
        r"make-m-bouquets",
        r"split-array-largest-sum",
        r"magnetic-force",
    )),

    (17, (
        r"kth-largest",
        r"kth-smallest",
        r"top-k-frequent",
        r"k-closest",
        r"merge-k-sorted",
        r"median-from-data-stream",
        r"priority-queue",
        r"(?:^|-)heap(?:-|$)",
    )),

    (6, (
        r"linked-list",
        r"list-node",
        r"reverse-nodes",
        r"merge-two-sorted-lists",
        r"remove-nth-node",
        r"copy-list-with-random-pointer",
    )),

    (18, (
        r"backtracking",
        r"permutations",
        r"combinations",
        r"combination-sum",
        r"(?:^|-)subsets(?:-|$)",
        r"n-queens",
        r"sudoku-solver",
        r"palindrome-partitioning",
        r"word-search",
    )),

    (13, (
        r"number-of-islands",
        r"max-area-of-island",
        r"flood-fill",
        r"rotting-oranges",
        r"clone-graph",
        r"bipartite",
        r"connected-graph",
        r"breadth-first",
        r"depth-first",
        r"water-flow",
        r"number-of-provinces",
        r"surrounded-regions",
    )),

    (19, (
        r"dynamic-programming",
        r"house-robber",
        r"coin-change",
        r"knapsack",
        r"longest-common-subsequence",
        r"longest-increasing-subsequence",
        r"edit-distance",
        r"unique-paths",
        r"minimum-path-sum",
        r"decode-ways",
        r"word-break",
        r"climbing-stairs",
        r"partition-equal-subset-sum",
    )),

    (22, (
        r"^design-",
        r"lru-cache",
        r"lfu-cache",
        r"getrandom",
        r"time-based-key-value",
        r"implement-rand",
    )),

    (20, (
        r"jump-game",
        r"gas-station",
        r"partition-labels",
        r"assign-cookies",
        r"lemonade-change",
    )),

    (1, (
        r"sliding-window",
        r"minimum-window",
        r"longest-substring",
        r"maximum-average-subarray",
    )),

    (2, (
        r"two-sum-ii",
        r"3sum",
        r"4sum",
        r"two-pointers",
        r"container-with-most-water",
        r"valid-palindrome",
    )),

    (5, (
        r"prefix-sum",
        r"subarray-sum",
        r"maximum-subarray",
        r"maximum-product-subarray",
        r"spiral-matrix",
        r"rotate-image",
        r"group-anagrams",
        r"valid-sudoku",
        r"product-of-array",
        r"decode-string",
        r"car-pooling",
    )),
]


# ============================================================
# 9. GIT UTILITIES
# ============================================================

def git(*args, data=None):
    return subprocess.check_output(
        ["git", *args],
        input=data,
    )


def git_text(*args):
    return git(*args).decode("utf-8").strip()


def read_git_files():
    files = {}

    for entry in git("ls-tree", "-rz", "HEAD").split(b"\0"):
        if not entry:
            continue

        metadata, raw_path = entry.split(b"\t", 1)
        mode, kind, sha = metadata.decode().split()
        path = raw_path.decode("utf-8")

        files[path] = (mode, sha)

    return files


def read_blob(sha):
    return git("cat-file", "blob", sha)


def make_blob(content):
    return git(
        "hash-object",
        "-w",
        "--stdin",
        data=content.encode("utf-8"),
    ).decode().strip()


FILES = read_git_files()
RESULT = FILES.copy()

TEXT_CACHE = {}


def read_text(path, entries=None):
    if entries is None:
        entries = FILES

    if path not in entries:
        return ""

    mode, sha = entries[path]

    if mode not in {"100644", "100755"}:
        return ""

    if sha not in TEXT_CACHE:
        TEXT_CACHE[sha] = read_blob(sha).decode(
            "utf-8",
            errors="replace",
        )

    return TEXT_CACHE[sha]


def write_text(path, content):
    mode = RESULT.get(path, ("100644", ""))[0]

    if mode not in {"100644", "100755"}:
        raise RuntimeError(
            f"Cannot replace non-regular file: {path}"
        )

    RESULT[path] = (mode, make_blob(content))


# ============================================================
# 10. VALIDATE PREFERRED PROBLEM MAPPINGS
# ============================================================

ID_TO_PATTERN = {}

for pattern_number, problem_ids in PREFERRED_IDS.items():
    if pattern_number not in PATTERNS:
        raise ValueError(
            f"Invalid pattern number: {pattern_number}"
        )

    for problem_id in problem_ids:
        if problem_id in ID_TO_PATTERN:
            raise ValueError(
                f"Duplicate mapping for problem {problem_id}: "
                f"{ID_TO_PATTERN[problem_id]} and {pattern_number}"
            )

        ID_TO_PATTERN[problem_id] = pattern_number


for slug, pattern_number in SLUG_OVERRIDES.items():
    if pattern_number not in PATTERNS:
        raise ValueError(
            f"Invalid slug mapping: {slug}"
        )


# ============================================================
# 11. TOPIC NORMALIZATION
# ============================================================

def normalize_topic(topic):
    topic = html.unescape(str(topic)).lower().strip()

    topic = re.sub(r"<[^>]+>", " ", topic)
    topic = re.sub(r"[^a-z0-9]+", " ", topic)

    return " ".join(topic.split())


def get_slug(problem_folder):
    return problem_folder.split("-", 1)[1].lower()


def get_problem_id(problem_folder):
    return int(problem_folder.split("-", 1)[0])


KNOWN_TOPICS = set(GENERIC_TOPICS)

for _, topic_names in TOPIC_RULES:
    KNOWN_TOPICS.update(topic_names)


# ============================================================
# 12. EXTRACT LEETHUB TAGS FROM ROOT README
# ============================================================
#
# Supports sections such as:
#
# ## Binary Search
# | [0875-koko-eating-bananas](...) |
#
# ## Monotonic Stack
# | [0739-daily-temperatures](...) |


ROOT_README = read_text("README.md")

ROOT_TAGS = defaultdict(set)


def extract_root_tags(content):
    current_topic = None

    for line in content.splitlines():
        heading = re.match(
            r"^\s*#{1,6}\s+(.+?)\s*$",
            line,
        )

        if heading:
            title = normalize_topic(heading.group(1))

            current_topic = (
                title if title in KNOWN_TOPICS else None
            )

            continue

        if current_topic is None:
            continue

        matches = re.findall(
            r"\[(\d+-[A-Za-z0-9_.-]+)\]",
            line,
        )

        for folder in matches:
            folder = folder.lower()

            ROOT_TAGS[folder].add(current_topic)
            ROOT_TAGS[get_slug(folder)].add(current_topic)

        urls = re.findall(
            r"leetcode\.com/problems/([a-z0-9-]+)",
            line,
            flags=re.IGNORECASE,
        )

        for slug in urls:
            ROOT_TAGS[slug.lower()].add(current_topic)


extract_root_tags(ROOT_README)


# ============================================================
# 13. EXTRACT TOPICS FROM INDIVIDUAL PROBLEM README FILES
# ============================================================

def extract_problem_tags(content):
    tags = set()

    if not content:
        return tags

    # LeetCode topic links in Markdown or HTML.
    for slug in re.findall(
        r"(?:leetcode\.com)?/(?:tag|topics?)/([a-z0-9-]+)",
        content,
        flags=re.IGNORECASE,
    ):
        topic = normalize_topic(slug)

        if topic in KNOWN_TOPICS:
            tags.add(topic)

    # Explicit topic lines.
    for match in re.finditer(
        r"^\s*(?:[-*]\s*)?"
        r"(?:\*\*)?(?:topics?|tags?|related topics)"
        r"(?:\*\*)?\s*:\s*(.+)$",
        content,
        flags=re.IGNORECASE | re.MULTILINE,
    ):
        values = re.split(r"[,|;]", match.group(1))

        for value in values:
            topic = normalize_topic(value)

            if topic in KNOWN_TOPICS:
                tags.add(topic)

    # HTML topic list items.
    for value in re.findall(
        r"<(?:li|span)[^>]*>\s*([^<>]+?)\s*</(?:li|span)>",
        content,
        flags=re.IGNORECASE,
    ):
        topic = normalize_topic(value)

        if topic in KNOWN_TOPICS:
            tags.add(topic)

    return tags


def extract_problem_slug(content, fallback):
    match = re.search(
        r"leetcode\.com/problems/([a-z0-9-]+)",
        content,
        flags=re.IGNORECASE,
    )

    if match:
        return match.group(1).lower()

    return fallback


# ============================================================
# 14. LEETCODE TOPIC CACHE
# ============================================================

def load_cache():
    if CACHE_PATH not in FILES:
        return {}

    try:
        cache = json.loads(read_text(CACHE_PATH))

        if isinstance(cache, dict):
            return cache

    except (json.JSONDecodeError, ValueError):
        print(
            "Warning: Existing topic cache is invalid. "
            "Preserving it and stopping."
        )

        sys.exit(1)

    raise ValueError("Invalid LeetCode topic cache structure.")


TOPIC_CACHE = load_cache()
CACHE_CHANGED = False

REQUEST_COUNT = 0
CONSECUTIVE_FAILURES = 0


def get_cached_metadata(slug):
    entry = TOPIC_CACHE.get(slug, {})

    if not isinstance(entry, dict):
        return set(), None

    raw_topics = entry.get("topics", [])

    if not isinstance(raw_topics, list):
        return set(), None

    topics = {
        normalize_topic(topic)
        for topic in raw_topics
        if isinstance(topic, str)
    }

    frontend_id = entry.get("frontend_id")

    if str(frontend_id).isdigit():
        frontend_id = int(frontend_id)
    else:
        frontend_id = None

    return topics, frontend_id


def save_cache():
    if not CACHE_CHANGED:
        return

    content = json.dumps(
        TOPIC_CACHE,
        indent=2,
        sort_keys=True,
        ensure_ascii=False,
    ) + "\n"

    write_text(CACHE_PATH, content)


# ============================================================
# 15. AUTOMATIC LEETCODE GRAPHQL LOOKUP
# ============================================================
#
# This provides dynamic classification for future submissions.
#
# The request only retrieves public problem metadata:
# - Frontend problem ID
# - Problem slug
# - Topic names
#
# No LeetCode cookies, account credentials, authentication
# tokens or submitted solution code are sent.


GRAPHQL_QUERY = """
query questionTopics($titleSlug: String!) {
    question(titleSlug: $titleSlug) {
        questionFrontendId
        titleSlug
        topicTags {
            name
            slug
        }
    }
}
"""


def fetch_leetcode_metadata(slug):
    global REQUEST_COUNT
    global CACHE_CHANGED
    global CONSECUTIVE_FAILURES

    cached_topics, cached_id = get_cached_metadata(slug)

    if cached_topics and not REFRESH_TAGS:
        return cached_topics, cached_id

    if not FETCH_TAGS:
        return cached_topics, cached_id

    if MAX_REQUESTS > 0 and REQUEST_COUNT >= MAX_REQUESTS:
        return cached_topics, cached_id

    # Avoid repeatedly requesting an unavailable endpoint.
    if CONSECUTIVE_FAILURES >= 3:
        return cached_topics, cached_id

    if not re.fullmatch(r"[a-z0-9-]+", slug):
        return cached_topics, cached_id

    if REQUEST_COUNT > 0:
        time.sleep(max(0, REQUEST_DELAY))

    REQUEST_COUNT += 1

    payload = {
        "query": GRAPHQL_QUERY,
        "operationName": "questionTopics",
        "variables": {
            "titleSlug": slug,
        },
    }

    request = Request(
        LEETCODE_GRAPHQL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "LeetCode-Topic-Organizer/2.0",
            "Referer": (
                f"https://leetcode.com/problems/{slug}/"
            ),
        },
        method="POST",
    )

    try:
        with urlopen(
            request,
            timeout=REQUEST_TIMEOUT,
        ) as response:
            raw = response.read(1_000_000)

        data = json.loads(raw.decode("utf-8"))

        question = (data.get("data") or {}).get("question")

        if not question:
            print(f"Topic metadata unavailable: {slug}")
            return cached_topics, cached_id

        returned_slug = question.get("titleSlug", "")

        if returned_slug and returned_slug != slug:
            print(f"Unexpected LeetCode slug for {slug}")
            return cached_topics, cached_id

        topics = {
            normalize_topic(tag.get("name") or tag.get("slug"))
            for tag in question.get("topicTags", [])
            if isinstance(tag, dict)
            and (tag.get("name") or tag.get("slug"))
        }

        topics.discard("")

        frontend_id = question.get("questionFrontendId")

        if str(frontend_id).isdigit():
            frontend_id = int(frontend_id)
        else:
            frontend_id = None

        if topics:
            new_entry = {
                "frontend_id": frontend_id,
                "topics": sorted(topics),
            }

            if TOPIC_CACHE.get(slug) != new_entry:
                TOPIC_CACHE[slug] = new_entry
                CACHE_CHANGED = True

            print(
                f"Fetched LeetCode topics for {slug}: "
                f"{', '.join(sorted(topics))}"
            )

        CONSECUTIVE_FAILURES = 0

        return topics or cached_topics, frontend_id or cached_id

    except Exception as exc:
        CONSECUTIVE_FAILURES += 1

        print(
            f"Warning: Could not fetch topics for {slug}: "
            f"{type(exc).__name__}: {exc}"
        )

        return cached_topics, cached_id


# ============================================================
# 16. CLASSIFICATION HELPERS
# ============================================================

def classify_by_topics(tags):
    normalized = {
        normalize_topic(tag)
        for tag in tags
    }

    for pattern_number, accepted_tags in TOPIC_RULES:
        if normalized.intersection(accepted_tags):
            return pattern_number

    return None


def classify_by_title(slug):
    for pattern_number, expressions in TITLE_RULES:
        for expression in expressions:
            if re.search(expression, slug):
                return pattern_number

    return None


def classify_by_code(content):
    """
    Best-effort classification using recognizable implementation
    patterns when problem metadata is unavailable.

    Only reads existing tracked solution text locally.
    """

    if not content:
        return None

    code = content.lower()

    # Union Find
    if (
        re.search(r"\b(parent|root)\s*=", code)
        and re.search(r"\bunion\s*\(", code)
        and re.search(r"\bfind\s*\(", code)
    ):
        return 15

    # Topological Sort
    if re.search(r"\b(in_?degree|indegrees?)\b", code):
        return 14

    # Shortest Path
    if re.search(
        r"\b(dijkstra|bellman_ford|bellmanford|"
        r"kruskal|floyd_warshall)\b",
        code,
    ):
        return 16

    # Trie
    if re.search(
        r"\b(trienode|trie_node|prefixtree)\b",
        code,
    ):
        return 12

    # Fast and slow pointers
    if (
        re.search(r"\bslow\b", code)
        and re.search(r"\bfast\b", code)
        and ".next" in code
    ):
        return 3

    # Linked lists
    if "listnode" in code:
        return 6

    # Binary trees
    if "treenode" in code:
        return 10

    # Binary Search
    if (
        re.search(r"\bwhile\s*\(?\s*left\s*<=?\s*right", code)
        and re.search(r"\bmid\s*=", code)
    ):
        return 8

    if re.search(
        r"\b(bisect_left|bisect_right|binary_search)\b",
        code,
    ):
        return 8

    # Backtracking
    if re.search(r"\bbacktrack\s*\(", code):
        return 18

    # Dynamic Programming
    if (
        re.search(r"@(cache|lru_cache)\b", code)
        or re.search(r"\bdp\s*[\[=]", code)
    ):
        return 19

    # Heap
    if re.search(
        r"\b(heapq|heappush|heappop|priority_queue)\b",
        code,
    ):
        return 17

    # Graph traversal
    if re.search(r"\b(bfs|dfs)\s*\(", code):
        return 13

    # Monotonic Deque and Queue
    if (
        "deque(" in code
        and ("popleft(" in code or "appendleft(" in code)
    ):
        return 9

    # Stack
    if (
        re.search(r"\bstack\s*=", code)
        and (
            "stack.pop(" in code
            or "stack.append(" in code
        )
    ):
        return 7

    # Sliding Window
    if (
        re.search(r"\bwindow\b", code)
        and re.search(r"\bleft\b", code)
        and re.search(r"\bright\b", code)
    ):
        return 1

    return None


# ============================================================
# 17. DISCOVER ALL PROBLEM FOLDERS
# ============================================================
#
# Supported structures:
#
# 0033-search-in-rotated-sorted-array/
#
# 99-Uncategorized/0033-search-in-rotated-sorted-array/
#
# 08-Binary-Search/0033-search-in-rotated-sorted-array/
#
# 07-Stacks-and-Queues/0155-min-stack/
#
# Existing categorized problems are preserved and migrated
# when a preferred mapping explicitly assigns a new pattern.


SOURCES = defaultdict(lambda: defaultdict(list))


def discover_problems():
    for path in FILES:
        parts = path.split("/")
        category = ""

        if parts[0] in ALL_TOPIC_FOLDERS:
            category = parts.pop(0)

        if len(parts) < 2:
            continue

        problem_folder = parts[0]

        if not PROBLEM_PATTERN.fullmatch(problem_folder):
            continue

        tail = "/".join(parts[1:])

        SOURCES[problem_folder][category].append(
            (path, tail)
        )

    # Preserve support for the existing standalone problem.
    if "meeting-rooms.py" in FILES:
        SOURCES["0252-meeting-rooms"][""].append(
            ("meeting-rooms.py", "meeting-rooms.py")
        )


discover_problems()


# ============================================================
# 18. COLLECT PROBLEM METADATA
# ============================================================

def get_problem_metadata(problem_folder, by_folder):
    fallback_slug = get_slug(problem_folder)
    slug = fallback_slug
    local_tags = set()
    solution_parts = []

    for source_category in sorted(
        by_folder,
        key=lambda category: category != "",
    ):
        for path, tail in by_folder[source_category]:
            filename = PurePosixPath(tail).name.lower()
            extension = PurePosixPath(tail).suffix.lower()

            if filename == "readme.md":
                content = read_text(path)

                slug = extract_problem_slug(
                    content,
                    fallback_slug,
                )

                local_tags.update(
                    extract_problem_tags(content)
                )

            elif extension in SOLUTION_EXTENSIONS:
                if len(solution_parts) < 5:
                    solution_parts.append(
                        read_text(path)[:100_000]
                    )

    root_tags = set()

    for lookup in {
        problem_folder.lower(),
        fallback_slug,
        slug,
    }:
        root_tags.update(ROOT_TAGS.get(lookup, set()))

    return (
        slug,
        local_tags,
        root_tags,
        "\n".join(solution_parts),
    )


# ============================================================
# 19. MAIN CLASSIFICATION ENGINE
# ============================================================

def classify(problem_folder, by_folder):
    problem_id = get_problem_id(problem_folder)

    slug, local_tags, root_tags, code = get_problem_metadata(
        problem_folder,
        by_folder,
    )

    fallback_slug = get_slug(problem_folder)

    # Explicit slug overrides are unambiguous even when
    # LeetHub uses an internal numeric problem ID.
    for candidate_slug in (slug, fallback_slug):
        if candidate_slug in SLUG_OVERRIDES:
            number = SLUG_OVERRIDES[candidate_slug]

            return (
                PATTERNS[number],
                "preferred problem slug",
            )

    cached_tags, cached_id = get_cached_metadata(slug)

    # Use verified frontend IDs from cached LeetCode metadata.
    if cached_id in ID_TO_PATTERN:
        number = ID_TO_PATTERN[cached_id]

        return (
            PATTERNS[number],
            "cached LeetCode problem ID",
        )

    # Preserve an existing category when the problem has
    # already been organized under the new folder structure.
    current_categories = {
        category
        for category in by_folder
        if category in CURRENT_FOLDERS
    }

    if len(current_categories) > 1:
        raise RuntimeError(
            f"Multiple existing categories for {problem_folder}: "
            f"{sorted(current_categories)}"
        )

    existing_category = next(iter(current_categories), None)

    # Prefer specialized tags already available locally.
    known_tags = local_tags | root_tags | cached_tags

    topic_pattern = classify_by_topics(known_tags)

    # For unknown or legacy problems, attempt automatic
    # LeetCode classification when local tags are insufficient.
    should_fetch = (
        REFRESH_TAGS
        or (
            not existing_category
            and not cached_tags
            and (
                topic_pattern is None
                or problem_id in ID_TO_PATTERN
            )
        )
    )

    frontend_id = cached_id

    if should_fetch:
        remote_tags, remote_id = fetch_leetcode_metadata(slug)

        known_tags.update(remote_tags)

        if remote_id is not None:
            frontend_id = remote_id

        if frontend_id in ID_TO_PATTERN:
            number = ID_TO_PATTERN[frontend_id]

            return (
                PATTERNS[number],
                "verified LeetCode problem ID",
            )

        topic_pattern = classify_by_topics(known_tags)

    # Preserve manual organization when no preferred
    # problem mapping overrides the existing location.
    if existing_category:
        return (
            existing_category,
            "existing category",
        )

    # Specialized topics have priority over broad topics.
    if topic_pattern is not None:
        return (
            PATTERNS[topic_pattern],
            "automatic LeetCode topics",
        )

    # Use title patterns when metadata is unavailable
    # or contains only broad tags such as Array.
    title_pattern = classify_by_title(slug)

    if title_pattern is not None:
        return (
            PATTERNS[title_pattern],
            "automatic title classification",
        )

    # Inspect solution structure as a secondary fallback.
    code_pattern = classify_by_code(code)

    if code_pattern is not None:
        return (
            PATTERNS[code_pattern],
            "automatic solution classification",
        )

    # Preserve legacy categorization when no better
    # classification can be determined.
    legacy_categories = {
        PATTERNS[LEGACY_FOLDERS[category]]
        for category in by_folder
        if category in LEGACY_FOLDERS
    }

    if len(legacy_categories) == 1:
        return (
            next(iter(legacy_categories)),
            "legacy category migration",
        )

    # Generic array, string and arithmetic topics.
    if known_tags.intersection(GENERIC_TOPICS):
        return (
            PATTERNS[5],
            "generic array/string topic",
        )

    # Numeric fallback for submissions where the official
    # frontend ID could not be retrieved.
    #
    # Do not override a known, different frontend ID.
    if frontend_id is None and problem_id in ID_TO_PATTERN:
        return (
            PATTERNS[ID_TO_PATTERN[problem_id]],
            "numeric problem ID fallback",
        )

    return UNKNOWN, "no recognized classification"


# ============================================================
# 20. SAFE FILE MOVEMENT
# ============================================================
#
# This script modifies the Git index.
# It does not directly delete files from the working directory.
#
# When the same problem has a new incoming submission:
# - Identical copies are deduplicated.
# - Previous solution versions are preserved in .history/.
# - Existing revision notes are preserved.
# - Unexpected conflicts stop publication.


LINKS = {}
CLASSIFICATIONS = {}
REASONS = Counter()
PRESERVED_VERSIONS = []
PENDING_FILES = {}


def preserve_version(target, entry):
    mode, sha = entry

    path = PurePosixPath(target)

    history_path = str(
        path.parent / ".history" / sha[:12] / path.name
    )

    if (
        history_path in RESULT
        and RESULT[history_path] != entry
    ):
        raise RuntimeError(
            f"History file conflict: {history_path}"
        )

    RESULT[history_path] = entry

    PRESERVED_VERSIONS.append(history_path)

    print(f"Preserved previous version: {history_path}")


def move_file(source, destination, allow_update=False):
    if source == destination:
        return

    if source not in FILES:
        raise RuntimeError(
            f"Source file does not exist: {source}"
        )

    incoming = FILES[source]
    mode, _ = incoming

    if mode not in {"100644", "100755"}:
        raise RuntimeError(
            f"Review non-regular file before moving: {source}"
        )

    if destination in RESULT:
        existing = RESULT[destination]

        if existing != incoming:
            if not allow_update:
                raise RuntimeError(
                    f"Conflicting files detected:\n"
                    f"  Source: {source}\n"
                    f"  Destination: {destination}\n"
                    f"Review these files before publishing."
                )

            if existing[0] not in {"100644", "100755"}:
                raise RuntimeError(
                    f"Cannot replace non-regular file: "
                    f"{destination}"
                )

            preserve_version(destination, existing)

    RESULT[destination] = incoming

    if (
        source in RESULT
        and RESULT[source] == incoming
    ):
        del RESULT[source]

    LINKS[source] = destination

    print(f"Move: {source} -> {destination}")


# ============================================================
# 21. ORGANIZE ALL PROBLEMS
# ============================================================

def organize_problems():
    for problem_folder in sorted(
        SOURCES,
        key=lambda name: (
            get_problem_id(name),
            name,
        ),
    ):
        by_folder = SOURCES[problem_folder]

        destination_folder, reason = classify(
            problem_folder,
            by_folder,
        )

        target_root = (
            f"{destination_folder}/{problem_folder}"
        )

        CLASSIFICATIONS[problem_folder] = destination_folder
        REASONS[reason] += 1

        LINKS[problem_folder] = target_root

        print(
            f"\nClassify: {problem_folder}\n"
            f"  Category: {destination_folder}\n"
            f"  Reason: {reason}"
        )

        # Process existing organized copies first.
        # Process new root-level submissions last.
        source_categories = sorted(
            by_folder,
            key=lambda category: (
                category == "",
                category != destination_folder,
                category,
            ),
        )

        for source_category in source_categories:
            if source_category:
                old_root = (
                    f"{source_category}/{problem_folder}"
                )

                LINKS[old_root] = target_root

            for source, tail in sorted(
                by_folder[source_category]
            ):
                destination = f"{target_root}/{tail}"

                extension = PurePosixPath(tail).suffix.lower()

                allow_update = (
                    source_category == ""
                    and source != "meeting-rooms.py"
                    and (
                        tail.lower() == "readme.md"
                        or extension in SOLUTION_EXTENSIONS
                    )
                )

                move_file(
                    source,
                    destination,
                    allow_update=allow_update,
                )


# ============================================================
# 22. PRESERVE AND MIGRATE REVISION NOTES
# ============================================================

def is_placeholder(content):
    content = content.strip()

    if not content:
        return True

    return bool(
        re.fullmatch(
            r"#[^\n]*\n+\s*"
            r"(?:Revision notes coming soon\.|"
            r"No submissions yet\.)\s*",
            content,
            flags=re.IGNORECASE,
        )
    )


def unique_note_destination(folder, source, entry):
    source_path = PurePosixPath(source)

    if source_path.name.lower() == "readme.md":
        source_name = source_path.parent.name
    else:
        source_name = source_path.stem

    source_name = re.sub(
        r"[^A-Za-z0-9_.-]+",
        "-",
        source_name,
    ).strip("-")

    if not source_name:
        source_name = "Additional-Notes"

    destination = (
        f"{folder}/Notes/{source_name}.md"
    )

    if (
        destination in RESULT
        and RESULT[destination] != entry
    ):
        destination = (
            f"{folder}/Notes/"
            f"{source_name}-{entry[1][:12]}.md"
        )

    return destination


def migrate_note(source, pattern_number):
    if source not in FILES:
        return

    folder = PATTERNS[pattern_number]
    destination = f"{folder}/README.md"

    if source == destination:
        return

    incoming = FILES[source]
    source_content = read_text(source)

    if destination not in RESULT:
        move_file(source, destination)
        LINKS[source] = destination
        return

    existing = RESULT[destination]
    existing_content = read_text(destination, RESULT)

    if incoming == existing:
        move_file(source, destination)
        LINKS[source] = destination
        return

    if is_placeholder(source_content):
        if (
            source in RESULT
            and RESULT[source] == incoming
        ):
            del RESULT[source]

        LINKS[source] = destination
        return

    if is_placeholder(existing_content):
        del RESULT[destination]

        move_file(source, destination)
        LINKS[source] = destination
        return

    # Preserve independently written notes when both
    # the old and new category contain real content.
    alternate = unique_note_destination(
        folder,
        source,
        incoming,
    )

    move_file(source, alternate)
    LINKS[source] = alternate


def organize_notes():
    # Migrate root-level revision notes first.
    for number, names in NOTE_NAMES.items():
        for filename in names:
            if filename in FILES:
                migrate_note(filename, number)

    # Migrate previous category README files.
    for old_folder, number in LEGACY_FOLDERS.items():
        new_folder = PATTERNS[number]

        if old_folder == new_folder:
            continue

        old_readme = f"{old_folder}/README.md"

        if old_readme in FILES:
            migrate_note(old_readme, number)

        LINKS[old_folder] = new_folder

    # Create a placeholder only when a topic README
    # does not already exist.
    for number, folder in PATTERNS.items():
        destination = f"{folder}/README.md"

        if destination not in RESULT:
            content = (
                f"# Pattern {number:02d} – "
                f"{PATTERN_TITLES[number]}\n\n"
                f"{PLACEHOLDER_TEXT}\n"
            )

            write_text(destination, content)

            print(f"Create: {destination}")

        for filename in NOTE_NAMES.get(number, []):
            LINKS.setdefault(filename, destination)


# ============================================================
# 23. MIGRATE OTHER LEGACY TOPIC FILES
# ============================================================
#
# Preserve additional notes, images, diagrams and other
# supporting files inside legacy topic folders.


def migrate_legacy_support_files():
    for source in sorted(FILES):
        parts = source.split("/")

        if len(parts) < 2:
            continue

        old_folder = parts[0]

        if old_folder not in LEGACY_FOLDERS:
            continue

        number = LEGACY_FOLDERS[old_folder]
        new_folder = PATTERNS[number]

        if old_folder == new_folder:
            continue

        # Problem folders are already handled separately.
        if (
            len(parts) >= 3
            and PROBLEM_PATTERN.fullmatch(parts[1])
        ):
            continue

        if len(parts) == 2 and parts[1] == "README.md":
            continue

        if source not in RESULT:
            continue

        tail = "/".join(parts[1:])
        destination = f"{new_folder}/{tail}"

        if (
            destination in RESULT
            and RESULT[destination] != FILES[source]
        ):
            destination = (
                f"{new_folder}/Legacy/"
                f"{old_folder}/{tail}"
            )

        move_file(source, destination)


# ============================================================
# 24. REPAIR README LINKS
# ============================================================
#
# Supports:
#
# ./0033-search-in-rotated-sorted-array/
# ./99-Uncategorized/0033-search-in-rotated-sorted-array/
# ./07-Stacks-and-Queues/0155-min-stack/
# GitHub tree links
# GitHub blob links
# Relative links inside moved Markdown files
# Root-level revision note links
#
# Existing LeetHub README markers and handwritten content
# remain unchanged.


MARKDOWN_LINK = re.compile(
    r"(?P<prefix>!?\[[^\]\n]*\]\(\s*<?)"
    r"(?P<url>[^>\s)]+)"
    r"(?P<suffix>>?)"
)

HTML_LINK = re.compile(
    r'(?P<prefix>\b(?:href|src)\s*=\s*["\'])'
    r'(?P<url>[^"\']+)'
    r'(?P<suffix>["\'])',
    flags=re.IGNORECASE,
)


def resolve_moved_path(path):
    path = path.rstrip("/")

    if path in LINKS:
        return LINKS[path]

    # Match the longest known moved folder prefix.
    parts = path.split("/")

    for size in range(len(parts) - 1, 0, -1):
        prefix = "/".join(parts[:size])

        if prefix in LINKS:
            suffix = "/".join(parts[size:])

            return (
                LINKS[prefix].rstrip("/")
                + "/"
                + suffix
            )

    return path


def repair_url(url, original_file, destination_file):
    if not url:
        return url

    if url.startswith(("#", "mailto:", "data:", "javascript:")):
        return url

    parsed = urlsplit(url)

    raw_path = unquote(parsed.path)

    if not raw_path:
        return url

    is_absolute_github = False
    original_kind = ""
    original_branch = ""

    if parsed.scheme or parsed.netloc:
        if parsed.netloc.lower() not in {
            "github.com",
            "www.github.com",
        }:
            return url

        parts = raw_path.strip("/").split("/")

        if len(parts) < 5:
            return url

        referenced_repo = "/".join(parts[:2])

        if referenced_repo.lower() != REPOSITORY.lower():
            return url

        if parts[2] not in {"tree", "blob"}:
            return url

        if parts[3] not in {"main", "master"}:
            return url

        is_absolute_github = True
        original_kind = parts[2]
        original_branch = parts[3]

        repository_path = "/".join(parts[4:])

    elif raw_path.startswith("/"):
        return url

    else:
        original_directory = posixpath.dirname(original_file)

        repository_path = posixpath.normpath(
            posixpath.join(
                original_directory,
                raw_path,
            )
        )

        if repository_path.startswith("../"):
            return url

    target = resolve_moved_path(repository_path)

    # Skip unrelated links in files that have not moved.
    if (
        target == repository_path.rstrip("/")
        and original_file == destination_file
    ):
        return url

    if is_absolute_github:
        output = (
            f"https://github.com/{REPOSITORY}/"
            f"{original_kind}/{original_branch}/"
            f"{quote(target, safe='/._~-')}"
        )
    else:
        destination_directory = (
            posixpath.dirname(destination_file) or "."
        )

        relative = posixpath.relpath(
            target,
            destination_directory,
        )

        if not relative.startswith((".", "/")):
            relative = "./" + relative

        output = quote(relative, safe="/._~-")

    if raw_path.endswith("/") and not output.endswith("/"):
        output += "/"

    if parsed.query:
        output += "?" + parsed.query

    if parsed.fragment:
        output += "#" + parsed.fragment

    return output


def repair_markdown(content, original_file, destination_file):
    def replace(match):
        original_url = match.group("url")

        updated_url = repair_url(
            original_url,
            original_file,
            destination_file,
        )

        return (
            match.group("prefix")
            + updated_url
            + match.group("suffix")
        )

    # Leave fenced code examples unchanged.
    lines = content.splitlines(keepends=True)
    updated_lines = []

    fence_character = None
    fence_length = 0

    for line in lines:
        fence = re.match(
            r"^\s*(`{3,}|~{3,})",
            line,
        )

        if fence:
            marker = fence.group(1)

            if fence_character is None:
                fence_character = marker[0]
                fence_length = len(marker)

            elif (
                marker[0] == fence_character
                and len(marker) >= fence_length
            ):
                fence_character = None
                fence_length = 0

            updated_lines.append(line)
            continue

        if fence_character is not None:
            updated_lines.append(line)
            continue

        line = MARKDOWN_LINK.sub(replace, line)
        line = HTML_LINK.sub(replace, line)

        updated_lines.append(line)

    return "".join(updated_lines)


def update_readme_links():
    original_paths = {}

    for source, destination in LINKS.items():
        if source not in FILES:
            continue

        if destination not in RESULT:
            continue

        if not destination.lower().endswith(".md"):
            continue

        if FILES[source] == RESULT[destination]:
            original_paths[destination] = source

    for destination in sorted(list(RESULT)):
        if not destination.lower().endswith(".md"):
            continue

        # Archived submissions retain their original contents.
        if "/.history/" in destination:
            continue

        original = original_paths.get(
            destination,
            destination,
        )

        content = read_text(destination, RESULT)

        if not content:
            continue

        updated = repair_markdown(
            content,
            original,
            destination,
        )

        if updated != content:
            write_text(destination, updated)

            print(f"Repair links: {destination}")


def update_progress_table():
    readme = read_text("README.md", RESULT)

    counts = Counter(CLASSIFICATIONS.values())

    lines = [
        "## 📊 DSA Progress Tracker",
        "",
        f"**Total Problems Solved: {len(CLASSIFICATIONS)}**",
        "",
        "| Pattern | Topic | Problems Solved | Solutions | Notes |",
        "|---|---|---:|---|---|",
    ]

    for number, folder in PATTERNS.items():
        count = counts[folder]
        title = PATTERN_TITLES[number]

        solutions = f"[View Solutions](./{folder}/)"

        note_path = f"{folder}/README.md"
        content = read_text(note_path, RESULT)

        notes = (
            f"[📖 Read Notes](./{note_path})"
            if not is_placeholder(content)
            else "Coming Soon"
        )

        lines.append(
            f"| {number:02d} | {title} | {count} | "
            f"{solutions} | {notes} |"
        )

    if counts[UNKNOWN]:
        lines.append(
            f"| 99 | Uncategorized | {counts[UNKNOWN]} | "
            f"[View Solutions](./{UNKNOWN}/) | — |"
        )

    lines.extend([
        "",
        "## 📚 All Solved Problems",
        "",
    ])

    for number, folder in PATTERNS.items():
        problems = sorted(
            [
                problem
                for problem, category in CLASSIFICATIONS.items()
                if category == folder
            ],
            key=get_problem_id,
        )

        if not problems:
            continue

        lines.extend([
            "<details>",
            f"<summary><b>{number:02d}. "
            f"{PATTERN_TITLES[number]} "
            f"({len(problems)} Problems)</b></summary>",
            "",
            "| # | Problem | Solution |",
            "|---:|---|---|",
        ])

        for problem in problems:
            slug = get_slug(problem)

            cached_id = get_cached_metadata(slug)[1]
            problem_id = cached_id or get_problem_id(problem)

            title = slug.replace("-", " ").title()

            lines.append(
                f"| {problem_id} | "
                f"[{title}](https://leetcode.com/problems/{slug}/) | "
                f"[💻 Code](./{folder}/{problem}/) |"
            )

        lines.extend([
            "",
            "</details>",
            "",
        ])

    start = "<!-- AUTO-PROGRESS-START -->"
    end = "<!-- AUTO-PROGRESS-END -->"

    section = (
        start + "\n\n"
        + "\n".join(lines)
        + "\n" + end
    )

    if start in readme and end in readme:
        readme = re.sub(
            re.escape(start) + r".*?" + re.escape(end),
            lambda _: section,
            readme,
            flags=re.DOTALL,
        )
    else:
        readme = section + "\n\n---\n\n" + readme

    write_text("README.md", readme)

    print("Updated automatic progress tracker.")

# ============================================================
# 25. VALIDATE FINAL REPOSITORY STRUCTURE
# ============================================================

def validate_result():
    target_folders = set(PATTERNS.values()) | {UNKNOWN}

    for problem_folder, category in CLASSIFICATIONS.items():
        if category not in target_folders:
            raise RuntimeError(
                f"Invalid category for {problem_folder}: "
                f"{category}"
            )

        prefix = f"{category}/{problem_folder}/"

        if not any(
            path.startswith(prefix)
            for path in RESULT
        ):
            raise RuntimeError(
                f"Missing destination for {problem_folder}"
            )

    # Ensure every original solution blob still exists
    # somewhere in the final Git tree.
    final_blobs = {
        sha
        for mode, sha in RESULT.values()
        if mode in {"100644", "100755"}
    }

    for source, (mode, sha) in FILES.items():
        extension = PurePosixPath(source).suffix.lower()

        if extension not in SOLUTION_EXTENSIONS:
            continue

        if mode not in {"100644", "100755"}:
            continue

        if sha not in final_blobs:
            raise RuntimeError(
                f"Solution preservation check failed: {source}"
            )

    # Prevent file/directory path conflicts.
    for path in RESULT:
        parts = path.split("/")

        for size in range(1, len(parts)):
            parent = "/".join(parts[:size])

            if parent in RESULT:
                raise RuntimeError(
                    f"File and directory conflict: {parent}"
                )

    # Ensure the GitHub workflow and organizer remain present.
    for required_path in (
        ".github/scripts/organize.py",
        ".github/workflows/organize.yml",
        "README.md",
    ):
        if required_path in FILES and required_path not in RESULT:
            raise RuntimeError(
                f"Protected file missing: {required_path}"
            )


# ============================================================
# 26. STAGE CHANGES IN THE GIT INDEX
# ============================================================
#
# The existing GitHub Actions workflow handles:
# - git diff --cached
# - git commit
# - git push
#
# This script only prepares and validates the index.
# It does not create commits or push changes independently.


def stage_changes():
    # Avoid replacing changes already staged by another process.
    staged = subprocess.run(
        ["git", "diff", "--cached", "--quiet", "HEAD"],
        check=False,
    )

    if staged.returncode != 0:
        raise RuntimeError(
            "The Git index already contains staged changes. "
            "Run this organizer in a clean Actions checkout."
        )

    object_format = git_text(
        "rev-parse",
        "--show-object-format",
    )

    zero_hash = "0" * (
        64 if object_format == "sha256" else 40
    )

    changes = []

    removed_paths = sorted(
        set(FILES) - set(RESULT)
    )

    for path in removed_paths:
        changes.append(
            f"0 {zero_hash}\t{path}\0"
        )

    for path in sorted(RESULT):
        mode, sha = RESULT[path]

        if FILES.get(path) != (mode, sha):
            changes.append(
                f"{mode} {sha}\t{path}\0"
            )

    if changes:
        git(
            "update-index",
            "-z",
            "--index-info",
            data="".join(changes).encode("utf-8"),
        )

    return len(changes)


# ============================================================
# 27. GITHUB ACTIONS SUMMARY
# ============================================================

def print_summary(change_count):
    counts = Counter(CLASSIFICATIONS.values())

    print("\n" + "=" * 72)
    print("LEETCODE ORGANIZATION SUMMARY")
    print("=" * 72)

    for number, folder in PATTERNS.items():
        print(
            f"{number:02d}. "
            f"{PATTERN_TITLES[number]:<42} "
            f"{counts[folder]:>4} problems"
        )

    print("-" * 72)

    print(
        f"Total problem folders: {len(CLASSIFICATIONS)}"
    )

    print(
        f"Categorized problems: "
        f"{len(CLASSIFICATIONS) - counts[UNKNOWN]}"
    )

    print(
        f"Uncategorized problems: {counts[UNKNOWN]}"
    )

    print(
        f"LeetCode metadata requests: {REQUEST_COUNT}"
    )

    print(
        f"Cached problems: {len(TOPIC_CACHE)}"
    )

    print(
        f"Preserved previous versions: "
        f"{len(PRESERVED_VERSIONS)}"
    )

    print(
        f"Git index changes: {change_count}"
    )

    print("\nClassification methods:")

    for reason, count in REASONS.most_common():
        print(f"  {reason}: {count}")

    uncategorized = sorted(
        problem
        for problem, folder in CLASSIFICATIONS.items()
        if folder == UNKNOWN
    )

    if uncategorized:
        print("\nRemaining uncategorized problems:")

        for problem in uncategorized:
            print(f"  - {problem}")

        print(
            "\nThese problems will be reconsidered automatically "
            "during future organizer runs."
        )

    else:
        print("\nAll discovered problems are categorized.")

    print("=" * 72)

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")

    if not summary_path:
        return

    lines = [
        "## LeetCode Organization Summary",
        "",
        "| Pattern | Topic | Problems |",
        "|---|---|---:|",
    ]

    for number, folder in PATTERNS.items():
        lines.append(
            f"| {number:02d} | "
            f"{PATTERN_TITLES[number]} | "
            f"{counts[folder]} |"
        )

    lines.extend([
        "",
        f"- **Total problems:** {len(CLASSIFICATIONS)}",
        f"- **Uncategorized:** {counts[UNKNOWN]}",
        f"- **Metadata requests:** {REQUEST_COUNT}",
        f"- **Cached problems:** {len(TOPIC_CACHE)}",
        f"- **Preserved versions:** {len(PRESERVED_VERSIONS)}",
        f"- **Staged changes:** {change_count}",
        "",
    ])

    if uncategorized:
        lines.extend([
            "### Remaining Uncategorized Problems",
            "",
        ])

        for problem in uncategorized:
            lines.append(f"- `{problem}`")

    with open(
        summary_path,
        "a",
        encoding="utf-8",
    ) as summary:
        summary.write("\n".join(lines) + "\n")


# ============================================================
# 28. MAIN EXECUTION
# ============================================================

def main():
    print("=" * 72)
    print("LEETCODE AUTOMATIC TOPIC ORGANIZER")
    print("=" * 72)

    print(f"Repository: {REPOSITORY}")
    print(f"Configured patterns: {len(PATTERNS)}")
    print(f"Preferred problem IDs: {len(ID_TO_PATTERN)}")
    print(f"Preferred problem slugs: {len(SLUG_OVERRIDES)}")
    print(f"Discovered problem folders: {len(SOURCES)}")
    print(f"Automatic topic lookup: {FETCH_TAGS}")
    print(f"Existing cache entries: {len(TOPIC_CACHE)}")

    if not SOURCES:
        raise RuntimeError(
            "No LeetCode problem folders detected. "
            "Stopping to prevent unintended repository changes."
        )

    print("\nStep 1: Classifying and organizing problems.")
    organize_problems()

    print("\nStep 2: Migrating and preserving revision notes.")
    organize_notes()

    print("\nStep 3: Migrating legacy supporting files.")
    migrate_legacy_support_files()

    print("\nStep 4: Repairing Markdown and GitHub links.")
    update_readme_links()

    print("\nUpdating automatic progress tracker.")
    update_progress_table()

    print("\nStep 5: Saving automatic topic metadata.")
    save_cache()

    print("\nStep 6: Validating repository structure.")
    validate_result()

    print("\nStep 7: Staging changes.")
    change_count = stage_changes()

    print_summary(change_count)

    if change_count == 0:
        print("\nRepository is already organized.")
    else:
        print("\nOrganization completed and changes staged.")


if __name__ == "__main__":
    main()
