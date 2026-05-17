class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        best_output = 0
        numset = set(nums)

        for n in nums:
            if (n - 1) in numset:
                continue  # Skip this number, go to next iteration
            
           
            length = 0
            point = n
            while point in numset:
                length += 1
                point += 1
            
            best_output = max(best_output, length)

        return best_output