#Brute Force:
# My immediate thought is to iterate through every possible starting index of a subarray of size K. For each starting index, I'll calculate the sum of the next K elements and maintain the maximum sum encountered. 
# This would take O(N × K) time and O(1) auxiliary space. However, I notice that consecutive windows share several elements, so we might be able to eliminate repeated calculations.

# Optimal
# I noticed that consecutive windows share K−1 elements, so recalculating the entire sum is unnecessary. I'll maintain a running sum using a fixed-size sliding window. 
# Once the window reaches size K, I'll update the maximum average, subtract the outgoing element, and move the left pointer forward. I'll repeat this until I reach the end of the array.


# 2. Key Takeaways & Follow-ups
# - Identification: Contiguous elements + fixed size K.
# - Window size: right - left + 1
# - Why K−1? Zero-based indexing.
# - Eliminate left pointer: left = right - k + 1
# - Why negative infinity? Handles all-negative arrays.
# - Further optimization: Track maximum sum and divide by K once.
# - Negative numbers: Work because window size is fixed.
# - At least K: Requires a different approach.
# - TC: O(N) | SC: O(1)

#Dry Run
# nums = [1, 12, -5, -6, 50, 3]
# k = 4

# | Window | Calculation | Sum | Average | Max |
# | [1,12,-5,-6] | 1+12-5-6 | 2 | 0.5 | 0.5 |
# | [12,-5,-6,50] | 2-1+50 | 51 | 12.75 | 12.75 |
# | [-5,-6,50,3] | 51-12+3 | 42 | 10.5 | 12.75 |


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        #Sliding Window Approach
        result=float("-inf")
        sum=0
        windowstart=0
        for windowend in range(len(nums)):
            #add window sum for each window
            sum+=nums[windowend]
            
            #slide the window forward 
            #we don't need to slide if we have not hit the required window size of k

            if(windowend>=k-1):
                #we are **AUTOMATICALLY** returning the window average once we hit the window size of k
                #and pushing to the output array
                result=max(result,sum)

                #subtracting the element going out
                sum-=nums[windowstart]
                #then slide the window forward
                windowstart+=1

                #adding the element coming in, in the outer/previous loop
                #and repeating this process until we hit the end of the array   
        return result/k
