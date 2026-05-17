class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        for i in s:
            temp = i
            print("in i")
            print(temp)
            for j in t:
                print("in j")
                if i == j:
                    s = s.replace(i,"",1)
                    t = t.replace(j,"",1)
                    print("this is sliced s",s)
                    break
        if len(s) ==0:
            return True
        else:
            return False