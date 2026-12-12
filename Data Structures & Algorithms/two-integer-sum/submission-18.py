class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {}
        res = []

        for index, num in enumerate(nums):

            needed = target - num
            if needed in mp:
                res.append(mp[needed])
                res.append(index)
            mp[num] = index 
        

        return sorted(res)  
