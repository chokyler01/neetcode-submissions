class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = {}

        for word in strs:
            signature = tuple(sorted(word))


            if signature not in anagramMap:
                anagramMap[signature] = []

            anagramMap[signature].append(word)

        return list(anagramMap.values())