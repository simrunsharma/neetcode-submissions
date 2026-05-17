class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        lst = []

        for num in nums:
            counts[num] = counts.get(num,0) + 1
        for i in range(0,k):
            max_key = max(counts, key=counts.get)
            max_value = counts[max_key]
            lst.append(max_key)
            print("this is the max_key", max_key)
            print("this is the max value", max_value)
            del counts[max_key]
        print(counts)
        return lst
            
