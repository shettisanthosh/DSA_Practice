# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, h1: ListNode, h2: ListNode) -> Optional[ListNode]:
        a = h1;b = h2
        while a!=b:
            if a is None:
                a = h2
            else:
                a=a.next
            if b is  None:
                b = h1
            else:
                b=b.next
        return a
