# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        temp = None
        new_head = None

        while curr:
            dummy = curr

            kth = curr
            for i in range(k-1):
                if kth:
                    kth = kth.next

            if not kth:
                if temp:
                    temp.next = curr
                break
            
            if temp:
                temp.next = kth
            else:
                new_head = kth

            prev = None
            for _ in range(k):
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            temp = dummy

        return new_head if new_head else head
