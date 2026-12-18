class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        checkIndex=-(k-1)
        stack=[]
        for i in range(len(s)):
            char=s[i]

            if len(stack)>=k-1 and all(char == c for c in stack[-(k-1):]):
                for i in range(k-1):
                    stack.pop()
                continue
            
            stack.append(char)
        return "".join(stack)