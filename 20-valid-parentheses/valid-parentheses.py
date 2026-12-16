class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]

        for i in s:
            if len(stack)>0 and ((stack[-1]=="(" and i==")") or (stack[-1]=="[" and i=="]") or (stack[-1]=="{" and i=="}")):
                stack.pop()
                continue
            stack.append(i)

        if len(stack) ==0:
            return True
        else:
            return False
        