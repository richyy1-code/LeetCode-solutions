# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        seen = set()
        curr = headA
        while curr:
            seen.add(curr)
            curr = curr.next
        curr = headB
        while curr:
            if curr in seen:
                return curr
            curr = curr.next
        return None






        # currA = headA
        # currB = headB
        # prevA = None
        # prevB = None
        # while currA:
        #     if currA.next:
        #         next_node = currA.next
        #         currA.next = prevA
        #         prevA = currA
        #         currA = next_node
        #     else:
        #         currA.next = prevA
        # while currB:
        #     if currA.next:
        #         next_node = currA.next
        #         currA.next = prevB
        #         prevB = currA
        #         currA = next_node
        #     else:
        #         currA.next = prevB
        # prev_node = None
        # while prevA:
        #     if prevA is not prevB:
        #         return prev_node
        #     prev_node = prevA
        #     prevA = prevA.next
        #     prevB = prevB.next
        

        