class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        visited=[]
        answer=[]
        flag=True
        count=1
        if s=="":
            return 0
        elif len(s)==1:
            return 1
        else:
            for i in range(0,len(s)):
                if s[i] not in visited:
                    visited.append(s[i])
                else:
                    
                    temp=len(visited)
                    visited=[]
                    visited.append(s[i])
                    count=count-temp
                    
                answer.append(count)
                count+=1

            print(answer)
            print(visited)
            return (max(answer))
        
        
                
            
            
            
            
            
        
            
s=Solution()
print(s.lengthOfLongestSubstring("dvdf"))