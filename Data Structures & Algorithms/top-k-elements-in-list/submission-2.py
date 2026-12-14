class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myMap = {}

        for n in nums:
            myMap[n] = myMap.get(n, 0) + 1
        
        maxes = []

        while len(maxes) < k:
            currentmax_key = None
            currentmax_value = 0
            for n in nums:
                if myMap[n] > currentmax_value:
                    currentmax_value = myMap[n]
                    currentmax_key = n
            maxes.append(currentmax_key)
            myMap[currentmax_key] = 0
        
        return maxes