from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return x * y // gcd(x, y)
        
        def count(x):
            return (x//a) + (x//b) + (x//c) \
                   - (x//lcm(a,b)) - (x//lcm(a,c)) - (x//lcm(b,c)) \
                   + (x//lcm(a,lcm(b,c)))
        
        left, right = 1, 2 * 10**18  
        while left < right:
            mid = (left + right) // 2
            if count(mid) < n:
                left = mid + 1
            else:
                right = mid
        return left