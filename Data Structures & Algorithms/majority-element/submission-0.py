class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        map = {}
        for num in nums:
            map[num] = map.get(num,0)+1

        for num,count in map.items():
            if count > len(nums) // 2:
                return num