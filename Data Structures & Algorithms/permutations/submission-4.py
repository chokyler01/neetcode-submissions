class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        def p(n: List[int], subset: List[int]):
            if len(n) == 0:
                ans.append(subset.copy())
                return
            for x in range(len(n)):
                subset.append(n[x])
                tmp = n.pop(x)
                p(n, subset)
                n.insert(x, tmp)
                subset.pop()
            
        p(nums, [])
        return ans