# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        currA = headA
        currB = headB
        while currA is not currB:
            if currA is None:
                currA = headB
                continue
            if currB is None:
                currB = headA
                continue
            currA = currA.next
            currB = currB.next
        return currA
            




        # lengthA = 0
        # lengthB = 0
        # curr = headA
        # while curr:
        #     lengthA += 1
        #     curr = curr.next
        # curr = headB
        # while curr:
        #     lengthB += 1
        #     curr = curr.next
        # if lengthA > lengthB:
        #     diff = lengthA - lengthB
        #     longer = headA
        #     shorter = headB
        # else:
        #     diff = lengthB - lengthA
        #     longer = headB
        #     shorter = headA
        # for i in range(diff):
        #     longer = longer.next
        # while longer is not shorter:
        #     longer = longer.next
        #     shorter = shorter.next
        # return longer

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


        