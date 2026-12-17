# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        lst = []
        for i in range(len(lists)):
            temp = lists[i]
            while temp:
                lst.append(temp.val)
                temp = temp.next

        lst.sort()
        dummy = ListNode(0)
        curr = dummy
        for i in lst:
            node = ListNode(i)
            curr.next = node
            curr = curr.next

        return dummy.next
