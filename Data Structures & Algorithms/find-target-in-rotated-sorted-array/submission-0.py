class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L = 0
        R = len(nums) - 1
        
        while L <= R:  # ✅ Use <=
            M = L + ((R - L) // 2)  # ✅ Calculate M inside loop
            
            if nums[M] == target:  # ✅ Check first
                return M
            
            # Determine which half is sorted
            if nums[L] <= nums[M]:  # LEFT half is sorted
                if nums[L] <= target <= nums[M]:  # Target in LEFT?
                    R = M - 1  # Search LEFT
                else:
                    L = M + 1  # Search RIGHT
            else:  # RIGHT half is sorted
                if nums[M] <= target <= nums[R]:  # Target in RIGHT?
                    L = M + 1  # Search RIGHT
                else:
                    R = M - 1  # Search LEFT
        
        return -1 
                