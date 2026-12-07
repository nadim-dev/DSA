class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow=0
        fast=0
        #we will find meeting point first
        while True:
            slow=nums[slow]
            fast=nums[fast]
            fast=nums[fast]
            if slow==fast:
                break

        # now we are going to find starting point of a cycle
        slow=0
        while slow!=fast:
            slow=nums[slow]
            fast=nums[fast]
        return slow

            