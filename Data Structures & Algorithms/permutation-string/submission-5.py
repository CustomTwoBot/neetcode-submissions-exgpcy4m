class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        collectionofs1 = collections.Counter(s1)
        left = 0
        count = defaultdict(int) # count of values in window

        for r in range(len(s2)):
            count[s2[r]] += 1

            while (r - left + 1) > len(s1):
                count[s2[left]] -= 1
                if count[s2[left]] == 0:
                    del count[s2[left]]
                
                left += 1
            
            if count == collectionofs1:
                    return True
        
        return False



