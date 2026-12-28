# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        def merge(l,r):
            dummy = ListNode()
            tail = dummy
            while l and r:
                if l.val <= r.val:
                    tail.next = l
                    l = l.next
                else:
                    tail.next = r
                    r = r.next
                tail = tail.next
            tail.next = l if l else r
            return dummy.next

        def mergeSort(llist):
            if not llist or not llist.next:
                return llist
            slow = llist
            fast = llist.next
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next
            r = slow.next
            slow.next = None
            return merge(mergeSort(llist), mergeSort(r))
        return mergeSort(head)
        



        