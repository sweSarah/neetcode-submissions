class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max = 0
        current = 0
        i = 0
        length_nums = len(nums)
        while i < length_nums:
            if nums[i] != 1: current = 0
            else: current += 1
            if current > max:
                max = current
            i += 1
        return max