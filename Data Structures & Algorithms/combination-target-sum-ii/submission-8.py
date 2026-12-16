class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res =[]
        subset = []

        def c(i: int, total: int):
            if (total == target):
                res.append(subset.copy())
                return

            if (i == len(candidates) or total + candidates[i] > target):
                return

            subset.append(candidates[i])
            c(i+1, total+candidates[i])
            subset.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            c(i+1, total)

        c(0,0)
        return res
    
