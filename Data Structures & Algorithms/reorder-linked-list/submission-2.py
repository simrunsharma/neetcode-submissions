# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        output = []
        curr = head

        while curr:
            output.append(curr)
            curr = curr.next
        
        #print(output)
        i = 0
        n = len(output)
        j = n - 1 
        #print('orginal i', i)
        #print('orginal j', j)
        while i < j:
            if i == j:
                return head
            output[i].next = output[j]
            i = i + 1
            #print('i', i)
            if i > j:
                break
            output[j].next = output[i]
            j = j -1
            #print('j', j)
            #print(output)
        output[i].next = None
        
        