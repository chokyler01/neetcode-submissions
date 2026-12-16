# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        
        while curr:
            # Save the next node before overwriting the pointer
            nxt = curr.next 
            
            # Reverse the pointer to point backwards
            curr.next = prev 
            
            # Shift both pointers one step forward
            prev = curr 
            curr = nxt 
            
        # At the end, 'curr' is None and 'prev' is the new head
        return prev