class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closetoopen = { ")" : "(", "]" : "[", "}" : "{" }

        #if len(s) == 1:
            #return False

        for c in s:
            if c in closetoopen:
                if stack and stack[-1] == closetoopen[c]:
                    print("in first if",stack)
                    stack.pop()
                else:
                    return False
            else:
                print("in second else",stack)
                stack.append(c)

        

        if not stack:
            return True
        else:
            return False
                