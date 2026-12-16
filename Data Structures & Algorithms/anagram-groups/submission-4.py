class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        myMap = {}

        for word in strs:
            sortedword = "".join(sorted(word))

            if sortedword not in myMap:
                myMap[sortedword] = []
            
            myMap[sortedword].append(word)


        return list(myMap.values())
