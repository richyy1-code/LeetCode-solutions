"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0)
        tail = dummy
        curr = head

        copy_of = {None:None}
        while curr:
            tail.next = Node(curr.val)
            tail = tail.next
            copy_of[curr] = tail
            curr = curr.next
        curr = head
        copy = dummy.next
        while curr:
            copy.random = copy_of[curr.random]
            copy = copy.next
            curr = curr.next
        return dummy.next

        