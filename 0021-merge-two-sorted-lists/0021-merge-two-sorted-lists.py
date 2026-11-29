# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 if list1 else list2
        return dummy.next



        # curr = list1
        # values = []
        # while curr:
        #     values.append(curr.val)
        #     curr = curr.next
        # curr = list2
        # while curr:
        #     values.append(curr.val)
        #     curr = curr.next
        # values.sort()
        # dummy = ListNode()
        # tail = dummy
        # for value in values:
        #     tail.next = ListNode(value)
        #     tail = tail.next
        # return dummy.next
        



        