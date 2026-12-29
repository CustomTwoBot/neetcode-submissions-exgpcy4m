class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        ascendings1 = "".join(sorted(s1))
        hashmap = {}
        windowLen = len(s1)

        left = 0

        for r in range(len(s2)):
            if s2[r] not in hashmap:
                hashmap[s2[r]] = 1
            else:
                hashmap[s2[r]] += 1
            while (r - left + 1) > windowLen:
                hashmap[s2[left]] -= 1
                left += 1
            
            if collections.Counter(s2[left:r + 1]) == collections.Counter(s1):
                return True
        
        return False
