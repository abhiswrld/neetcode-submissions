class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        pre = 1
        post = 1

        for _ in range(len(nums)):
            output[_] = pre
            pre *= nums[_]
        
        for _ in range(len(nums) - 1, -1, -1):
            output[_] *= post
            post *= nums[_]
        
        return output
