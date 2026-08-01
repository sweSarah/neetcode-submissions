class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        list_length = len(nums)
        set_length = len(set(nums))
        if list_length == set_length: return False
        else: return True