class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        aMap = {}

        for i in range(26):
            letter = chr(ord('a') + i)
            aMap[letter] = i

        ans = defaultdict(list)

        for i in range(len(strs)):
            total = [0]*26
            for c in strs[i]:
                total[aMap[c]] += 1
            ans[tuple(total)].append(strs[i])

        
        return list(ans.values())