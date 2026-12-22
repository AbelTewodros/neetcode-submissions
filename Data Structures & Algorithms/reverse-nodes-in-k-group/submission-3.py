# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        def reverse(h,count = 0):
             
            prev = None
            dummy = h
            while count < k:
                count += 1
                temp = dummy.next
                dummy.next = prev
                prev = dummy
                dummy = temp
            h.next = dummy
            return h , prev
        
        dummy1 = head
        length = 0
        while dummy1:
            dummy1 = dummy1.next
            length += 1
        groups = length//k
        initial_head,res = reverse(head)
        temp = initial_head
    
        for i in range(groups-1):
            initial_head,new_head = reverse(initial_head.next)
            temp.next = new_head
            temp = initial_head
            
        return res
            

