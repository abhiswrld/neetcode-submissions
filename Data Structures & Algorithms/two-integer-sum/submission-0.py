class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, num in enumerate(nums):
            remainder = target - num
            if(remainder in hashmap):
                return [hashmap[remainder], i]
            hashmap[num] = i
        return []