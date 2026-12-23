class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        letters = {}

        for i in range(len(s)):
            new_val = letters.get(s[i], 0) + 1
            letters.update({s[i]:new_val})
        
        for j in range(len(t)):
            new_val = letters.get(t[j], 0) - 1
            letters.update({t[j]:new_val})
        
        for letter in letters:
            if letters[letter] != 0:
                return False
        
        return True