# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists:
            return None
        curr = lists[0]
        for i in range(1,len(lists)):
            dummy = ListNode()
            tail = dummy
            pair = lists[i]
            while curr and pair:
                if curr.val < pair.val:
                    tail.next = curr
                    tail = tail.next
                    curr = curr.next
                else:
                    tail.next = pair
                    tail = tail.next
                    pair = pair.next
            tail.next = curr if curr else pair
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



        