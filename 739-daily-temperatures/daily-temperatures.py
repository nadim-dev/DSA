class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
         result=[0]*len(temperatures)
         stack=[len(temperatures)-1]
         
         for i in range(len(temperatures)-2,-1,-1):
            temp=temperatures[i]
            while len(stack)>0 and temperatures[stack[-1]]<=temp:
                stack.pop()

            if len(stack)!=0:
                result[i]=stack[-1]-i
            
            stack.append(i)
         return result     
