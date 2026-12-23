class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        data = {}
        for i in nums:
            data[i] = data.get(i, 0) + 1
        sorts = sorted(data.items(), key=lambda kv: -kv[1])[:k] 
        return [k for k,v in sorts]