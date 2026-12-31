class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = [c.lower() for c in s if c.isalnum()]

        rev = []
        for i in range(len(cleaned)-1, -1, -1):
            rev.append(cleaned[i])
            
        return rev == cleaned
            