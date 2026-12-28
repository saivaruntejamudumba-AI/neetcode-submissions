class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map={}
        for word in strs:
            # sorted(word) creates a list, this converts list back to str
            key = "".join(sorted(word))
            if key in hash_map:
                hash_map[key].append(word)
            else:
                hash_map[key] = [word]
        
        return list(hash_map.values()) # converts the values to list directly


        