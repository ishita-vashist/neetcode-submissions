class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs:
            parts.append(str(len(s)) + "#" + s)

        res = ''.join(parts)
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        cur = 0
        while cur < len(s):
            next_hashtag = cur
            while s[next_hashtag] != "#":
                next_hashtag +=1
            next_len = int(s[cur:next_hashtag])
            next_str = s[(next_hashtag+1):(next_hashtag+1+next_len)]
            print(next_str)
            res.append(next_str)
            cur = next_hashtag + 1 +next_len

        return res