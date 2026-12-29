class Node: 

    def __init__(self, key, val, left, right):
        self.key = key
        self.val = val 
        self.left = left
        self.right = right



class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.indexes = {}

        self.head = Node(-1, -1, None, None)
        self.tail = Node(-1, -1, None, None)

        self.head.right = self.tail
        self.tail.left = self.head


    def _remove_node(self, key):
        node = self.indexes[key]
        node.left.right = node.right
        node.right.left = node.left
        del self.indexes[key]

    def _add_node(self, key, val):
        prev = self.tail.left
        node = Node(key, val, prev, self.tail)
        prev.right = node
        self.tail.left = node

        self.indexes[key] = node

    def get(self, key: int) -> int:
        if key not in self.indexes: 
            return -1

        node = self.indexes[key]
        self._remove_node(key)
        self._add_node(key, node.val)
        return node.val
    
   
    def put(self, key: int, val: int) -> None:
        if key in self.indexes:
            self._remove_node(key)

        elif len(self.indexes) == self.capacity:
            self._remove_node(self.head.right.key)

        self._add_node(key, val)        
            

        
        
        
        


        
