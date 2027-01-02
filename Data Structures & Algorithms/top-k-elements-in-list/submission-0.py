class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            freq[i]= freq.get(0,i)
        result = []
        for num,count in freq.items():
            if count >= k:
                result.append(num)
        return(result)