class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for i in nums:
            freq[i] = freq[i] + 1
        sorted_freq = dict(sorted(freq.items(), key=lambda item: item[1]))
        ans = []
        for key in list(reversed(sorted_freq.keys()))[:k]:
            ans.append(key)
        return ans