class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sd = {}
        for wrd in strs:
            s = "".join(sorted(wrd))
            if s in sd:
                sd[s].append(wrd)
            else:
                sd[s] = [wrd]
        res = []
        for k,v in sd.items():
            res.append(v)
        return res