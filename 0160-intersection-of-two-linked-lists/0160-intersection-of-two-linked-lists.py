# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        lengthA = 0
        lengthB = 0
        curr = headA
        while curr:
            lengthA += 1
            curr = curr.next
        curr = headB
        while curr:
            lengthB += 1
            curr = curr.next
        if lengthA > lengthB:
            diff = lengthA - lengthB
            longest = headA
            shortest = headB
        else:
            diff = lengthB - lengthA
            longest = headB
            shortest = headA
        for i in range(diff):
            longest = longest.next
        while longest:
            if longest is shortest:
                return longest
            longest = longest.next
            shortest = shortest.next
        return None

        
        
        
        
        
        
        # seen = set()
        # curr = headA
        # while curr:
        #     seen.add(curr)
        #     curr = curr.next
        # curr = headB
        # while curr:
        #     if curr in seen:
        #         return curr
        #     curr = curr.next
        # return None


        