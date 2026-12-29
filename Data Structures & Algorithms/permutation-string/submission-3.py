class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = collections.Counter(s1)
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
                if hashmap[s2[left]] == 0:
                    del hashmap[s2[left]]
                left += 1
            
            if hashmap == count1:
                return True
        
        return False
