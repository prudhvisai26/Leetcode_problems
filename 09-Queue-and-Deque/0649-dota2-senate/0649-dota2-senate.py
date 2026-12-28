# ============================================================
# 649. Dota2 Senate
# Difficulty: Medium
# Pattern: Queue Simulation | Two Queues | Greedy
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Store all senators in their original voting order.
# 2. Traverse the active senators from left to right.
# 3. For each senator, search circularly for the next
#    active senator belonging to the opposing party.
# 4. Permanently remove the opposing senator's voting rights.
# 5. Continue until only one party remains.
#
# Example:
#
# senate = "RDD"
#
# R at index 0 bans D at index 1.
# D at index 2 bans R at index 0.
#
# Only Dire remains.
#
# Output = "Dire"
#
# Time Complexity: O(n²)
# Space Complexity: O(n)
#
# Bottleneck:
# Finding the next opposing senator can require
# traversing the entire remaining sequence.
#
# Using Python lists with pop(0) also results in O(n²)
# worst-case time due to repeated element shifting.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - TWO QUEUES + GREEDY
# ------------------------------------------------------------
#
# Intuition:
# Senators get voting opportunities in their original order.
#
# The earliest active senator gets to ban an opposing
# senator before that opponent can take action.
#
# After completing a turn, the surviving senator gets
# another opportunity during the next round.
#
# This represents FIFO behavior with repeated processing,
# making a queue suitable for the problem.
#
# Maintain two separate queues:
#
# radiant -> Stores indices of Radiant senators.
# dire    -> Stores indices of Dire senators.
#
# Approach:
# 1. Initialize two empty deques.
# 2. Traverse the input string and store each senator's
#    index in the corresponding party's queue.
# 3. While both queues contain senators, remove the
#    earliest senator from each queue.
# 4. The senator with the smaller index bans the other
#    senator and re-enters their queue with index + n.
# 5. Return the party whose queue remains non-empty.
#
# Important Formula:
#
# Next Voting Index = Current Index + n
#
# Voting Conditions:
#
# If radiantIndex < direIndex:
#     Radiant wins the current interaction.
#     Re-enqueue radiantIndex + n.
#
# Otherwise:
#     Dire wins the current interaction.
#     Re-enqueue direIndex + n.
#
# ------------------------------------------------------------
# HOW TO IDENTIFY THE QUEUE PATTERN?
# ------------------------------------------------------------
#
# Observation 1:
# Senators act in their original order.
# -> FIFO processing.
#
# Observation 2:
# We repeatedly need the earliest available senator.
# -> Remove from the front.
#
# Observation 3:
# Surviving senators participate in future rounds.
# -> Insert at the rear.
#
# Observation 4:
# Two opposing parties compete with each other.
# -> Maintain two queues.
#
# Observation 5:
# Original positions determine voting priority.
# -> Store indices.
#
# Observation 6:
# Every surviving senator participates in the next round.
# -> Re-enqueue with index + n.
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# Why can't we simply count Radiant and Dire senators?
#
# Example 1:
# senate = "RD"
# Output = "Radiant"
#
# Example 2:
# senate = "DR"
# Output = "Dire"
#
# Both inputs contain equal numbers of senators.
# The voting order determines the winner.
#
#
# Why maintain two separate queues?
#
# We need immediate access to the earliest active
# senator from each party.
#
# Two queues allow us to identify both candidates
# in O(1) time without searching for an opponent.
#
#
# Why store indices instead of characters?
#
# Indices represent the chronological voting order.
#
# Comparing indices determines which senator gets
# the opportunity to act first.
#
#
# Why does the smaller index win?
#
# Senators vote from left to right.
# The senator with the smaller voting index acts first
# and can eliminate the opposing senator.
#
#
# Why ban the earliest opposing senator?
#
# The earliest opponent poses the most immediate threat.
# Allowing that senator to act could result in the
# elimination of a member of our own party.
#
# Eliminating the earliest opponent delays the opposing
# party's next available action as much as possible.
#
#
# Why add n to the surviving senator's index?
#
# A surviving senator moves to the same relative
# position in the next voting round.
#
# Example:
#
# senate = "RDDRRD"
# n = 6
#
# Original Index = 0
#
# Round 1 -> 0
# Round 2 -> 6
# Round 3 -> 12
#
# Adding n preserves chronological voting order.
#
#
# Why can't we use modulo like Circular Queue?
#
# Modulo maps positions back to the original range.
#
# Here, we need to preserve the chronological order
# across multiple rounds.
#
# Using modulo would incorrectly allow a senator
# to vote again before earlier pending turns finish.
#
#
# Why does an increasing counter also work?
#
# Every surviving senator receives a new position
# greater than all previously assigned positions.
#
# This preserves FIFO order across both parties.
#
# The index + n approach directly represents the next
# scheduled voting round.
#
#
# Why use deque instead of a Python list?
#
# List:
# append() -> O(1) amortized
# pop(0)   -> O(n)
#
# Deque:
# append()  -> O(1)
# popleft() -> O(1)
#
# Deque avoids shifting elements during front removal.
#
#
# Why use while radiant and dire?
#
# Voting continues only while both parties have
# active senators.
#
# Once one queue becomes empty, the opposing party wins.
#
#
# Why is the time complexity O(n)?
#
# During every iteration:
#
# 1. Two senators are removed from their queues.
# 2. One senator is permanently eliminated.
# 3. One senator is reinserted.
#
# Net change = One fewer active senator.
#
# Initially, there are n senators.
# At most n - 1 eliminations can occur.
#
# Each iteration performs O(1) deque operations.
#
# Building Queues -> O(n)
# Simulation      -> O(n)
#
# Total Time Complexity = O(n)
#
# Space Complexity: O(n)
#
# Both queues together initially contain n indices.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# EXAMPLE 1 - MULTIPLE ROUNDS
#
# senate = "RDDRRD"
#
# Index   = [0, 1, 2, 3, 4, 5]
# Senator = [R, D, D, R, R, D]
#
# n = 6
#
# Initial Queues:
#
# Radiant = [0, 3, 4]
# Dire    = [1, 2, 5]
#
# -------------------------------------------------------------
# Step | R | D | Winner | Reinsert | Radiant   | Dire
# -------------------------------------------------------------
#  0   | - | - |   -    |    -     | [0,3,4]   | [1,2,5]
#  1   | 0 | 1 |   R    | 0+6=6    | [3,4,6]   | [2,5]
#  2   | 3 | 2 |   D    | 2+6=8    | [4,6]     | [5,8]
#  3   | 4 | 5 |   R    | 4+6=10   | [6,10]    | [8]
#  4   | 6 | 8 |   R    | 6+6=12   | [10,12]   | []
# -------------------------------------------------------------
#
# Iteration 1:
#
# radiantIndex = 0
# direIndex = 1
#
# 0 < 1
#
# Radiant acts first and bans Dire.
# Reinsert Radiant with index 0 + 6 = 6.
#
# Radiant = [3, 4, 6]
# Dire    = [2, 5]
#
#
# Iteration 2:
#
# radiantIndex = 3
# direIndex = 2
#
# 3 > 2
#
# Dire acts first and bans Radiant.
# Reinsert Dire with index 2 + 6 = 8.
#
# Radiant = [4, 6]
# Dire    = [5, 8]
#
#
# Iteration 3:
#
# radiantIndex = 4
# direIndex = 5
#
# 4 < 5
#
# Radiant acts first and bans Dire.
# Reinsert Radiant with index 4 + 6 = 10.
#
# Radiant = [6, 10]
# Dire    = [8]
#
#
# Iteration 4:
#
# radiantIndex = 6
# direIndex = 8
#
# 6 < 8
#
# Radiant acts first and bans Dire.
# Reinsert Radiant with index 6 + 6 = 12.
#
# Radiant = [10, 12]
# Dire    = []
#
# Dire has no remaining active senators.
#
# Final Output = "Radiant"
#
#
# ------------------------------------------------------------
# EXAMPLE 2 - DIRE WINS
# ------------------------------------------------------------
#
# senate = "RDD"
#
# n = 3
#
# Radiant = [0]
# Dire    = [1, 2]
#
# ------------------------------------------------------------
# Step | R | D | Winner | Reinsert | Radiant | Dire
# ------------------------------------------------------------
#  0   | - | - |   -    |    -     | [0]     | [1,2]
#  1   | 0 | 1 |   R    | 0+3=3    | [3]     | [2]
#  2   | 3 | 2 |   D    | 2+3=5    | []      | [5]
# ------------------------------------------------------------
#
# Radiant queue becomes empty.
#
# Final Output = "Dire"


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single Radiant senator:
# senate = "R"
# Output = "Radiant"
#
# Single Dire senator:
# senate = "D"
# Output = "Dire"
#
# All Radiant senators:
# senate = "RRRR"
# Output = "Radiant"
#
# All Dire senators:
# senate = "DDDD"
# Output = "Dire"
#
# Equal number of senators:
# senate = "RD"
# Output = "Radiant"
#
# Reverse voting order:
# senate = "DR"
# Output = "Dire"
#
# Alternating senators:
# senate = "RDRD"
# Output = "Radiant"
#
# Multiple rounds:
# senate = "RDDRRD"
# Output = "Radiant"
#
# Majority party loses due to voting order:
# senate = "RRDDD"
# Output = "Radiant"
#
# Dire senators act first:
# senate = "DDRR"
# Output = "Dire"


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - FIFO processing.
# - Participants act in their original order.
# - Multiple rounds of processing.
# - Earliest available participant acts first.
# - Surviving participants get another turn.
# - Two opposing groups compete with each other.
# - Repeated elimination simulation.
#
# Important Formulas:
#
# Next Voting Index = Current Index + n
#
# Radiant wins current interaction:
# radiantIndex < direIndex
#
# Dire wins current interaction:
# direIndex < radiantIndex
#
# Final Winner:
# Radiant queue non-empty -> Radiant
# Dire queue non-empty    -> Dire
#
# Python Operations:
#
# Initialize Queue:
# q = deque()
#
# Insert at Rear:
# q.append(value)
#
# Remove from Front:
# q.popleft()
#
# Access Front:
# q[0]
#
# ------------------------------------------------------------
# CONNECTION WITH PREVIOUS PROBLEMS
# ------------------------------------------------------------
#
# LC 503 - Next Greater Element II:
#
# Circular Traversal:
# index = i % n
#
# LC 622 - Design Circular Queue:
#
# Circular Pointer Movement:
# index = (index + 1) % capacity
#
# LC 649 - Dota2 Senate:
#
# Next Scheduled Turn:
# index = index + n
#
# Modulo:
# Reuse existing physical positions.
#
# Adding n:
# Preserve chronological processing across rounds.
#
# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------
#
# - Counting senators instead of considering voting order.
# - Using list.pop(0), resulting in O(n²) time.
# - Storing only characters without tracking turn order
#   in the two-queue approach.
# - Reinserting both senators.
# - Forgetting to reinsert the surviving senator.
# - Using modulo instead of preserving future turn order.
# - Using OR instead of AND in the while condition.
# - Returning the party whose queue becomes empty.
# - Assuming repeated reinsertion makes the solution O(n²).
#
# ------------------------------------------------------------
# MEMORY TRICKS
# ------------------------------------------------------------
#
# First Come First Served -> Queue
#
# Two Competing Groups -> Two Queues
#
# Original Order Matters -> Store Indices
#
# Smaller Index -> Acts First
#
# Larger Index -> Eliminated
#
# Surviving Senator -> Re-enqueue
#
# Next Round -> Index + n
#
# One Empty Queue -> Opposite Party Wins
#
# One Elimination Per Iteration -> O(n)


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

from collections import deque


class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        radiant, dire = deque(), deque()

        for i, party in enumerate(senate):
            if party == "R":
                radiant.append(i)
            else:
                dire.append(i)

        while radiant and dire:
            r = radiant.popleft()
            d = dire.popleft()

            # Earlier senator survives and votes next round.
            if r < d:
                radiant.append(r + n)
            else:
                dire.append(d + n)

        return "Radiant" if radiant else "Dire"