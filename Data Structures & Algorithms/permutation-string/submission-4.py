class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts1 = collections.Counter(s1)
        windowLen = len(s1)
        count = defaultdict(int)
        left = 0

        for r in range(len(s2)):
            count[s2[r]] += 1

            while (r - left + 1) == windowLen:
                if counts1 == count:
                    return True

                count[s2[left]] -= 1
                if count[s2[left]] == 0:
                    del count[s2[left]]
                left += 1
        
        return False

