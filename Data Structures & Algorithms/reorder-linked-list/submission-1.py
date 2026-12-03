# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        second_half = self.split_list(head)
        reverse_second_half = self.reverseList(second_half)

        cur = head
        while reverse_second_half:
            tmp_rev = reverse_second_half.next
            tmp_cur = cur.next
            cur.next = reverse_second_half
            cur.next.next = tmp_cur
            cur = cur.next.next
            reverse_second_half = tmp_rev
        cur.next = None

    def split_list(self, head):
        slow, fast = head, head
        while slow and fast:
            slow = slow.next
            fast = fast.next
            if fast:
                fast = fast.next
        return slow

    def reverseList(self, head):
        cur = head
        prev = None
        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        return prev
        