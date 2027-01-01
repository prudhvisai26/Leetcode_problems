import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap=[]
        for x,y in points:
            ans=(x*x)+(y*y)
            heapq.heappush(heap,[-ans,x,y])

            if len(heap)>k:
                heapq.heappop(heap)
        return [[x,y] for i,x,y in heap]