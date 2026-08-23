class Solution:
    def climbStairs(self, n: int) -> int:
        one = two = 1
        if (n <= 3):
            return n
        for i in range(n-1):
            add = one + two
            one = two
            two = add
        
        return two
