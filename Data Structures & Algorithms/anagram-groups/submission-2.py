class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # anagram_hash = defaultdict(list)
        anagram_hash = {}
        for item in strs:
            temp = "".join(sorted(item)) 
            anagram_hash[temp] = anagram_hash.get(temp, []) + [item]
        
        return list(anagram_hash.values())
                