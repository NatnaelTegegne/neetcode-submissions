class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # pair up the array and sort it
        pair = [[p, s] for p, s in zip(position, speed)]

        pair.sort()
        stack = []
        for i in range(len(pair)-1, -1, -1):
            dis = target - pair[i][0]
            time = dis / pair[i][1]
            if stack and (time <= stack[-1]):
                continue
            
            stack.append(time)
        
        return len(stack)
