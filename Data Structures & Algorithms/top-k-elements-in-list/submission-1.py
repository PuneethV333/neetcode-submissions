class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            freq[i]= freq.get(i,0)+1
        # print(freq)
        result = []
        for num,count in freq.items():
            if count >= k:
                result.append(num)
        return result