# My immediate thought is to iterate through every possible starting index of a subarray of size K. For each starting index, I'll calculate the sum of the next K elements and maintain the maximum sum encountered. 
# This would take O(N × K) time and O(1) auxiliary space. However, I notice that consecutive windows share several elements, so we might be able to eliminate repeated calculations.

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
