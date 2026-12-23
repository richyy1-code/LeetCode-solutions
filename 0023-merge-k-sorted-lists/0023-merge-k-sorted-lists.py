# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        results = []
        for llist in lists:
            while llist:
                results.append(llist.val)
                llist = llist.next
        results.sort()
        dummy = ListNode()
        tail = dummy
        for value in results:
            tail.next=ListNode(value)
            tail = tail.next
        return dummy.next



        