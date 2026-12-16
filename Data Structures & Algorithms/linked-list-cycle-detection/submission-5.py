class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head
        
        # Fast moves 2 steps, so we must check that fast and fast.next are not None
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
            # If they meet at the exact same node object, there is a cycle
            if slow == fast:
                return True
                
        return False