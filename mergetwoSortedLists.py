# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        out=ListNode(0,None)
        root=out
        while list1!=None or list2!=None:
             
             if list1 != None and list2 != None:
                if list1.val <= list2.val:
                    out.next = ListNode(list1.val)
                    out = out.next
                    list1 = list1.next
                else:
                    out.next = ListNode(list2.val)
                    out = out.next
                    list2 = list2.next
             elif list1 != None:  # Only list1 remains
                out.next = ListNode(list1.val)
                out = out.next
                list1 = list1.next
             elif list2 != None:  # Only list2 remains
                out.next = ListNode(list2.val)
                out = out.next
                list2 = list2.next
             
        root=root.next
        return root   
        while root is not None:
             print(root.val)
             root=root.next
def printall(root):
        temp=root
        while root is not None:
             print(root.val)
             root=root.next
l1=ListNode(1,ListNode(3,ListNode(5,None)))
l2=ListNode(2,ListNode(4,ListNode(6,None)))

sol=Solution()
out=sol.mergeTwoLists(l1,l2)
