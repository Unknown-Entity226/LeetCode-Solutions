"""
Problem Description:
Design an LRU (Least Recently Used) cache supporting get and put
operations in O(1) average time.

Approach:
1. Use a hash map to map each key to its corresponding doubly linked list node.
2. Maintain a doubly linked list to track usage order:
   - Head represents the most recently used position.
   - Tail represents the least recently used position.
3. On a get operation:
   - Return -1 if the key does not exist.
   - Otherwise, move its node to the head and return its value.
4. On a put operation:
   - If the key exists, update its value and move its node to the head.
   - If the key is new and capacity is available, insert a new node at the head.
   - If the cache is full, remove the node immediately before the tail,
     delete its key from the hash map, and insert the new node at the head.

Time Complexity:
O(1) average for both get and put.

Reason:
Hash map lookup, insertion, and deletion take O(1) average time.
Doubly linked list insertion and deletion take O(1) time because
the node references are already available.

Space Complexity:
O(capacity).

Reason:
The hash map and doubly linked list store at most capacity cache entries.
Two additional sentinel nodes are used.
"""

class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

class LRUCache:

    def __init__(self, capacity: int):
        
        self.cache = {}
        self.cap= capacity

        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.right = self.tail
        self.tail.left = self.head
    
    # utility functions
    def removeNode(self, node: Node)->None:
        r = node.right
        l = node.left

        l.right = r
        r.left = l

    def insert_at_head(self, node: Node)->None:

        node.right = self.head.right
        node.left = self.head

        self.head.right.left = node
        self.head.right = node

    def insertNode(self, node: Node)-> None:

        if node.key in self.cache:

            self.removeNode(node)
            self.insert_at_head(node)
        
        else:
            self.insert_at_head(node)
    
    # main functions
    def get(self, key: int) -> int:

        if key in self.cache:

            node = self.cache[key]
            self.insertNode(node)
            return node.value     

        return -1

    def put(self, key: int, value: int) -> None:
    
        # if present in cache
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.insertNode(node)

        # if not present but length is smaller than capacity
        elif len(self.cache)<self.cap:

            node = Node(key, value)
            self.insertNode(node)
            self.cache[key] = node

        # if the cache size becomes equal to the capacity

        else:

            node = Node(key, value)
            lr = self.tail.left
            self.removeNode(self.tail.left)
            del self.cache[lr.key]

            self.insertNode(node)
            self.cache[key] = node        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
