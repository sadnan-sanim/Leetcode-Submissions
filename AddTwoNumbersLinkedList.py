# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        
        output=[]

        carry=0
        while l1 != None or l2 != None:


            if l1 != None and l2 != None:
                sum=l1.val + l2.val+carry
                last=sum%10
                first=sum//10
                output.append(last)
                carry=first
                l1=l1.next
                l2=l2.next

            if l1!=None and l2==None:
                sum=l1.val+0+carry
                if sum<=9:
                    output.append(sum)
                else:
                    last=sum%10
                    first=sum//10
                    output.append(last)
                    carry=first
                l1=l1.next
            if l1==None and l2!=None:
                sum=l2.val+carry
                if sum<=9:
                    output.append(sum)
                else:
                    last = sum % 10
                    first = sum // 10
                    output.append(last)
                    carry = first
                l2=l2.next
        if carry != 0:
            output.append(carry)
        print(output)
        return self.array_to_list(output)


    def insert_end(self,root, item):
        temp = ListNode(item)
        if root is None:
            return temp

        last = root
        while last.next is not None:
            last = last.next

        last.next = temp
        return root

    def array_to_list(self,arr):
        root = None
        for item in arr:
            root = self.insert_end(root, item)
        return root
        