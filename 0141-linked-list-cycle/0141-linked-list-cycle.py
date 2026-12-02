# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #tortoise and hare/Floyd's cycle detection
        fast = head
        slow = fast
        moves = 0
        while fast:
            if slow == fast and moves:
                return True
            if not fast.next or not fast.next.next:
                return False
            slow = slow.next
            fast = fast.next.next
            moves += 1
        return False
        
            





        # seen = set()
        # curr = head
        # while curr:
        #     if curr in seen:
        #         return True
        #     seen.add(curr)
        #     curr = curr.next
        # return False


        