from collections import defaultdict
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d=defaultdict(int)
        count=0

        for i in arr:
            d[i]+=1

        for i in d:
            if d[i]==1:
                count+=1
                if count==k:
                    return i
        return ""