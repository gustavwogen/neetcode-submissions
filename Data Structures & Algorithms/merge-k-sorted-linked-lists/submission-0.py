# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        heapq.heapify(heap)
        dummy = ListNode(0)
        cur = dummy
        count = len(heap)
        while heap:
            value, _, node = heapq.heappop(heap)
            cur.next = ListNode(value)
            if node.next:
                heapq.heappush(heap, (node.next.val, count + 1, node.next))
            cur = cur.next
            count += 1

        return dummy.next