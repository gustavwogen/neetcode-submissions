# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        merged_list = ListNode()
        cur = merged_list

        while list1 or list2:
            if not list1:
                list1 = ListNode(float("inf"))
            if not list2:
                list2 = ListNode(float("inf"))
            if list1.val == list2.val == float("inf"):
                break
                
            node = ListNode()
            if list1.val <= list2.val:
                node.val = list1.val
                list1 = list1.next
            else:
                node.val = list2.val
                list2 = list2.next
            cur.next = node
            cur = cur.next

        return merged_list.next

            
