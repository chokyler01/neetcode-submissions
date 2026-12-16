class Node:
    def __init__(self, key: int, val: int):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}  # Maps key -> Node

        # Dummy boundary nodes:
        # self.left.next points to Least Recently Used (LRU)
        # self.right.prev points to Most Recently Used (MRU)
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left

    # Helper 1: Unlink a node from its current position in O(1)
    def remove(self, node: Node) -> None:
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    # Helper 2: Insert a node right before the 'right' dummy (MRU position) in O(1)
    def insert(self, node: Node) -> None:
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        node.next, node.prev = nxt, prev

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            # Move accessed node to the Most Recently Used (MRU) end
            self.remove(node)
            self.insert(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # Remove the old node from the linked list before replacing it
            self.remove(self.cache[key])
        
        # Create new node, store in hash map, and insert at MRU end
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        # Evict the Least Recently Used (LRU) node if over capacity
        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]