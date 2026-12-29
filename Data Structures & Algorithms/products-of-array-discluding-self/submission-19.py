class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]*len(nums)
        suffix = [1]*len(nums)
        total = 1

        for i in range(len(nums)):
            total *= nums[i]
            prefix[i] = total

        total = 1

        for i in range(len(nums)-1, -1, -1):
            total *= nums[i]
            suffix[i] = total
        
        ans = [1]*len(nums)
        ans[0] = suffix[1]
        ans[len(nums)-1] = prefix [len(nums)-2]

        for i in range(1, len(nums)-1):
            ans[i] = prefix[i-1]*suffix[i+1]

        return ans
