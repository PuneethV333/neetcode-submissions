class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        for i in range(n-1):
            min_idx = i
            for j in range(i+1,n):
                if nums[j] < nums[min_idx]:
                    min_idx=j
            min_val=nums.pop(min_idx)
            nums.insert(i,min_val)
        return nums