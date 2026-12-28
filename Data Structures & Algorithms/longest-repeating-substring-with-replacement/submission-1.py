class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        maxLength = 0
        left = 0
        maxFrequency = 0

        for r in range(len(s)):
            if s[r] not in count:
                count[s[r]] = 1
            else:
                count[s[r]] += 1
            
            maxFrequency = max(maxFrequency, count[s[r]])

            while (r - left + 1) - maxFrequency > k:
                count[s[left]] -= 1
                left += 1
            
            maxLength = max(maxLength, r - left + 1)
        
        return maxLength

