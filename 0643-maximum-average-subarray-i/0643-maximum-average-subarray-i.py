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