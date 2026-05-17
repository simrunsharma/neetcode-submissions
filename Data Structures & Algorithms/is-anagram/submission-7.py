class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
            
        seen = {}
        t_dict = {}
        for i in s:

            if i in seen:
                seen[i] += 1
            else:
                seen[i] = 1
        
        for j in t:
            t_dict[j] = t_dict.get(j,0) + 1
                
        
        return t_dict == seen

        