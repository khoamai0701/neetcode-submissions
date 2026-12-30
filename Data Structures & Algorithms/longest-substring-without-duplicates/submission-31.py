class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        seen = set()
        l = 0
        res = 0
        count = 0
        for r in range(len(s)):
        
            if s[r] in seen:
                while s[r] in seen:
                    seen.remove(s[l])
                    l += 1
                    count -= 1
            
            seen.add(s[r])
            count += 1
            res = max(res, count)
        
        return res