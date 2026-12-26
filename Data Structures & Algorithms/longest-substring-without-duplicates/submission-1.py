class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0
        hashset = set()
        left = 0

        for r in s:

            while r in hashset:
                hashset.remove(s[left])
                left += 1
                
            hashset.add(r)
            
            maxLength = max(maxLength, len(hashset))
        
        return maxLength