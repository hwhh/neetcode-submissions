# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        if not list1 or not list2:
            return list1 or list2

        if list1.val > list2.val:
            list1, list2 = list2, list1

        prev1 = None
        curr1, curr2 = list1, list2

        while curr1 and curr2:
            if curr1.val > curr2.val:
                prev1.next = curr2
                curr2 = curr2.next

                prev1 = prev1.next
                prev1.next = curr1
            else:
                prev1, curr1 = curr1, curr1.next

        if curr2:
            prev1.next = curr2

        return list1
            

            


