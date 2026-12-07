class Solution:
    def isHappy(self, n: int) -> bool:
        def square_of_number(n):
            sum=0
            while n>0:
                 sum=sum+(n%10)**2
                 n=n//10

            return sum


        slow=n
        fast=n
        while fast!=1:
            slow=square_of_number(slow)
            fast=square_of_number(fast)
            fast=square_of_number(fast)

            if fast == slow and slow!=1:
                return False
        return True