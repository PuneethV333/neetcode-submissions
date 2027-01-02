class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [0]*len(nums)
        freq = {}
        for idx,i in enumerate(nums):
            temp = 1
            for j in nums:
                if i == j:
                    continue
                else:
                    temp *= j
            result[idx] = temp
        return result