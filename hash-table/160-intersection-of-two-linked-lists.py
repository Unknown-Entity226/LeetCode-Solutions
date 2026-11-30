"""
Problem Description:
Given the heads of two singly linked lists, find the node at which
they intersect. Return None if they do not intersect.

Intersection is determined by node identity, not node value.
The original linked-list structures must remain unchanged.

Approach:
Use a hash set to store the node references from the first linked list.

1. Traverse list A and insert every node into a set.
2. Traverse list B:
   - Check whether the current node exists in the set.
   - If it does, return that node because it is the first shared node.
   - Otherwise, move to the next node.
3. If traversal completes without finding a shared node, return None.

A set provides average O(1) membership lookup, making the second
traversal efficient.

Time Complexity: O(m + n)
Reason: The first list is traversed once to populate the set, and the
second list is traversed at most once to find the intersection.

Space Complexity: O(m)
Reason: The set stores at most m node references, where m is the
length of the first linked list.
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        
        nodes = set()

        curr = headA

        while curr:
            nodes.add(curr)
            curr = curr.next

        curr = headB

        while curr:
            if curr in nodes:
                return curr
            
            curr = curr.next

        return None
