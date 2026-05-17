class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        result = []
        for i in strs:
            sorted_i = tuple(sorted(i))
            #x = set(i)
            #print("this is x",x)
            #y = sorted(x)
            #print("this is y",y)
            
            if sorted_i not in groups:
                groups[sorted_i] = []
            groups[sorted_i].append(i)

        for value in groups.values():
            result.append(value)
        
        return result