class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hash = []

        ans = []

        for i in range(len(nums)):
            number = target - nums[i]
            if number in hash:
                ans.append(hash.index(number))
                ans.append(i)
                return ans
            else:
                hash.append(nums[i])
        return False