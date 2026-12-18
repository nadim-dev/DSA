class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        result=""
        stack=[]
        for i in range(len(s)):
             char=s[i]
             if len(stack) and stack[-1][0] == char:
                stack[-1][1]+=1
                if stack[-1][1] == k:
                        stack.pop()
             else:
              stack.append([char,1])

        for i in stack:
            result+=i[0]*i[1]
               

        return result