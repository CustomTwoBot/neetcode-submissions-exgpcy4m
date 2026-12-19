class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for i in strs:
            stringsAscending = "".join(sorted(i))
            hashmap[stringsAscending].append(i)

        return list(hashmap.values())