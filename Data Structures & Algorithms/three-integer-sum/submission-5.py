class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        left, right = 1, len(nums)-1
        ans = []
        n = sorted(nums)

        for i in range(len(n)-2):
            if n[i] > 0:
                break
            if i > 0 and n[i] == n[i - 1]:
                continue
            left = i + 1
            right = len(n)-1
            while (left < right):
                curr = n[i]+n[left]+n[right]
                if curr == 0:
                    ans.append([n[i],n[left],n[right]])
                    left += 1
                    right -= 1
                    while left < right and n[left] == n[left-1]:
                        left += 1
                    while left < right and n[right] == n[right+1]:
                        right -= 1
                elif(n[i]+n[left]+n[right]) < 0:
                    left += 1
                elif(n[i]+n[left]+n[right]) > 0:
                    right -= 1
                    
        return ans
        
