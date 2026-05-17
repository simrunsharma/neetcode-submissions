class Solution:
    def findMin(self, nums: List[int]) -> int:

        N = len(nums)
        L = 0
        R = N - 1

        while L < R:
            M = L + ((R - L) // 2)
            print("This is L", L)
            print("This is R", R)
            print("This is M", M)
            if nums[M] > nums[R]:
                L = M + 1
            else:
                R = M
            if L == R:
                return nums[L]

        return nums[L]

