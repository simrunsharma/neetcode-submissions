# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        output = [] 
        curr = head

        while curr:
            output.append(curr)
            curr = curr.next
        
        

        output.pop(-n)

        

        i = 0
        length = len(output)
        while i < length - 1:
            print(i)
            output[i].next = output[i+1]
            i += 1
            print('i after', i)
        
        if not output:
            return None
        else:
            output[i].next = None

            return output[0]