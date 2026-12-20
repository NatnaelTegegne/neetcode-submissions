import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
         
        rate = max(piles)
        
        l, r = 1, max(piles)

        while l <= r:
            mid = (l+r)//2
            currH = 0
            # print("this run")
            for p in piles:
                # print(mid)
                currH += -(-p//mid) # cieling division
            if currH <= h:
                rate = min(rate, mid)
            
            if l==r:
                break
            if currH > h:
                l = mid +1
            elif currH <= h:
                r = mid -1


        return rate