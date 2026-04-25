class Solution(object):
    def lengthOfLongestSubstring(self, s):
        visited = []
        answer = []
        if s == "":
            return 0
        elif len(s) == 1:
            return 1
        else:
            for i in range(0, len(s)):
                if s[i] not in visited:
                    visited.append(s[i])
                else:
                    idx = visited.index(s[i])
                    visited = visited[idx + 1:] 
                    visited.append(s[i])

                answer.append(len(visited))

            return max(answer)
        
        
                
            
            
            
            
            
        
            
s=Solution()
print(s.lengthOfLongestSubstring("dvdf"))