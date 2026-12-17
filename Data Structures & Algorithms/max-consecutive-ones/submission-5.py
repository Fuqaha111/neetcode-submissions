class Solution:
    def findMaxConsecutiveOnes(self, nums:list[int]) -> int:
        
        current = 0
        maximum = 0

        for n in nums:
            if n == 1:
                current += 1
                maximum = max(maximum, current)
            else:
                current = 0
        
        return maximum
