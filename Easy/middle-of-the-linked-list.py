# Problem: Middle of the Linked List
# Topics: Linked Lists
# Difficulty: Easy
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/middle-of-the-linked-list/

class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
