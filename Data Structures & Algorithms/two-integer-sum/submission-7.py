class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        A = dict()

        for i in range(len(nums)):
            diff = target - nums[i]
            
            if diff in A:
                return[A[diff], i]

            else:
                A[nums[i]] = i

        