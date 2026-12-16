class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        subset = []

        def include(i: int):
            if i == len(nums):
                return
            subset.append(nums[i])
            res.append(subset.copy())
            include(i+1)
            subset.pop()
            include(i+1)
        include(0)
        return res