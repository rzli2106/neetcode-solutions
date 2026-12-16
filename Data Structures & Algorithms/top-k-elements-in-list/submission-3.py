class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for n in nums:
            seen[n] = seen.get(n, 0) + 1
        maxfreqs = []

        while len(maxfreqs) < k:
            cmax_freq = 0
            cmax_num = None
            for n in nums:
                if seen[n] > cmax_freq:
                    cmax_freq = seen[n]
                    cmax_num = n
            maxfreqs.append(cmax_num)
            seen[cmax_num] = 0
            
        return maxfreqs