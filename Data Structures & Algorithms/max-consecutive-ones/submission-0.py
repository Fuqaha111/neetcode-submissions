class Solution:
    def findMaxConsecutiveOnes(self, nums:list[int]) -> int:
        current_counter = 0
        maximum_counter = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                current_counter += 1
                maximum_counter = max(maximum_counter, current_counter)
            else:
                current_counter = 0
        return maximum_counter

sol = Solution()

print (sol.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1, 0]))
