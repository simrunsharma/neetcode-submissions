class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dicts = {}

        for i in nums:
            dicts[i] = dicts.get(i,0) + 1
            if dicts[i] > 1:
                
                return True
                
        
        return False
         