class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)) + '#' + s)
        
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []

        cur = 0
        while cur < len(s):
            i = 0
            while s[cur+i] != '#':
                i += 1
            next_len = int(s[cur:cur+i])
            res.append(s[cur+i+1:cur+i+1+next_len])

            cur += i+next_len+1
        
        return res
