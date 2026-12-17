class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        next_greater={nums2[-1]:-1}
        result=[]
        # next_greater[nums2[-1]]=-1
        stack=[nums2[-1]]
        for i in range(len(nums2)-2,-1,-1):
             element=nums2[i]
             while len(stack)>0 and stack[-1]<element:
                 stack.pop()
             if len(stack) == 0:
                next_greater[element]=-1
             else:
                next_greater[element]=stack[-1]
             stack.append(element)

        for i in nums1:
            result.append(next_greater[i])
        
                    
        return result