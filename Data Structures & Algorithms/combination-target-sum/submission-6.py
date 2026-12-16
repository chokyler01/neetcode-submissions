class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        subset = []

        def comb(i: int, total: int):
            if target == total:
                res.append(subset.copy())
                return
            if i == len(nums) or total > target:
                return
            subset.append(nums[i])
            comb(i, total + nums[i])
            subset.pop()
            comb(i+1, total)

        comb(0, 0)

        return res
