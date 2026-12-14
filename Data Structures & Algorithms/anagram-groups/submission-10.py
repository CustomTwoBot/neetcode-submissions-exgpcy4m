class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}

        for i in strs:
            stringAsc = "".join(sorted(i))

            if stringAsc not in hashmap:
                hashmap[stringAsc] = [i]
            else:
                hashmap[stringAsc].append(i)
        
        return list(hashmap.values())