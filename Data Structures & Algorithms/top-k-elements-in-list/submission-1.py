import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqDict = {}
        freq = [[] for i in range(len(nums)+1)] # remember this +1 (we don't consider 0 freq so if the original list was len of 5 and all of the nums were the same, the freq would be 5 so our freq array should have index 5)
        output = []

        for num in nums:
            freqDict[num] = 1 + freqDict.get(num, 0)
        
        for num, count in freqDict.items():
            freq[count].append(num)
        
        for i in range(len(freq)-1, 0, -1):
            for nums in freq[i]:
                output.append(nums)
                if len(output) == k:
                    return output
        
        return output

