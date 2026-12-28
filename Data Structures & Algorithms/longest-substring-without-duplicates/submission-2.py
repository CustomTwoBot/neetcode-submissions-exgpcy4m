class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0
        hashset = set()
        left = 0

        for r in range(len(s)):
            while s[r] in hashset:
                hashset.remove(s[left])
                left += 1
            
            hashset.add(s[r])
            maxLength = max(maxLength, len(hashset))

        return maxLength
