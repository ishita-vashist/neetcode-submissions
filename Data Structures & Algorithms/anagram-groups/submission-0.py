class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []

        seen_freqs = {} #maps frequencies to index in res
        for s in strs:
            cur_freq = tuple(self.freqCount(s))
            if cur_freq in seen_freqs:
                res[seen_freqs[cur_freq]].append(s)
            else:
                res.append([s])
                seen_freqs[cur_freq] = len(res)-1
        
        return res


    

    def freqCount(self,s: str) -> List[int]:
        res = [0]*26
        for char in s:
            res[ord(char) - ord('a')] +=1
        
        return res
            