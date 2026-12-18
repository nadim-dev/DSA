class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n=len(nums) 
        stack=[]
        result=[-1]*n
        for i in range(2*n-1,-1,-1):
            elem=nums[i%n]
            while len(stack)>0 and stack[-1]<=elem:
                stack.pop()
            
            if i<n:
                if len(stack)!=0:
                    result[i]=stack[-1]
            stack.append(elem)

        return result
                

