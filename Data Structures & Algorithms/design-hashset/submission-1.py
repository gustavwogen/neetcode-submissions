class Node:

    def __init__(self, data: Optional[int] = None):
        self.data = data
        self.next: Node = None

class MyHashSet:

    def __init__(self):
        self.capacity = 1000
        self.buckets = [Node(None) for _ in range(self.capacity)]

    def add(self, key: int) -> None:
        hashed_key = key % self.capacity
        head = self.buckets[hashed_key]
        new_node = Node(key)
        cur = head
        while cur.next:
            if cur.next.data == key:
                return
            cur = cur.next
        cur.next = new_node

    def remove(self, key: int) -> None:
        hashed_key = key % self.capacity
        head = self.buckets[hashed_key]
        prev = head
        cur = head.next
        while cur:
            if cur.data == key:
                prev.next = cur.next
                return

    def contains(self, key: int) -> bool:
        hashed_key = key % self.capacity
        node = self.buckets[hashed_key]
        while node:
            if node.data == key:
                return True
            node = node.next
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)