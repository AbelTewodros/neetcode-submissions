from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        curr_min = float("inf")
        def check(k):
            total = 0
            for i in piles:
                total += ceil(i/k)
            if total <= h:
                return True
        
        l,r = 1,piles[-1]
        while l <= r:
            m = (r-l)//2 + l
            if check(m):
                curr_min = min(curr_min,m)
                r = m-1
            else:
                l = m + 1
        return curr_min