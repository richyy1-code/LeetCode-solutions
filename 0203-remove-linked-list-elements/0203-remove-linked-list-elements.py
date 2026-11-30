# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        # dummy = ListNode()
        # tail = dummy

        # curr = head
        # while curr:
        #     if curr.val != val:
        #         tail.next = curr
        #         tail = tail.next
        #     curr = curr.next
        # tail.next = None
        # return dummy.next

        prev = None
        curr = head
        while curr:
            if curr.val == val and prev:
                prev.next = curr.next
            elif curr.val == val:
                head = curr.next
            else:
                prev = curr
            curr = curr.next
        return head


        