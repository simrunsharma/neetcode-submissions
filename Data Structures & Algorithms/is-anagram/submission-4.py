class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = {}
        countc = {}

        for char in s:
            counts[char] = counts.get(char,0) + 1 
        for c in t:
            countc[c] = countc.get(c,0) + 1
        print(counts)
        print(countc)
        return counts == countc