class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if len(s) != len(t):
        #     return False
        # return sorted(s.lower()) == sorted(t.lower())

        # s_sorted = "".join(sorted(s.lower()))
        # t_sorted = "".join(sorted(t.lower()))
        # if s_sorted == t_sorted:
        #     return True
        # else:
        #     return False

        if len(s) != len(t):
            return False

        s_count = [0] * 26 # create 26 char array, one for each alphabet
        t_count = [0] * 26

        for i in range(len(s)):
            s_count[ord(s[i]) - ord('a')] += 1
            t_count[ord(t[i]) - ord('a')] += 1

        return s_count == t_count
        