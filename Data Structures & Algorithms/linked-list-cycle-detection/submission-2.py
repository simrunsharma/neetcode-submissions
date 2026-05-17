# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        set_x = set()
        curr = head
        while curr is not None:
            if curr not in set_x:
                set_x.add(curr)
                curr = curr.next
            else:
                return True
        
        return False