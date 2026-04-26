class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        unique=[]
        dup=1
        
        for i in range(1,len(nums)):
            if nums[i]!=nums[i-1]:
                nums[dup]=nums[i]
                dup+=1
        
        return dup,nums
                
        # for i in range(dup):
        #     if i<=len(nums)-len(unique)+3:
        #         unique.append("_")
        
        
exp=[0,1,2,3,4,"_","_","_","_","_"]
sol=Solution()
inputArr=[0,0,1,1,1,2,2,3,3,4]
ans,arr=sol.removeDuplicates(inputArr)
print(arr)
print(ans)  

