class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ## Aproach
        # Assign l as 0, loop right pointer through the range
        # we check if the s[r] exists in the map (confirms dup)
        # If found, lets say 'a', we get the index of prev 'a' from map and move l next to it
        # If not found, we add s[r] to the map for futre checks
        l = 0
        maxLen=0
        mp = {} # Store unique characters in the dict

        # loop the right pointer 
        for r in range(len(s)):
            if s[r] in mp:
                l = max(mp[s[r]]+1, l)
            mp[s[r]] = r
            maxLen = max(maxLen, r-l+1)
        return maxLen




