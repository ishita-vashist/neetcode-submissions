class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters_s = {}
        letters_t = {}

        if len(s) != len(t):
            return False
        
        for c in s:
            letters_s[c] = 1 + letters_s.get(c, 0)
        
        for c in t:
            letters_t[c] = 1 + letters_t.get(c, 0)
        
        return letters_s == letters_t