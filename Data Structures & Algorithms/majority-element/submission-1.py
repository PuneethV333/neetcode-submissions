class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        sorted_nums = sorted(nums)
        mid = n // 2
        return sorted_nums[mid]