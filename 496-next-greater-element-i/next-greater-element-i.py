class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result=[]
        for i in range(len(nums1)):
            number_1=nums1[i]
            next_greater=-1
            for j in range(len(nums2)-1,-1,-1):
                if number_1<nums2[j]:
                    next_greater=nums2[j]
                if number_1 == nums2[j]:
                    result.append(next_greater)
                    break
                    
        return result


