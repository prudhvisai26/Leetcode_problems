# ============================================================
# 901. Online Stock Span
# Difficulty: Medium
# Pattern: Monotonic Decreasing Stack | Previous Greater Element
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize an empty list to store historical prices.
# 2. Whenever a new price arrives, append it to the list.
# 3. Traverse backwards starting from the current day.
# 4. Count consecutive prices less than or equal to today's
#    price and stop when a strictly greater price is found.
# 5. Return the calculated span.
#
# Example:
# Prices = [100, 80, 60, 70, 60, 75]
#
# Current price = 75
#
# 75 <= 75 -> Count = 1
# 60 <= 75 -> Count = 2
# 70 <= 75 -> Count = 3
# 60 <= 75 -> Count = 4
# 80 > 75  -> Stop
#
# Span = 4
#
# Time Complexity:
# Single next() call -> O(n) worst case
# Total n calls      -> O(n²) worst case
#
# Space Complexity: O(n)
#
# Bottleneck:
# We repeatedly traverse historical prices even though
# their spans have already been calculated.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - MONOTONIC DECREASING STACK
# ------------------------------------------------------------
#
# Intuition:
# Whenever the current price is greater than or equal to
# a previous price, we can directly include its entire span.
#
# Every price covered by the previous span is guaranteed
# to be less than or equal to the current price.
#
# Maintain a strictly decreasing stack of tuples.
#
# Each tuple contains:
#
# (price, span)
#
# Approach:
# 1. Initialize an empty stack in the constructor.
# 2. Initialize span = 1 whenever a new price arrives
#    because the current day is always included.
# 3. While the stack's top price is less than or equal
#    to the current price, pop the tuple.
# 4. Add the popped tuple's span to the current span.
# 5. Push (price, span) into the stack and return span.
#
# Important Formula:
#
# Current Span = 1 + Sum of popped spans
#
# Alternative Index-Based Formula:
#
# Span = Current Index - Previous Greater Index
#
# If no previous greater element exists:
#
# Span = Current Index + 1
#
# Pop Condition:
#
# stack[-1][0] <= price
#
# Why initialize span with 1?
# - Today's price is always included.
#
# Why use <= instead of <?
# - Equal prices are also included in the stock span.
#
# Why store both price and span?
# - Price is required for comparison.
# - Span allows us to reuse previously calculated results.
#
# Why can we permanently remove smaller prices?
# - The current price is greater than or equal to them.
# - Any future price that can include the current price
#   can also include every price covered by its span.
# - Their contribution is preserved in the current span.
#
# Why use a decreasing stack?
# - We need to find the previous strictly greater element.
# - Smaller and equal prices are merged into the new span.
#
# Time Complexity:
# Single next() call -> O(n) worst case
# Amortized next()   -> O(1)
# Total n calls      -> O(n)
#
# Every price is pushed exactly once and popped at most once.
#
# Space Complexity: O(n)
# - In a strictly decreasing sequence, all prices remain
#   in the stack.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
# Prices = [100, 80, 60, 70, 60, 75, 85]
#
# Initial:
# stack = []
#
# ------------------------------------------------------------
# Price | Popped Tuples | Span | Stack
# ------------------------------------------------------------
# 100   | None          |  1   | [(100,1)]
#  80   | None          |  1   | [(100,1),(80,1)]
#  60   | None          |  1   | [(100,1),(80,1),(60,1)]
#  70   | (60,1)        |  2   | [(100,1),(80,1),(70,2)]
#  60   | None          |  1   | [(100,1),(80,1),(70,2),(60,1)]
#  75   | (60,1),(70,2) |  4   | [(100,1),(80,1),(75,4)]
#  85   | (75,4),(80,1) |  6   | [(100,1),(85,6)]
# ------------------------------------------------------------
#
# Detailed Explanation:
#
# Price = 100
# span = 1
# Stack is empty.
# Push (100, 1).
#
# Price = 80
# span = 1
# 100 > 80, so stop.
# Push (80, 1).
#
# Price = 60
# span = 1
# 80 > 60, so stop.
# Push (60, 1).
#
# Price = 70
# span = 1
# 60 <= 70, pop (60, 1).
# span = 1 + 1 = 2
# 80 > 70, so stop.
# Push (70, 2).
#
# Price = 60
# span = 1
# 70 > 60, so stop.
# Push (60, 1).
#
# Price = 75
# span = 1
#
# 60 <= 75:
# Pop (60, 1)
# span = 1 + 1 = 2
#
# 70 <= 75:
# Pop (70, 2)
# span = 2 + 2 = 4
#
# 80 > 75:
# Stop popping.
# Push (75, 4).
#
# Price = 85
# span = 1
#
# 75 <= 85:
# Pop (75, 4)
# span = 1 + 4 = 5
#
# 80 <= 85:
# Pop (80, 1)
# span = 5 + 1 = 6
#
# 100 > 85:
# Stop popping.
# Push (85, 6).
#
# Final Output:
# [1, 1, 1, 2, 1, 4, 6]


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single price:
# [100] -> [1]
#
# Strictly increasing prices:
# [10, 20, 30, 40] -> [1, 2, 3, 4]
#
# Strictly decreasing prices:
# [100, 90, 80, 70] -> [1, 1, 1, 1]
#
# All equal prices:
# [50, 50, 50, 50] -> [1, 2, 3, 4]
#
# Duplicate prices:
# [100, 80, 80, 70, 90, 110] -> [1, 1, 2, 1, 4, 6]
#
# Multiple pops in a single operation:
# [100, 90, 80, 70, 120] -> [1, 1, 1, 1, 5]
#
# Previous greater element immediately before current:
# [100, 50] -> [1, 1]


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Consecutive previous elements.
# - Previous strictly greater element.
# - Historical information.
# - Online processing of incoming data.
# - Reusing previously calculated spans.
#
# Important Formulas:
#
# span = 1
# span += poppedSpan
#
# Tuple Structure:
#
# (price, span)
#
# stack[-1][0] -> Previous price
# stack[-1][1] -> Previous span
#
# Difference Between Monotonic Stack Problems:
#
# LC 739 - Daily Temperatures:
# Next Greater Element
# Pop Condition = top < current
# Answer = Current Index - Popped Index
#
# LC 503 - Next Greater Element II:
# Circular Next Greater Element
# Pop Condition = top < current
# Answer = Current Value
#
# LC 901 - Online Stock Span:
# Previous Greater Element
# Pop Condition = top <= current
# Answer = 1 + Sum of Popped Spans
#
# Common Mistakes:
# - Initializing span with 0 instead of 1.
# - Using < instead of <=.
# - Adding only 1 for every popped element.
# - Forgetting to include previously calculated spans.
# - Reinitializing the stack inside next().
# - Assuming every individual next() call takes O(1)
#   in the worst case.
#
# Memory Trick:
#
# Previous Greater -> Decreasing Stack
# Equal Allowed    -> Pop Equal Elements
# Include Today    -> Initialize Span = 1
# Historical Count -> Store (Price, Span)
# Pop Element      -> Add Its Entire Span
# Online Problem   -> Maintain State Between Calls


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class StockSpanner:

    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:
        span = 1

        while self.stack and self.stack[-1][0] <= price:
            _, prevSpan = self.stack.pop()
            span += prevSpan

        self.stack.append((price, span))

        return span