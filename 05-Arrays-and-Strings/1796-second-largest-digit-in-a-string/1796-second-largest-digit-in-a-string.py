class Solution:
    def secondHighest(self, s: str) -> int:
        maxi1,maxi2=-1,-1
        for i in s:
            if i.isnumeric():
                num=int(i)
                if num>maxi1:
                    maxi2=maxi1
                    maxi1=num
                elif maxi2<num<maxi1:
                    maxi2=num
        return maxi2
