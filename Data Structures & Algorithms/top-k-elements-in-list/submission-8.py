from collections import Counter 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_mp = Counter(nums)

        return [num for num, _ in nums_mp.most_common(k)]      