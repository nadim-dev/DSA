# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        #  odd=head
        #  even=head.next
        #  even_head=even
        #  while even and even.next:
        #     odd.next=odd.next.next
        #     odd=odd.next
        #     even.next=even.next.next
        #     even=even.next
            
        #  odd.next=even_head
        #  return head
        odd_node_list=[]
        even_node_list=[]
        count=1
        temp=head
        while temp is not None:
            if count%2!=0:
                odd_node_list.append(temp)
            else:
                 even_node_list.append(temp)

            temp=temp.next
            count=count+1
        
        temp=head
        for i in range(1,len(odd_node_list)):
            current_odd_node=odd_node_list[i]
            temp.next=current_odd_node
            temp=temp.next

        for j in range(0,len(even_node_list)):
             current_odd_node=even_node_list[j]
             temp.next=current_odd_node
             temp=temp.next
            
        temp.next=None

        return head