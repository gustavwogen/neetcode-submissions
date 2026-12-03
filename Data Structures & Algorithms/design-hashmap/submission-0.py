class Node:

    def __init__(self, key: Optional[int] = None, value: Optional[int] = None):
        self.key = key
        self.value = value
        self.next: Node = None

class MyHashMap:

    def __init__(self):
        self.capacity = 1000
        self.buckets = [Node(None) for _ in range(self.capacity)]

    def put(self, key: int, value: int) -> None:
        hashed_key = key % self.capacity
        head = self.buckets[hashed_key]
        new_node = Node(key=key, value=value)
        cur = head
        while cur.next:
            if cur.next.key == key:
                cur.next.value = value
                return
            cur = cur.next
        cur.next = new_node

    def get(self, key: int) -> int:
        hashed_key = key % self.capacity
        node = self.buckets[hashed_key]
        while node:
            if node.key == key:
                return node.value
            node = node.next
        return -1
        

    def remove(self, key: int) -> None:
        hashed_key = key % self.capacity
        head = self.buckets[hashed_key]
        prev = head
        cur = head.next
        while cur:
            if cur.key == key:
                prev.next = cur.next
                return


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)