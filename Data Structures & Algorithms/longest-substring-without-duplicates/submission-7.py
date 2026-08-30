class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        hs = set()
        l = 0
        longest = 0

        for r in range(len(s)):
            if s[r] not in hs:
                hs.add(s[r])
                r += 1
                
            else:
                while s[r] in hs:
                    hs.remove(s[l])
                    l +=1
                hs.add(s[r])
            w = (r - l)
            longest = max(longest, w)
        
        return longest