class Solution:
    def isPalindrome(self, s: str) -> bool:
        # O(n), O(n)
        newString = ''
        for c in s:
            if c.isalnum():
                newString += c.lower()
        
        return newString == newString[::-1]


        