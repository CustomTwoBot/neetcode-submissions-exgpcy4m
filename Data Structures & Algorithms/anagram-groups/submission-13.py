class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for i in strs:
            stringAscending = "".join(sorted(i))
            hashmap[stringAscending].append(i)
        
        return list(hashmap.values())



        

            
            
            
        