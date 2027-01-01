class Solution:
    def isValid(self, s: str) -> bool:
        # Approach: create a map, and a stack
        # append all opening braces to stack.
        # once we encounter closing brace and stack exists, 
        # we pop so we get the recent opening brace and if that doesnt match we return false
        # else we return False
        map = {
            '{' : '}',
            '[' : ']',
            '(' : ')'
        }
        stack = []

        for c in s:
            if c in map:
                stack.append(c)
            elif stack:
                if c != map[stack.pop()]:
                    return False
            else:
                return False
        return len(stack) == 0 # For cases like ((((