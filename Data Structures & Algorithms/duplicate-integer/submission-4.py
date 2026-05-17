class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            print("i=",i)
            for j in range(i+1,len(nums)):
                if nums[i] == nums[j]:
                    print(f" i is {nums[i]} and j is {nums[j]}")
                    print("duplicate")
                    return True
        return False
                #else:
                    #print(f" i is {nums[i]} and j is {nums[j]}")
                    #print("not equal")
                #print("j=",j)


                
            #x = nums[i]
            #print("x=",x)
            #j = x+1
            #print("j=",j)
            #if x == j:
                #print("duplicate")
                #return True
            #else:
                #print("not equal")
            