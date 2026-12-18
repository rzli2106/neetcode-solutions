class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for n in nums:
            seen[n] = seen.get(n, 0) + 1
        
        max_freq = []

        while len(max_freq) < k:
            cmax_freq = 0
            cmax_key = None
            for n in nums:
                if seen[n] > cmax_freq:
                    cmax_freq = seen[n]
                    cmax_key = n
            
            max_freq.append(cmax_key)
            seen[cmax_key] = 0
        
        return max_freq