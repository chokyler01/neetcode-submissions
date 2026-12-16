"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        
        nodeMap = {}

        ans = tmp = head

        while head:
            newNode = Node(head.val)
            nodeMap[head] = newNode
            head = head.next

        while tmp:
            if tmp.next:
                nodeMap[tmp].next = nodeMap[tmp.next]
            if tmp.random:
                nodeMap[tmp].random = nodeMap[tmp.random]
            tmp = tmp.next

        return nodeMap[ans]
