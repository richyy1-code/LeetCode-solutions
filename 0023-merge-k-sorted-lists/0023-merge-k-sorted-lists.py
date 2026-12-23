# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists:
            return ListNode().next
        curr = lists[0]
        for i in range(1,len(lists)):
            dummy = ListNode()
            tail = dummy
            while curr and lists[i]:
                if curr.val < lists[i].val:
                    tail.next = curr
                    tail = tail.next
                    curr = curr.next
                else:
                    tail.next = lists[i]
                    tail = tail.next
                    lists[i] = lists[i].next
            tail.next = curr if curr else lists[i]
            curr = dummy.next
        return curr

                

            







        # results = []
        # for llist in lists:
        #     while llist:
        #         results.append(llist.val)
        #         llist = llist.next
        # results.sort()
        # dummy = ListNode()
        # tail = dummy
        # for value in results:
        #     tail.next=ListNode(value)
        #     tail = tail.next
        # return dummy.next



        