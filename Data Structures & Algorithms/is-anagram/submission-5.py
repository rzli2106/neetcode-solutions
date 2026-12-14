class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        mapS, mapT = {}, {}
        for i in range(len(s)):
            mapS[s[i]] = mapS.get(s[i], 0) + 1
        for i in range(len(s)):
            mapT[t[i]] = mapT.get(t[i], 0) + 1
        
        for item in mapT:
            if item not in mapS:
                return False
            elif mapT[item] != mapS[item]:
                return False
    
        return True